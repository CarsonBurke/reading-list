from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import pymupdf

sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))
import paper_pdf


class PdfEditionTest(unittest.TestCase):
    def make_pdf(self, path):
        with pymupdf.open() as doc:
            page = doc.new_page(width=300, height=200)
            page.insert_text((20, 30), "A formula: x = y + 2. Unique omitted passage.")
            page.draw_circle((100, 100), 35, color=(1, 0, 0))
            doc.new_page(width=300, height=200)
            doc.save(path)

    def test_visual_includes_blank_page_and_exact_native_text(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pdf = root / "paper.pdf"
            self.make_pdf(pdf)
            result = paper_pdf.render_visual(pdf, root / "edition")
            self.assertTrue(result.audit["complete_visual_coverage"])
            self.assertEqual(result.audit["page_count"], 2)
            self.assertIn("Unique omitted passage.", result.markdown)
            self.assertIn("pages/0002.png", result.markdown)
            self.assertTrue(all(p["pixel_roundtrip_verified"] for p in result.audit["pages"]))
            self.assertFalse(result.audit["semantic_text_verified"])

    def test_missing_extracted_text_is_retained_and_not_certified(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pdf = root / "paper.pdf"
            self.make_pdf(pdf)
            with patch("pymupdf4llm.to_markdown", return_value=[
                {"metadata": {"page_number": 1}, "text": "A formula: x = y + 2."},
            ]):
                result = paper_pdf.convert(pdf, root / "edition")
            self.assertIn("Unique omitted passage.", result.markdown)
            self.assertTrue(result.audit["pages"][0]["native_supplement_included"])
            self.assertTrue(result.audit["pages"][1]["native_supplement_included"])
            self.assertFalse(result.audit["semantic_text_verified"])

    def test_transcript_fence_cannot_be_closed_by_source_text(self):
        text = "Literal ``` markers and ```` longer markers."
        self.assertTrue(paper_pdf.fence(text).startswith("`````text"))


if __name__ == "__main__":
    unittest.main()
