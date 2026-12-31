"""PDF reading views with complete, independently checked visual page coverage."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
import signal
import unicodedata

import pymupdf


@dataclass
class ConversionResult:
    markdown: str
    audit: dict


def sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def tokens(text: str) -> Counter:
    text = unicodedata.normalize("NFKC", text).replace("\u00ad", "")
    text = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", text)
    return Counter(re.findall(r"[^\W_]+", text.casefold()))


def fence(text: str) -> str:
    runs = re.findall(r"`+", text)
    delimiter = "`" * max(3, 1 + max(map(len, runs), default=0))
    return f"{delimiter}text\n{text.rstrip()}\n{delimiter}"


def page_links(page) -> list[dict]:
    links = []
    for link in page.get_links():
        record = {key: list(value) if isinstance(value, (pymupdf.Rect, pymupdf.Point)) else value
                  for key, value in link.items()}
        record["text"] = page.get_textbox(link["from"])
        links.append(record)
    return links


def render_visual(pdf_path: Path, output_dir: Path, dpi: int = 200) -> ConversionResult:
    """Every page is rendered to lossless PNG and checked against the renderer."""
    output_dir.mkdir(parents=True, exist_ok=True)
    pages_dir = output_dir / "pages"
    pages_dir.mkdir(exist_ok=True)
    records = []
    body = [
        "# Complete PDF page edition",
        "",
        "Every page includes its complete rendered visual and unabridged native text. "
        "Native text may have incorrect reading order or mathematical notation; "
        "the page image supplies the exact visual content at 200 dpi. "
        "The linked original PDF retains vector detail and original resolution.",
        "",
        f"[Original PDF](../../{pdf_path.name.replace(' ', '%20')})",
        "",
    ]
    with pymupdf.open(pdf_path) as doc:
        for index, page in enumerate(doc):
            number = index + 1
            image_path = pages_dir / f"{number:04}.png"
            pixmap = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
            pixmap.save(image_path)
            saved = pymupdf.Pixmap(str(image_path))
            if (saved.width, saved.height, saved.samples) != (
                pixmap.width, pixmap.height, pixmap.samples
            ):
                raise ValueError(f"Page {number}: PNG does not preserve rendered pixels")
            native = page.get_text("text", sort=False)
            native_path = pages_dir / f"{number:04}.txt"
            native_path.write_text(native, encoding="utf-8")
            vector_path = pages_dir / f"{number:04}.svg"
            vector_path.write_text(page.get_svg_image(text_as_path=True), encoding="utf-8")
            links = page_links(page)
            body.extend([
                f"## Page {number}", "",
                f"![Complete PDF page {number}](pages/{number:04}.png)", "",
                f"[Vector page for full-resolution detail](pages/{number:04}.svg)", "",
                "<details>", "<summary>Unabridged native page text</summary>", "",
                fence(native), "", "</details>", "",
            ])
            if links:
                body.extend([
                    "<details>", "<summary>Original PDF hyperlinks and destinations</summary>", "",
                    fence(json.dumps(links, ensure_ascii=False, indent=2)),
                    "", "</details>", "",
                ])
            records.append({
                "page": number,
                "image": f"pages/{number:04}.png",
                "image_sha256": sha256(image_path),
                "pixel_sha256": hashlib.sha256(pixmap.samples).hexdigest(),
                "width": pixmap.width,
                "height": pixmap.height,
                "dpi": dpi,
                "native_text": f"pages/{number:04}.txt",
                "native_text_sha256": sha256(native_path),
                "vector": f"pages/{number:04}.svg",
                "vector_sha256": sha256(vector_path),
                "native_characters": len(native),
                "pixel_roundtrip_verified": True,
                "links": links,
            })
        metadata = dict(doc.metadata)
        outline = doc.get_toc()
        page_count = len(doc)
    markdown = "\n".join(body)
    for record in records:
        if f"]({record['image']})" not in markdown:
            raise ValueError(f"Missing page link: {record['page']}")
        native = (output_dir / record["native_text"]).read_bytes().decode("utf-8")
        if native.rstrip() not in markdown:
            raise ValueError(f"Missing native transcript: {record['page']}")
    return ConversionResult(markdown, {
        "format": "pdf-visual",
        "pdf_sha256": sha256(pdf_path),
        "page_count": page_count,
        "metadata": metadata,
        "outline": outline,
        "pages": records,
        "complete_visual_coverage": len(records) == page_count,
        "complete_native_text_coverage": True,
        "semantic_text_verified": False,
        "verification_scope": "Every PDF page, native transcript and rendered pixel; "
            "not an assertion that PDF text extraction preserves notation or reading order.",
    })


def convert(pdf_path: Path, output_dir: Path) -> ConversionResult:
    """Readable Markdown plus page-local visual evidence, never silent omissions."""
    import pymupdf4llm

    pymupdf4llm.use_layout(False)
    visual = render_visual(pdf_path, output_dir)
    def extraction_timeout(_signum, _frame):
        raise TimeoutError("Layout extraction exceeded its 120-second budget; full page content retained")

    previous_handler = signal.signal(signal.SIGALRM, extraction_timeout)
    signal.alarm(120)
    try:
        chunks = pymupdf4llm.to_markdown(
            str(pdf_path), page_chunks=True, show_progress=False,
        )
        chunk_map = {chunk["metadata"]["page_number"]: chunk["text"] for chunk in chunks}
        extractor_error = None
    except Exception as error:
        chunk_map = {}
        extractor_error = f"{type(error).__name__}: {error}"
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous_handler)
    title = visual.audit["metadata"].get("title") or pdf_path.stem
    body = [
        f"# {title}", "",
        f"[Original PDF](../../{pdf_path.name.replace(' ', '%20')}) · "
        "[Complete page edition](visual.md)", "",
        "This PDF-derived edition includes all pages. Extracted text is searchable, "
        "but mathematical notation, tables, and reading order require checking "
        "the complete page images embedded below. No page content is omitted "
        "from those images.", "",
    ]
    with pymupdf.open(pdf_path) as doc:
        for index, page in enumerate(doc):
            number = index + 1
            native = page.get_text("text", sort=False)
            readable = chunk_map.get(number, "").strip()
            missing = tokens(native) - tokens(readable)
            record = visual.audit["pages"][index]
            record["readable_missing_native_tokens"] = sum(missing.values())
            record["native_supplement_included"] = bool(missing) or not readable
            body.extend([f"## Page {number}", "", readable, ""])
            if record["native_supplement_included"]:
                body.extend([
                    "<details>", "<summary>Native text supplement: extraction omissions</summary>",
                    "", fence(native), "", "</details>", "",
                ])
            body.extend([
                f"![Complete visual content of page {number}](pages/{number:04}.png)", "",
                f"[Full-resolution vector page](pages/{number:04}.svg)", "",
            ])
    visual.audit.update({
        "format": "pdf-markdown-with-visuals",
        "extractor": "pymupdf4llm, deterministic legacy layout",
        "extractor_error": extractor_error,
        "complete": visual.audit["complete_visual_coverage"],
        "text_status": "requires visual checking for notation and layout",
    })
    (output_dir / "visual.md").write_text(visual.markdown, encoding="utf-8")
    return ConversionResult("\n".join(body), visual.audit)
