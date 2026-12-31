from pathlib import Path
import json
import sys
import tempfile
import unittest
from unittest.mock import patch

import pymupdf

sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))
import convert_papers


class EditionIntegrityTest(unittest.TestCase):
    def test_deep_verification_rejects_vector_changed_with_rehashed_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pdf = root / "example.pdf"
            with pymupdf.open() as doc:
                page = doc.new_page(width=150, height=100)
                page.insert_text((10, 20), "Preserve this figure")
                page.draw_circle((50, 50), 15)
                doc.save(pdf)
            with patch.object(convert_papers, "ROOT", root), patch.object(convert_papers, "DEST", root / "markdown"):
                convert_papers.build(pdf)
                output = root / "markdown/example"
                self.assertTrue(convert_papers.validate_edition(output, deep=True)["passed"])
                vector = output / "pages/0001.svg"
                vector.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
                manifest_path = output / "manifest.json"
                manifest = json.loads(manifest_path.read_text())
                for record in manifest["files"]:
                    if record["path"] == "pages/0001.svg":
                        record["sha256"] = convert_papers.digest(vector)
                convert_papers.write_json(manifest_path, manifest)
                result = convert_papers.validate_edition(output, deep=True)
                self.assertFalse(result["passed"])
                self.assertIn("Vector page differs from source: 1", result["issues"])

    def test_pdf_without_html_is_reused_when_only_html_converter_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pdf = root / "example.pdf"
            with pymupdf.open() as doc:
                page = doc.new_page(width=150, height=100)
                page.insert_text((10, 20), "Source without arxiv version")
                doc.save(pdf)
            with patch.object(convert_papers, "ROOT", root), patch.object(convert_papers, "DEST", root / "markdown"):
                original = convert_papers.build(pdf)
                with patch.dict(convert_papers.TOOL_HASHES, {"paper_html.py": "changed"}), patch("paper_pdf.convert", side_effect=AssertionError("Unnecessary PDF rebuild")):
                    reused = convert_papers.build(pdf)
                self.assertEqual(original["built_at"], reused["built_at"])

    def test_cached_html_of_another_version_is_refetched(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            (output / "source").mkdir()
            (output / "source/article.html").write_text("<html><article>2604.16648v1</article></html>")
            fresh = b"<html><article>2604.16648v3</article></html>"
            with patch.object(convert_papers, "get", return_value=fresh) as get:
                html, _, _ = convert_papers.get_html("2604.16648v3", output)
            get.assert_called_once_with("https://arxiv.org/html/2604.16648v3")
            self.assertIn("2604.16648v3", html)

    def test_link_hint_is_uncertified_but_original_destination_is_checked(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pdf = root / "example.pdf"
            with pymupdf.open() as doc:
                page = doc.new_page(width=150, height=100)
                page.insert_text((10, 20), "Source link")
                page.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(10, 10, 100, 25), "uri": "https://example.org/source"})
                doc.save(pdf)
            with patch.object(convert_papers, "ROOT", root), patch.object(convert_papers, "DEST", root / "markdown"):
                convert_papers.build(pdf)
                output = root / "markdown/example"
                audit_path = output / "audit.json"
                manifest_path = output / "manifest.json"
                audit = json.loads(audit_path.read_text())
                manifest = json.loads(manifest_path.read_text())
                def save_audit():
                    convert_papers.write_json(audit_path, audit)
                    for record in manifest["files"]:
                        if record["path"] == "audit.json":
                            record["sha256"] = convert_papers.digest(audit_path)
                    convert_papers.write_json(manifest_path, manifest)
                audit["pdf"]["pages"][0]["links"][0]["text"] = "Derived hint varies with glyph bounds"
                save_audit()
                self.assertTrue(convert_papers.validate_edition(output, deep=True)["passed"])
                audit["pdf"]["pages"][0]["links"][0]["uri"] = "https://example.org/wrong"
                save_audit()
                result = convert_papers.validate_edition(output, deep=True)
                self.assertFalse(result["passed"])
                self.assertIn("PDF hyperlinks missing/changed on page 1", result["issues"])

    def test_svg_dependency_gate_rejects_unarchived_visual(self):
        with tempfile.TemporaryDirectory() as directory:
            asset = Path(directory) / "image.svg"
            asset.write_text('<svg xmlns="http://www.w3.org/2000/svg"><image href="missing.png"/></svg>')
            with self.assertRaisesRegex(ValueError, "external visual dependencies"):
                convert_papers.check_asset(asset)


if __name__ == "__main__":
    unittest.main()
