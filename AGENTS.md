# Reading List — Agent Instructions

Filename format: `YYYY-author-short-topic.pdf` (`0000` if undated).

`INDEX.md` is the master index. Entry format:

```
- [filename](filename)
  - one-line description
```

On new paper: read page 1-2 for year/author/topic, rename to convention, add to correct `INDEX.md` section (create section if needed, keep alphabetical). On removal: delete entry from index.

## to-organize/

Some papers are unprocessed and need to be aligned to the format `YYYY-author-short-topic.pdf`, moved to repo root, and added to `INDEX.md`.

## Markdown editions

Maintain `markdown/` alongside the PDF library. Read `markdown/README.md` for the
conversion and verification contract. After adding or replacing a PDF, run:

```sh
uv run --project tools python tools/convert_papers.py paper-filename.pdf
uv run --project tools python tools/convert_papers.py paper-filename.pdf --verify --deep
```

Keep the authoritative PDF and complete visual/native-text edition. Never replace
content with a summary or claim that PDF text extraction preserves mathematical
notation and reading order. Only source-audited HTML editions may claim verified
semantic text coverage; exact versions, figures, tables, references, and appendices
must be retained. Read figures as well as their captions.

After converter changes, run the tests, regenerate affected editions, and verify
the library. Fix failed audits or clearly use the complete PDF page edition; do
not weaken checks to make a conversion pass. On removal or renaming, maintain
the matching edition directory and regenerate `markdown/INDEX.md`.
