"""Convert a complete LaTeXML article to Markdown with a content-coverage audit.

Math is source notation, never a lossy Unicode approximation. Tables retain HTML
structure. Asset paths are supplied by the caller, which owns downloading files.
"""
from __future__ import annotations

from collections import Counter
import base64
import hashlib
from dataclasses import dataclass
from html import escape
import re
import unicodedata
from typing import Mapping

from bs4 import BeautifulSoup, NavigableString, Tag


@dataclass
class ConversionResult:
    markdown: str
    audit: dict


def verify(markdown: str, audit: dict, html: str | None = None) -> dict:
    """Independently check emitted text/source IDs/assets against the input DOM.

    Supplying HTML checks coverage without trusting the converter's ledger. The
    returned dict is a verification record, leaving the original audit untouched.
    """
    output = BeautifulSoup(markdown, "lxml")
    plain = _normal(output.get_text(" "))
    issues = []
    spans = audit["text_spans"]
    if html is not None:
        original = BeautifulSoup(html, "lxml")
        article = original.find("article") or original.find(class_="ltx_document") or original.body
        if article is None:
            return {"complete": False, "issues": [{"kind": "no_source_article"}]}
        decoded_listings = {id(n): _listing_source(n) for n in article.select(".ltx_listing") if _listing_source(n) is not None}
        original_spans = [str(n) for n in article.descendants
            if isinstance(n, NavigableString) and n.__class__.__name__ not in {"Comment", "Doctype"}
            and _normal(str(n)) and not any(p.name in {"script", "style", "noscript", "math", "svg"} or id(p) in decoded_listings for p in n.parents)]
        if original_spans != [s["source"] for s in spans]:
            issues.append({"kind": "independent_source_ledger_mismatch"})
        spans = [{"source": value} for value in original_spans]
        expected_source_assets = [n.get("src") or n.get("data") or n.get("href") or n.get("xlink:href")
            for n in article.select("img, object, image, embed")
            if not any(p.name == "svg" for p in n.parents)]
        recorded_source_assets = [a["source"] for a in audit["assets"] if a["source"] != "inline-svg"]
        if expected_source_assets != recorded_source_assets:
            issues.append({"kind": "source_asset_ledger_mismatch"})
        asset_paths = {a["source"]: a["local"] for a in audit["assets"] if a.get("local")}
        emitted_links = [n.get("href") for n in output.find_all("a", href=True)]
        link_cursor = 0
        for link in article.find_all("a", href=True):
            if any(p.name in {"svg", "math"} or id(p) in decoded_listings for p in link.parents):
                continue
            if any("ltx_listing_data" in p.get("class", []) for p in link.parents):
                continue
            href = link["href"]
            if href.startswith("#"):
                block = audit["source_id_to_block"].get(href[1:])
                if block:
                    href = "#" + block
            href = asset_paths.get(href, href)
            try:
                link_cursor = emitted_links.index(href, link_cursor) + 1
            except ValueError:
                issues.append({"kind": "missing_source_link", "href": href})
        source_ids = [n["id"] for n in [article, *article.find_all(True)]
            if n.get("id") and _structural_anchor(n) and n.name not in {"script", "style", "noscript"}
            and not any(p.name in {"script", "style", "noscript", "math", "svg"} for p in n.parents)]
        for source_id in source_ids:
            if output.find(id=source_id) is None:
                issues.append({"kind": "missing_source_id", "id": source_id})
        expected_equations = []
        for math in article.find_all("math"):
            if any(p.name in {"svg", "math"} or id(p) in decoded_listings for p in math.parents):
                continue
            annotation = math.find("annotation", attrs={"encoding": re.compile("tex", re.I)})
            source = math.get("alttext") or (annotation.get_text() if annotation else None)
            if source is not None:
                expected_equations.append(_normal(source))
        actual_equations = [_normal(code.get_text()) for code in output.find_all("code", attrs={"data-m": True})]
        if expected_equations != actual_equations:
            issues.append({"kind": "equation_sequence_mismatch"})
        expected_mathml = [str(m) for m in article.find_all("math")
            if not any(p.name in {"svg", "math"} or id(p) in decoded_listings for p in m.parents) and not m.get("alttext") and m.find("annotation", attrs={"encoding": re.compile("tex", re.I)}) is None]
        actual_mathml = [code.get_text() for code in output.find_all("code", attrs={"data-mathml": True})]
        if expected_mathml != actual_mathml:
            issues.append({"kind": "mathml_sequence_mismatch"})
        expected_styles = [_semantic_style(n) for n in [article, *article.find_all(True)]
            if _semantic_style(n) and n.name not in {"math", "svg", "img", "object", "image", "embed"}
            and not any(p.name in {"math", "svg"} or id(p) in decoded_listings for p in n.parents)
            and id(n) not in decoded_listings]
        actual_styles = [n.get("style", "") for n in output.find_all(attrs={"data-e": True})]
        if expected_styles != actual_styles:
            issues.append({"kind": "semantic_style_sequence_mismatch"})
        expected_listings = [_listing_source(n) for n in article.select(".ltx_listing") if _listing_source(n) is not None]
        actual_listings = [n.get_text() for n in output.find_all("code", attrs={"data-l": True})]
        if expected_listings != actual_listings:
            issues.append({"kind": "listing_source_mismatch"})
        for listing in article.select(".ltx_listing"):
            if id(listing) not in decoded_listings:
                continue
            visible = _listing_display(listing)
            if _code_display(visible) != _code_display(decoded_listings[id(listing)]):
                issues.append({"kind": "listing_display_source_mismatch", "id": listing.get("id")})
        recorded_svgs = {a.get("key"): a for a in audit["assets"] if a["source"] == "inline-svg"}
        for source_svg in inline_svg_sources(html):
            dependencies = svg_dependencies(source_svg["source"])
            if dependencies:
                issues.append({"kind": "external_svg_dependencies", "key": source_svg["key"], "sources": dependencies})
            record = recorded_svgs.get(source_svg["key"])
            if record is None or record.get("source_sha256") != source_svg["sha256"]:
                issues.append({"kind": "inline_svg_source_mismatch", "key": source_svg["key"]})
            elif record["local"] == "inline":
                if source_svg["source"] not in markdown:
                    issues.append({"kind": "missing_inline_svg", "key": source_svg["key"]})
            elif not output.find("img", attrs={"src": record["local"]}):
                issues.append({"kind": "missing_inline_svg_asset", "key": source_svg["key"]})
        source_tables = [t for t in article.find_all("table") if not any(p.name == "svg" for p in t.parents)]
        output_tables = [t for t in output.find_all("table") if not any(p.name == "svg" for p in t.parents)]
        if len(source_tables) != len(output_tables):
            issues.append({"kind": "table_count_mismatch"})
        for index, (source_table, output_table) in enumerate(zip(source_tables, output_tables)):
            source_cells = source_table.find_all(["td", "th"])
            output_cells = output_table.find_all(["td", "th"])
            if len(source_cells) != len(output_cells) or len(source_table.find_all("tr")) != len(output_table.find_all("tr")):
                issues.append({"kind": "table_structure_mismatch", "index": index})
            for cell_index, (source_cell, output_cell) in enumerate(zip(source_cells, output_cells)):
                for attr in ("rowspan", "colspan", "scope", "style", "align"):
                    if source_cell.get(attr) != output_cell.get(attr):
                        issues.append({"kind": "table_attribute_mismatch", "table": index, "cell": cell_index, "attribute": attr})
    cursor = 0
    for index, span in enumerate(spans):
        needle = _normal(span["source"])
        found = plain.find(needle, cursor)
        if found < 0:
            issues.append({"kind": "missing_source_text", "index": index, "text": needle})
        else:
            cursor = found + len(needle)
    for asset in audit["assets"]:
        if asset["source"] == "inline-svg":
            continue
        local = asset["local"]
        if not local or not output.find("img", attrs={"src": local}):
            issues.append({"kind": "missing_asset", "source": asset["source"]})
    expected_assets = Counter(a["local"] for a in audit["assets"] if a["local"] != "inline")
    actual_assets = Counter(n.get("src") for n in output.find_all("img") if not any(p.name == "svg" for p in n.parents))
    if expected_assets != actual_assets:
        issues.append({"kind": "asset_multiplicity_mismatch"})
    return {"complete": not issues, "issues": issues, "checked_text_spans": len(spans)}


def _normal(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _structural_anchor(node: Tag) -> bool:
    return node.name in {"article", "section", "figure", "table", "h1", "h2", "h3", "h4", "h5", "h6"} or bool(
        set(node.get("class", [])) & {"ltx_bibitem", "ltx_note", "ltx_note_content", "ltx_note_outer", "ltx_equation", "ltx_equationgroup", "ltx_abstract"})


def _semantic_style(node: Tag) -> str:
    declarations = []
    for part in node.get("style", "").split(";"):
        if ":" not in part:
            continue
        key, value = (p.strip() for p in part.split(":", 1))
        if key in {"color", "background-color", "font-weight", "font-style", "font-variant", "text-decoration", "--ltx-fg-color", "--ltx-bg-color"}:
            key = {"--ltx-fg-color": "color", "--ltx-bg-color": "background-color"}.get(key, key)
            declarations.append(f"{key}:{value}")
    classes = node.get("class", [])
    for class_name, declaration in (("ltx_font_bold", "font-weight:bold"), ("ltx_font_italic", "font-style:italic"),
            ("ltx_font_underline", "text-decoration:underline"), ("ltx_font_underlined", "text-decoration:underline"),
            ("ltx_font_smallcaps", "font-variant:small-caps")):
        if class_name in classes:
            declarations.append(declaration)
    return ";".join(dict.fromkeys(declarations))


def _listing_source(node: Tag) -> str | None:
    link = node.select_one('.ltx_listing_data a[href^="data:text/plain;base64,"]')
    if link is None:
        return None
    return base64.b64decode(link["href"].split(",", 1)[1], validate=True).decode("utf-8")


def _code_display(value: str) -> str:
    # LaTeXML applies TeX quote ligatures even to verbatim code. The exact source
    # above retains quote distinctions; this comparison verifies its display.
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", value).replace("␣", " ").replace("…", "...")
        .translate(str.maketrans({"‘": "'", "’": "'", "`": "'", "“": '"', "”": '"'})))


def _listing_display(node: Tag) -> str:
    lines = []
    for line in node.select(".ltx_listingline"):
        copy = BeautifulSoup(str(line), "lxml")
        for tag in copy.select(".ltx_tag_listingline"):
            tag.decompose()
        lines.append(copy.get_text())
    return "".join(lines)


def _outer_svg_nodes(soup):
    return [n for n in soup.find_all("svg") if not any(p.name == "svg" for p in n.parents)]


def _outer_svgs(html: str) -> list[str]:
    result = []
    depth = 0
    start = 0
    for token in re.finditer(r"</?svg(?=[\s/>])[^>]*>", html, re.I):
        closing = token.group().startswith("</")
        if not closing:
            if depth == 0:
                start = token.start()
            if not token.group().endswith("/>"):
                depth += 1
            elif depth == 0:
                result.append(html[start:token.end()])
        else:
            depth -= 1
            if depth == 0:
                result.append(html[start:token.end()])
    return result


def inline_svg_sources(html: str) -> list[dict]:
    """Exact outer article SVG assets, with stable caller-cache mapping keys."""
    soup = BeautifulSoup(html, "lxml")
    article = soup.find("article") or soup.find(class_="ltx_document") or soup.body
    if article is None:
        return []
    raw_mapping = {id(node): raw for node, raw in zip(_outer_svg_nodes(soup), _outer_svgs(html))}
    return [{"key": "inline-svg:" + (node.get("id") or str(index)), "source": raw_mapping[id(node)],
             "sha256": hashlib.sha256(raw_mapping[id(node)].encode("utf-8")).hexdigest()}
            for index, node in enumerate(_outer_svg_nodes(article)) if id(node) in raw_mapping]


def svg_dependencies(source: str) -> list[str]:
    """Dependencies required to display a drawing, excluding ordinary hyperlinks."""
    svg = BeautifulSoup(source, "xml")
    dependencies = []
    for node in svg.find_all(True):
        if node.name in {"image", "img", "use", "script", "link", "iframe", "video", "audio"}:
            for key, value in node.attrs.items():
                if key.split(":")[-1] in {"href", "src"}:
                    dependencies.append(str(value))
        for value in [*map(str, node.attrs.values()), node.get_text() if node.name == "style" else ""]:
            dependencies.extend(match.strip().strip("\"'") for match in re.findall(r"url\(\s*([^)]*)\)", value, re.I))
            if node.name == "style":
                dependencies.extend(re.findall(r'@import\s+[\"\']([^\"\']+)', value, re.I))
    return sorted(set(uri for uri in dependencies if uri and not uri.startswith(("#", "data:"))))


def convert(html: str, asset_mapping: Mapping[str, str] | None = None) -> ConversionResult:
    """Render all article content; ``audit['complete']`` gates publication.

    Asset keys are the exact src/data/href attributes present in the HTML.
    The audit records each source text node, not just aggregate token counts.
    """
    soup = BeautifulSoup(html, "lxml")
    article = soup.find("article") or soup.find(class_="ltx_document") or soup.body
    if article is None:
        raise ValueError("HTML has no article or body")
    assets = asset_mapping or {}
    audit = {"text_spans": [], "math": [], "assets": [], "tables": [],
             "references": [], "footnotes": [], "source_ids": [], "issues": [],
             "source_id_to_block": {}, "listings": [], "unknown_tags": [], "complete": False}
    excluded = {"script", "style", "noscript"}
    known = set("article main nav section div p span a b strong i em u s del small sup sub br hr h1 h2 h3 h4 h5 h6 ul ol li dl dt dd blockquote pre code figure figcaption table thead tbody tfoot tr td th caption colgroup col math img object svg image annotation annotation-xml header footer aside address time abbr wbr embed".split())
    ids_seen: set[str] = set()
    # HTML parsers lowercase SVG attributes (viewBox, preserveAspectRatio).
    # Preserve the original vector markup rather than reserializing its DOM.
    raw_svgs = {id(node): raw for node, raw in zip(_outer_svg_nodes(soup), _outer_svgs(html))}
    svg_sources = {id(node): record for node, record in zip(_outer_svg_nodes(article), inline_svg_sources(html))}
    decoded_listings = {id(n): _listing_source(n) for n in article.select(".ltx_listing") if _listing_source(n) is not None}

    for node in [article, *article.find_all(True)]:
        if node.get("id"):
            block = next((parent for parent in [node, *node.parents]
                if isinstance(parent, Tag) and parent.get("id") and _structural_anchor(parent)), None)
            audit["source_id_to_block"][node["id"]] = block.get("id") if block else None

    def anchor(node: Tag) -> str:
        source_id = node.get("id")
        if not source_id or source_id in ids_seen or not _structural_anchor(node):
            return ""
        ids_seen.add(source_id)
        audit["source_ids"].append(source_id)
        return f'<a id="{escape(source_id, quote=True)}"></a>'

    expected_nodes = []
    for descendant in article.descendants:
        if not isinstance(descendant, NavigableString) or descendant.__class__.__name__ in {"Comment", "Doctype"}:
            continue
        if any(parent.name in excluded | {"math", "svg"} or id(parent) in decoded_listings for parent in descendant.parents):
            continue
        if _normal(str(descendant)):
            expected_nodes.append(descendant)
    source_indices = {id(node): index for index, node in enumerate(expected_nodes)}

    def text(value: str, context: str, source_node) -> str:
        original = value
        # Entities preserve literal metacharacters in Markdown and HTML cells.
        value = escape(value, quote=False)
        value = re.sub(r"([`*_\[\]\\])", lambda m: f"&#{ord(m[0])};", value)
        if _normal(value):
            audit["text_spans"].append({"index": len(audit["text_spans"]),
                "source_index": source_indices[id(source_node)],
                "source": original, "context": context, "emitted": value})
        return value

    def asset(node: Tag) -> str:
        uri = node.get("src") or node.get("data") or node.get("href") or node.get("xlink:href")
        alt = node.get("alt") or node.get("title") or "Figure asset"
        if not uri:
            audit["issues"].append({"kind": "asset_without_source", "id": node.get("id")})
            return str(node)
        local = assets.get(uri)
        audit["assets"].append({"source": uri, "local": local, "alt": alt, "tag": node.name})
        if local is None:
            audit["issues"].append({"kind": "unresolved_asset", "source": uri})
            local = uri
        # HTML images avoid Markdown's ambiguous parsing of parentheses in paths.
        result = f'<img src="{escape(local, quote=True)}" alt="{escape(alt, quote=True)}" />'
        if node.name == "object":
            result += children(node)  # Preserve fallback descriptions/links, if any.
        return result

    def children(node: Tag, table: bool = False) -> str:
        return "".join(render(child, table) for child in node.children)

    def render(node, table: bool = False) -> str:
        if isinstance(node, NavigableString):
            if node.__class__.__name__ in {"Comment", "Doctype"}:
                return ""
            return text(str(node), getattr(node.parent, "name", "text"), node)
        if not isinstance(node, Tag) or node.name in excluded:
            return ""
        name = node.name
        if name not in known:
            audit["unknown_tags"].append(name)
        if name in {"video", "audio", "iframe", "canvas", "picture", "source"}:
            audit["issues"].append({"kind": "unsupported_graphical_content", "tag": name, "id": node.get("id")})
            # Keep fallback text in the ledger, but never certify an unsupported
            # interactive element as a complete static scientific representation.
            children(node, table)
            return str(node)
        prefix = anchor(node)
        classes = node.get("class", [])
        if "ltx_bibitem" in classes:
            audit["references"].append(node.get("id"))
        if any(c in classes for c in ("ltx_note", "ltx_note_content", "ltx_note_outer")):
            audit["footnotes"].append(node.get("id"))
        if name == "math":
            annotation = node.find("annotation", attrs={"encoding": re.compile("tex", re.I)})
            tex = node.get("alttext") or (annotation.get_text() if annotation else None)
            source = tex if tex is not None else str(node)
            audit["math"].append({"id": node.get("id"), "source": source,
                "representation": "tex" if tex is not None else "mathml"})
            # LaTeXML can embed actual drawings in MathML mtext. TeX source alone
            # references those graphics without preserving their visual content.
            graphics = "".join(render(svg) for svg in _outer_svg_nodes(node))
            if tex is None:
                # Exact MathML survives even when no TeX source was supplied.
                return prefix + '<pre><code data-mathml>' + escape(source) + '</code></pre>' + graphics
            return prefix + '<code data-m>' + escape(tex) + '</code>' + graphics
        if name in {"img", "object", "image", "embed"}:
            return prefix + asset(node)
        if name == "svg":
            # Inline vector graphics retain every path/text attribute.
            raw = raw_svgs.get(id(node))
            if raw is None:
                audit["issues"].append({"kind": "inline_svg_source_unavailable"})
                raw = str(node)
            record = svg_sources.get(id(node), {})
            local = assets.get(record.get("key"), "inline")
            audit["assets"].append({"source": "inline-svg", "key": record.get("key"),
                "source_sha256": record.get("sha256"), "local": local, "tag": name})
            # Keep vector bytes intact, while exposing downloadable code embedded
            # in SVG foreignObject as exact searchable text beside the figure.
            code = "".join(render(listing) for listing in node.select(".ltx_listing")
                if _listing_source(listing) is not None)
            if local != "inline":
                return prefix + f'<img src="{escape(local, quote=True)}" alt="Inline vector figure" />' + code
            return prefix + raw + code
        if name == "table":
            audit["tables"].append({"id": node.get("id"),
                "rows": len(node.find_all("tr")),
                "cells": [{"text": c.get_text(" ", strip=True), "rowspan": c.get("rowspan", "1"),
                           "colspan": c.get("colspan", "1")} for c in node.find_all(["td", "th"])]})
            style = _semantic_style(node)
            attrs = f' style="{escape(style, quote=True)}" data-e' if style else ""
            return prefix + f"\n<table{attrs}>" + children(node, True) + "</table>\n\n"
        if "ltx_listing" in classes:
            source = _listing_source(node)
            if source is not None:
                arrow = node.select_one(".ltx_listing_data")
                visible = escape(arrow.get_text() if arrow else "", quote=False)
                encoded = escape(source, quote=False)
                encoded = re.sub(r"([`*_\[\]\\])", lambda m: f"&#{ord(m[0])};", encoded)
                audit["listings"].append({"id": node.get("id"), "source": source})
                return prefix + visible + '<pre><code data-l>' + encoded + '</code></pre>'
        content = children(node, table)
        semantic_style = _semantic_style(node)
        if semantic_style and not (name == "span" or (table and name in {"thead", "tbody", "tfoot", "tr", "td", "th", "caption", "colgroup", "col"})):
            content = f'<span data-e style="{escape(semantic_style, quote=True)}">' + content + '</span>'
        if table and name in {"thead", "tbody", "tfoot", "tr", "td", "th", "caption", "colgroup", "col"}:
            attributes = "".join(f' {key}="{escape(str(node[key]), quote=True)}"'
                for key in ("rowspan", "colspan", "scope", "style", "align", "class") if key in node.attrs)
            if semantic_style:
                content = f'<span data-e style="{escape(semantic_style, quote=True)}">' + content + '</span>'
            return prefix + f"<{name}{attributes}>" + content + f"</{name}>"
        if re.fullmatch(r"h[1-6]", name):
            return "\n\n" + prefix + "\n" + "#" * int(name[1]) + " " + content.strip() + "\n\n"
        if name == "a":
            href = node.get("href")
            if href:
                if href.startswith("#"):
                    block = audit["source_id_to_block"].get(href[1:])
                    if block:
                        href = "#" + block
                return prefix + f'<a href="{escape(assets.get(href, href), quote=True)}">' + content + "</a>"
        if name in {"b", "strong", "i", "em", "u", "s", "del", "sup", "sub"}:
            return prefix + f"<{name}>" + content + f"</{name}>"
        # LaTeXML often represents significant bold/color/underline in spans.
        if name == "span" and (node.get("style") or any(re.search(r"bold|italic|underline|color|smallcaps", c) for c in classes)):
            if semantic_style:
                return prefix + f'<span data-e style="{escape(semantic_style, quote=True)}">' + content + '</span>'
            # Font sizing is typesetting; retain semantic emphasis and colors.
            style = re.sub(r"font-size\s*:[^;]+;?", "", node.get("style", ""))
            if "ltx_font_bold" in classes:
                style += ";font-weight:bold"
            if "ltx_font_italic" in classes:
                style += ";font-style:italic"
            if "ltx_font_underline" in classes:
                style += ";text-decoration:underline"
            declarations = [part.strip() for part in style.split(";") if part.strip()]
            wrappers = []
            remaining = []
            for declaration in declarations:
                if declaration.replace(" ", "") in {"font-weight:bold", "font-weight:700"}:
                    wrappers.append("b")
                elif declaration.replace(" ", "") == "font-style:italic":
                    wrappers.append("i")
                elif declaration.replace(" ", "") == "text-decoration:underline":
                    wrappers.append("u")
                else:
                    remaining.append(declaration)
            for wrapper in dict.fromkeys(wrappers):
                content = f"<{wrapper}>" + content + f"</{wrapper}>"
            if not remaining and not any("smallcaps" in c for c in classes):
                return prefix + content
            style = ";".join(remaining)
            return prefix + f'<span class="{escape(" ".join(classes), quote=True)}" style="{escape(style, quote=True)}">' + content + "</span>"
        if name == "br":
            return prefix + "<br />\n"
        if name == "hr":
            return prefix + "\n---\n"
        if name in {"ul", "ol", "li", "dl", "dt", "dd"}:
            # HTML lists preserve nesting and custom numbering exactly.
            attrs = "".join(f' {k}="{escape(str(node[k]), quote=True)}"' for k in ("start", "type", "value") if k in node.attrs)
            return prefix + f"<{name}{attrs}>" + content + f"</{name}>\n"
        if name in {"pre", "code"}:
            return prefix + f"<{name}>" + content + f"</{name}>"
        if name in {"p", "section", "article", "div", "figure", "figcaption", "blockquote", "header", "footer", "aside", "address"}:
            return prefix + "\n\n" + content + "\n\n"
        return prefix + content

    rendered = render(article)
    verbatim = _outer_svgs(rendered) + re.findall(r'<pre><code data-l>.*?</code></pre>', rendered, re.S)
    for index, source in enumerate(verbatim):
        rendered = rendered.replace(source, f"\x00verbatim{index}\x00")
    markdown = re.sub(r"\n[ \t]*\n(?:[ \t]*\n)+", "\n\n", rendered).strip() + "\n"
    for index, source in enumerate(verbatim):
        markdown = markdown.replace(f"\x00verbatim{index}\x00", source)
    covered = [entry["source_index"] for entry in audit["text_spans"]]
    audit["expected_text_spans"] = len(expected_nodes)
    if covered != list(range(len(expected_nodes))):
        audit["issues"].append({"kind": "source_coverage_mismatch", "covered": covered,
            "expected": len(expected_nodes)})
    # Each emitted span must occur in DOM order, including repeated content. This
    # catches real omissions/reordering rather than accepting matching totals.
    haystack = _normal(markdown)
    cursor = 0
    for entry in audit["text_spans"]:
        needle = _normal(entry["emitted"])
        position = haystack.find(needle, cursor)
        entry["verified"] = position >= 0
        if position < 0:
            audit["issues"].append({"kind": "missing_text_span", "index": entry["index"], "text": needle})
        else:
            cursor = position + len(needle)
    for equation in audit["math"]:
        equation["verified"] = escape(equation["source"]) in markdown
        if not equation["verified"]:
            audit["issues"].append({"kind": "missing_math", "id": equation["id"]})
    audit["unknown_tags"] = sorted(set(audit["unknown_tags"]))
    audit["independent_verification"] = verify(markdown, audit, html)
    audit["complete"] = not audit["issues"] and audit["independent_verification"]["complete"]
    return ConversionResult(markdown, audit)
