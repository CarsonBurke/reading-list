# Reading papers as an agent

Start with [INDEX.md](INDEX.md). Each PDF has a directory named after its filename
and a complete `paper.md` reading edition. Search these Markdown files with `rg`,
read the relevant sections, and inspect linked figures directly. Captions do not
replace figures.

## What is verified

**HTML editions:** the converter checks every article text span in DOM
order, every equation's exact source notation (including repeated equations),
table rows/cells and merged-cell attributes, structural anchors, references,
footnotes, and local figure assets. Figures include PNG and SVG objects, not
just `<img>` tags. All references and appendices are retained. Verification is
repeated against the cached input after writing the Markdown.

Exact math source is kept as code rather than rewritten into approximate prose.
Complex tables retain inline HTML to preserve their cell structure. Font sizes
and site chrome are omitted; semantic emphasis, colors, and data remain.

**PDF editions:** all pages have lossless PNG renders at 200 dpi, embedded in
the Markdown together with readable extracted text. Native text omitted by the
layout extractor is included as an explicit supplement. Original PDF hyperlink
destinations are retained in the page edition and audit; document outlines are
retained in the audit. Link text-box snippets are derived reading hints, not
authoritative PDF metadata; exact destinations are verified independently. Each page
also has an SVG vector render with text converted to paths for detailed inspection.
The saved PNG pixels are
compared with the source page renderer, and every unabridged native transcript is
checked against the original PDF. These editions preserve complete visual page
content, but their extracted notation and reading order are **not certified**.
Use the page images for equations, tables, figures, and ambiguous text.

Every edition also has `visual.md`: the complete original-PDF page edition,
including unabridged native text. Thus a source HTML conversion that differs from
the PDF does not remove PDF-only information from the Markdown library. Source
HTML coverage does not establish that arXiv's own HTML conversion is perfect.
Vector page renders and the original PDF remain linked for detail beyond the
PNG resolution; the original PDF is the authoritative source.

`manifest.json` records source and output hashes, exact arXiv version, tool hashes,
asset hashes, and verification scope. `audit.json` contains the source-content
ledger and per-page evidence. Both are for verification; agents normally need
only `paper.md` and its figures.

## Rebuild and verify

From the repository root:

```sh
uv run --project tools python tools/convert_papers.py
uv run --project tools python tools/convert_papers.py --verify
uv run --project tools python tools/convert_papers.py --verify --deep
uv run --project tools python -m unittest discover -s tests -v
```

The first command converts new PDFs and rechecks existing editions. `--deep`
independently re-renders every PDF page and compares its pixels with the saved
image, and regenerates each vector page to compare it with the saved SVG.
Read-only verification uses up to four independent processes; `--jobs 1`
limits it to one. Conversion itself remains sequential.
To regenerate an edition after changing a converter:

```sh
uv run --project tools python tools/convert_papers.py paper-filename.pdf --rebuild
```

Use `--refresh-sources` to retry an unavailable exact-version HTML source.
Latest-version substitution is never used for an older local PDF. Dependencies
are pinned by `tools/uv.lock`; no OCR or generative model is used by this pipeline.

On adding a paper, keep the original naming/index convention, run the converter
for that filename, and verify the output. A failed source-content audit routes
the paper to the complete PDF visual edition rather than claiming a verified
text conversion. `INDEX.md` distinguishes those two edition types.
