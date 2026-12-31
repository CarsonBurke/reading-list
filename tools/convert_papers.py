"""Build and independently verify source-first Markdown editions of the library."""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tarfile
import time
from urllib.parse import quote, urljoin, urlparse

from bs4 import BeautifulSoup
import pymupdf
import requests

import paper_html
import paper_pdf


ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / "markdown"
TOOL_HASHES = {path.name: hashlib.sha256(path.read_bytes()).hexdigest()
               for path in Path(__file__).parent.glob("*.py")}


def digest(path: Path) -> str:
    return paper_pdf.sha256(path)


def write_json(path: Path, value: dict) -> None:
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def arxiv_version(pdf: Path) -> str | None:
    with pymupdf.open(pdf) as doc:
        text = "\n".join(page.get_text() for page in list(doc)[:2])
    match = re.search(
        r"(?:arXiv\s*:\s*|arxiv\.org/(?:abs|pdf)/)(\d{4}\.\d{4,5}v\d+)",
        text, re.IGNORECASE,
    )
    return match.group(1) if match else None


def get(url: str) -> bytes:
    response = requests.get(url, timeout=(15, 90), headers={
        "User-Agent": "ReadingListArchive/1.0 (personal scholarly archive)",
    })
    response.raise_for_status()
    return response.content


def asset_uris(html: str) -> list[str]:
    soup = BeautifulSoup(html, "lxml")
    article = soup.find("article") or soup.find(class_="ltx_document")
    if article is None:
        raise ValueError("Response does not contain a scientific article")
    uris = []
    for element in article.select("img, object, image, embed"):
        uri = element.get("src") or element.get("data") or element.get("href") or element.get("xlink:href")
        if uri and not uri.startswith("data:"):
            uris.append(uri)
    return list(dict.fromkeys(uris))


def check_asset(path: Path) -> None:
    if not path.stat().st_size:
        raise ValueError(f"Empty asset: {path}")
    if path.suffix.casefold() == ".svg":
        from lxml import etree
        root = etree.fromstring(path.read_bytes(), etree.XMLParser(resolve_entities=False, no_network=True))
        if etree.QName(root).localname != "svg":
            raise ValueError(f"Asset is not SVG: {path}")
        dependencies = paper_html.svg_dependencies(path.read_text(encoding="utf-8"))
        if dependencies:
            raise ValueError(f"SVG has uncached external visual dependencies: {dependencies}")
    elif path.suffix.casefold() == ".pdf":
        with pymupdf.open(path) as doc:
            if not len(doc):
                raise ValueError(f"Empty PDF figure: {path}")
    else:
        from PIL import Image
        with Image.open(path) as image:
            image.verify()


def source_asset(version: str, basename: str, output: Path) -> bytes:
    archive = output / "source" / "source.tar"
    if not archive.exists():
        archive.write_bytes(get(f"https://arxiv.org/src/{version}"))
    with tarfile.open(archive) as source:
        matches = [member for member in source.getmembers()
                   if member.isfile() and Path(member.name).name == basename]
        if len(matches) != 1:
            raise ValueError(f"No unique exact source asset for {basename}")
        with source.extractfile(matches[0]) as stream:
            return stream.read()


def get_html(version: str, output: Path, refresh: bool = False) -> tuple[str, dict, list[dict]]:
    source = output / "source"
    source.mkdir(exist_ok=True)
    html_path = source / "article.html"
    failure_path = source / "html-unavailable.json"
    url = f"https://arxiv.org/html/{version}"
    if failure_path.exists() and not refresh and not html_path.exists():
        raise ValueError(json.loads(failure_path.read_text())["reason"])
    # A cached source from an earlier PDF version must not certify a replaced PDF.
    stale = html_path.exists() and version not in html_path.read_text(encoding="utf-8")
    if not html_path.exists() or refresh or stale:
        try:
            raw = get(url)
            html = raw.decode("utf-8")
            soup = BeautifulSoup(html, "lxml")
            if soup.find("article") is None:
                raise ValueError("Exact-version HTML is unavailable")
            if version not in html:
                raise ValueError("HTML does not identify the requested exact version")
            html_path.write_bytes(raw)
        except Exception as error:
            write_json(failure_path, {"url": url, "reason": f"{type(error).__name__}: {error}"})
            raise
    html = html_path.read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "lxml")
    base_tag = soup.find("base", href=True)
    base_url = urljoin(url, base_tag["href"]) if base_tag else url
    assets_dir = output / "assets"
    assets_dir.mkdir(exist_ok=True)
    mapping = {}
    records = []
    for uri in asset_uris(html):
        full_url = urljoin(base_url, uri)
        basename = Path(urlparse(full_url).path).name or "figure"
        basename = re.sub(r"[^A-Za-z0-9_.-]", "-", basename)
        prefix = hashlib.sha256(full_url.encode()).hexdigest()[:10]
        local = assets_dir / f"{prefix}-{basename}"
        if not local.exists() or refresh:
            local.write_bytes(get(full_url))
        provenance = "html-asset"
        try:
            check_asset(local)
        except Exception:
            local.write_bytes(get(full_url))
            try:
                check_asset(local)
            except Exception:
                local.write_bytes(source_asset(version, basename, output))
                check_asset(local)
                provenance = "exact-version-source-archive"
        mapping[uri] = local.relative_to(output).as_posix()
        records.append({"source": uri, "url": full_url, "path": mapping[uri], "sha256": digest(local),
                        "provenance": provenance})
    for item in paper_html.inline_svg_sources(html):
        local = assets_dir / f"inline-{item['sha256'][:16]}.svg"
        raw = item["source"].encode("utf-8")
        if not local.exists() or local.read_bytes() != raw:
            local.write_bytes(raw)
        if digest(local) != item["sha256"]:
            raise ValueError("Inline SVG source changed while caching")
        mapping[item["key"]] = local.relative_to(output).as_posix()
        records.append({"source": item["key"], "path": mapping[item["key"]],
                        "sha256": item["sha256"], "provenance": "exact-inline-svg"})
    return html, mapping, records


def source_header(pdf: Path, mode: str, version: str | None) -> str:
    links = f"[Original PDF](../../{quote(pdf.name)}) · [Complete PDF page edition](visual.md)"
    if mode == "html":
        links += f" · [Exact-version HTML](https://arxiv.org/html/{version})"
        note = "Complete article text, equations, tables, captions, references and appendices "
        note += "are verified against the exact-version HTML. Figures are local assets. "
        note += "The independent PDF page edition preserves every page for cross-checking "
        note += "HTML/PDF discrepancies. Read figures as well as their captions."
    else:
        note = "PDF-derived searchable Markdown with complete page visuals. "
        note += "Text extraction is not certified for mathematical notation or reading order; "
        note += "inspect the embedded page images for those parts."
    return links + "\n\n" + note + "\n\n---\n\n"


def enrich_pdf_links(pdf: Path, output: Path) -> None:
    """Add PDF link destinations to prior editions without re-rendering pixels."""
    manifest_path = output / "manifest.json"
    if not manifest_path.exists():
        return
    manifest = json.loads(manifest_path.read_text())
    audit_path = output / "audit.json"
    audit = json.loads(audit_path.read_text())
    if all("links" in page and "vector" in page for page in audit["pdf"]["pages"]):
        return
    if digest(pdf) != manifest["pdf_sha256"]:
        return
    changed_paths = {"audit.json", "visual.md"}
    for record in manifest["files"]:
        if record["path"] in changed_paths and digest(output / record["path"]) != record["sha256"]:
            return
    destination = []
    vector_added = []
    links_added = False
    with pymupdf.open(pdf) as doc:
        for record, page in zip(audit["pdf"]["pages"], doc):
            links_added |= "links" not in record
            record["links"] = paper_pdf.page_links(page)
            if record["links"]:
                destination.append({"page": record["page"], "links": record["links"]})
            if "vector" not in record:
                vector_path = output / "pages" / f"{record['page']:04}.svg"
                vector_path.write_text(page.get_svg_image(text_as_path=True), encoding="utf-8")
                record["vector"] = vector_path.relative_to(output).as_posix()
                record["vector_sha256"] = digest(vector_path)
                vector_added.append(record["vector"])
        audit["pdf"]["outline"] = doc.get_toc()
    visual_path = output / "visual.md"
    visual = visual_path.read_bytes().decode("utf-8")
    if links_added:
        visual += "\n## Original PDF link destinations and outline\n\n"
        visual += "<details>\n<summary>Source navigation metadata</summary>\n\n"
        visual += paper_pdf.fence(json.dumps({"pages": destination, "outline": audit["pdf"]["outline"]},
                                            ensure_ascii=False, indent=2))
        visual += "\n\n</details>\n"
    if vector_added:
        visual += "\n## Full-resolution vector pages\n\n"
        visual += "\n".join(f"- [Page {int(Path(path).stem)}]({path})" for path in vector_added) + "\n"
    visual_path.write_text(visual, encoding="utf-8")
    write_json(audit_path, audit)
    for record in manifest["files"]:
        if record["path"] in changed_paths:
            record["sha256"] = digest(output / record["path"])
    manifest["files"].extend({"path": path, "sha256": digest(output / path)} for path in vector_added)
    manifest["navigation_enrichment_tools"] = TOOL_HASHES
    write_json(manifest_path, manifest)


def validate_edition(output: Path, deep: bool = False) -> dict:
    manifest = json.loads((output / "manifest.json").read_text())
    pdf = ROOT / manifest["pdf"]
    issues = []
    if digest(pdf) != manifest["pdf_sha256"]:
        issues.append("Source PDF changed")
    for record in manifest["files"]:
        path = output / record["path"]
        if not path.exists() or digest(path) != record["sha256"]:
            issues.append(f"Missing or changed output: {record['path']}")
    audit = json.loads((output / "audit.json").read_text())
    text = (output / "paper.md").read_text(encoding="utf-8")
    if manifest["mode"] == "html":
        verified = paper_html.verify(text, audit["html"], (output / "source/article.html").read_text())
        if not verified["complete"]:
            issues.extend(verified["issues"])
    with pymupdf.open(pdf) as doc:
        records = audit["pdf"]["pages"]
        if audit["pdf"].get("outline") != doc.get_toc():
            issues.append("PDF outline missing/changed")
        if len(doc) != len(records):
            issues.append("PDF page count mismatch")
        visual = (output / "visual.md").read_bytes().decode("utf-8")
        for record, page in zip(records, doc):
            native = page.get_text("text", sort=False)
            path = output / record["native_text"]
            if path.read_bytes().decode("utf-8") != native or native.rstrip() not in visual:
                issues.append(f"Native text missing/changed on page {record['page']}")
            # Text-box snippets are derived hints affected by renderer font settings;
            # verify authoritative hyperlink metadata, with native text checked above.
            def link_metadata(links):
                return [{key: list(value) if isinstance(value, (pymupdf.Rect, pymupdf.Point)) else value
                         for key, value in link.items() if key != "text"} for link in links]
            if "links" not in record or link_metadata(record["links"]) != link_metadata(page.get_links()):
                issues.append(f"PDF hyperlinks missing/changed on page {record['page']}")
            image = output / record["image"]
            if f"]({record['image']})" not in visual:
                issues.append(f"Page image omitted from visual.md: {record['page']}")
            if not record.get("vector") or f"]({record['vector']})" not in visual:
                issues.append(f"Vector page omitted from visual.md: {record['page']}")
            if deep:
                expected = page.get_pixmap(dpi=record["dpi"], colorspace=pymupdf.csRGB, alpha=False)
                actual = pymupdf.Pixmap(str(image))
                if (expected.width, expected.height, expected.samples) != (actual.width, actual.height, actual.samples):
                    issues.append(f"Page pixels differ: {record['page']}")
                vector = output / record["vector"]
                if vector.read_bytes().decode("utf-8") != page.get_svg_image(text_as_path=True):
                    issues.append(f"Vector page differs from source: {record['page']}")
    return {"passed": not issues, "issues": issues, "mode": manifest["mode"],
            "pages": audit["pdf"]["page_count"]}


def build(pdf: Path, rebuild: bool = False, refresh: bool = False) -> dict:
    output = DEST / pdf.stem
    output.mkdir(parents=True, exist_ok=True)
    enrich_pdf_links(pdf, output)
    if (output / "manifest.json").exists() and not rebuild and not refresh:
        validation = validate_edition(output)
        previous = json.loads((output / "manifest.json").read_text())
        converters_match = all(previous["tools"].get(name) == TOOL_HASHES.get(name)
                               for name in ("paper_html.py", "paper_pdf.py"))
        # Metadata-only enrichment upgrades page vectors and source navigation
        # without pretending that the earlier text extractor was rerun.
        if previous["mode"] == "pdf" and not (output / "source/article.html").exists():
            converters_match = previous["tools"].get("paper_pdf.py") == TOOL_HASHES.get("paper_pdf.py") or previous.get("navigation_enrichment_tools", {}).get("paper_pdf.py") == TOOL_HASHES.get("paper_pdf.py")
        lock_matches = previous.get("dependency_lock_sha256") == digest(Path(__file__).parent / "uv.lock")
        if validation["passed"] and converters_match and lock_matches:
            return previous
    version = arxiv_version(pdf)
    html = None
    assets = []
    html_result = None
    source_issue = None
    if version:
        try:
            html, mapping, assets = get_html(version, output, refresh)
            html_result = paper_html.convert(html, mapping)
            if not html_result.audit["complete"]:
                write_json(output / "html-rejected.json", html_result.audit)
                source_issue = "HTML conversion did not pass its independent content audit"
                html_result = None
        except Exception as error:
            source_issue = f"{type(error).__name__}: {error}"
    else:
        source_issue = "No exact arXiv version found in the local PDF; latest-version substitution refused"
    if html_result:
        mode = "html"
        visual = None
        if (output / "audit.json").exists() and (output / "visual.md").exists():
            previous = json.loads((output / "audit.json").read_text())["pdf"]
            old_manifest = json.loads((output / "manifest.json").read_text())
            visual_unchanged = any(
                record["path"] == "visual.md" and record["sha256"] == digest(output / "visual.md")
                for record in old_manifest["files"]
            )
            if visual_unchanged and previous["pdf_sha256"] == digest(pdf) and all(
                (output / p["image"]).exists()
                and digest(output / p["image"]) == p["image_sha256"]
                and (output / p["native_text"]).exists()
                and digest(output / p["native_text"]) == p["native_text_sha256"]
                and "vector" in p
                and (output / p["vector"]).exists()
                and digest(output / p["vector"]) == p["vector_sha256"]
                for p in previous["pages"]
            ):
                visual = paper_pdf.ConversionResult(
                    (output / "visual.md").read_bytes().decode("utf-8"), previous,
                )
        if visual is None:
            visual = paper_pdf.render_visual(pdf, output)
        (output / "visual.md").write_text(visual.markdown, encoding="utf-8")
        markdown = source_header(pdf, mode, version) + html_result.markdown
        pdf_audit = visual.audit
        html_audit = html_result.audit
    else:
        mode = "pdf"
        result = paper_pdf.convert(pdf, output)
        markdown = result.markdown
        pdf_audit = result.audit
        html_audit = None
    (output / "paper.md").write_text(markdown, encoding="utf-8")
    write_json(output / "audit.json", {"pdf": pdf_audit, "html": html_audit,
        "source_issue": source_issue})
    manifest = {
        "pdf": pdf.name,
        "pdf_sha256": digest(pdf),
        "arxiv_version": version,
        "mode": mode,
        "page_count": pdf_audit["page_count"],
        "verification": "source-html-content-and-complete-pdf-pages" if mode == "html"
            else "complete-pdf-pages-and-native-text; extracted-notation-requires-visual-checking",
        "built_at": datetime.now(timezone.utc).isoformat(),
        "source_issue": source_issue,
        "assets": assets,
        "tools": TOOL_HASHES,
        "dependency_lock_sha256": digest(Path(__file__).parent / "uv.lock"),
        "files": [],
    }
    for path in sorted(output.rglob("*")):
        if path.is_file() and path.name != "manifest.json":
            manifest["files"].append({"path": path.relative_to(output).as_posix(), "sha256": digest(path)})
    write_json(output / "manifest.json", manifest)
    result = validate_edition(output)
    if not result["passed"]:
        raise ValueError(f"Post-write verification failed: {result['issues'][:5]}")
    return manifest


def write_index() -> None:
    rows = ["# Markdown paper library", "",
        "Complete editions of the root PDF library. HTML editions have independent "
        "source-content checks; PDF editions preserve every page visually and every "
        "native text transcript. See [the workflow and verification scope](README.md).", "",
        "| Paper | Pages | Edition |", "| --- | ---: | --- |"]
    for output in sorted(DEST.iterdir()):
        manifest_path = output / "manifest.json"
        if not manifest_path.exists():
            continue
        manifest = json.loads(manifest_path.read_text())
        link = quote(output.name) + "/paper.md"
        label = manifest["pdf"].removesuffix(".pdf")
        mode = "HTML content verified + full PDF pages" if manifest["mode"] == "html" else "PDF text + complete page visuals"
        rows.append(f"| [{label}]({link}) | {manifest['page_count']} | {mode} |")
    (DEST / "INDEX.md").write_text("\n".join(rows) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("papers", nargs="*", help="Root PDF filenames; omit to convert all")
    parser.add_argument("--rebuild", action="store_true")
    parser.add_argument("--refresh-sources", action="store_true")
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--deep", action="store_true", help="Re-render every page for independent pixel verification")
    parser.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1),
                        help="Independent processes for read-only verification (default: up to 4)")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    DEST.mkdir(exist_ok=True)
    pdfs = [ROOT / p for p in args.papers] if args.papers else sorted(ROOT.glob("*.pdf"))
    failures = []
    with ExitStack() as stack:
        verification = None
        if args.verify and args.jobs > 1:
            pool = stack.enter_context(ProcessPoolExecutor(max_workers=args.jobs))
            verification = [pool.submit(validate_edition, DEST / pdf.stem, args.deep) for pdf in pdfs]
        for index, pdf in enumerate(pdfs, 1):
            start = time.monotonic()
            print(f"[{index}/{len(pdfs)}] {pdf.name}", flush=True)
            try:
                if args.verify:
                    result = verification[index - 1].result() if verification else validate_edition(DEST / pdf.stem, deep=args.deep)
                    if not result["passed"]:
                        raise ValueError(result["issues"][:5])
                    print(f"  verified {result['mode']}, {result['pages']} pages", flush=True)
                else:
                    manifest = build(pdf, args.rebuild, args.refresh_sources)
                    print(f"  {manifest['mode']}, {manifest['page_count']} pages, {time.monotonic()-start:.1f}s", flush=True)
                    if manifest["source_issue"]:
                        print(f"  source: {manifest['source_issue'][:220]}", flush=True)
                if not args.verify:
                    write_index()
            except Exception as error:
                failures.append({"pdf": pdf.name, "error": f"{type(error).__name__}: {error}"})
                print(f"  FAILED: {error}", flush=True)
    write_json(DEST / "last-run.json", {"attempted": len(pdfs), "failures": failures,
        "verified_only": args.verify, "deep": args.deep,
        "verification_jobs": args.jobs if args.verify else 1,
        "tools": TOOL_HASHES,
        "dependency_lock_sha256": digest(Path(__file__).parent / "uv.lock"),
        "finished_at": datetime.now(timezone.utc).isoformat()})
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
