import importlib.util
from pathlib import Path
import sys
import unittest

MODULE = Path(__file__).parents[1] / "tools" / "paper_html.py"
spec = importlib.util.spec_from_file_location("paper_html", MODULE)
paper_html = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = paper_html
spec.loader.exec_module(paper_html)
convert = paper_html.convert


class PaperHtmlTest(unittest.TestCase):
    def test_full_article(self):
        result = convert('''<html><nav>Site chrome</nav><article id="paper">
        <h1>Title</h1><div class="ltx_authors">A. Author</div>
        <section class="ltx_abstract"><h2>Abstract</h2><p>Everything retained.</p></section>
        <h2 id="S1">Method</h2><p>Repeated word. Repeated word.
        <math alttext="x &lt; y_1"><mrow><mi>x</mi></mrow>
        <annotation encoding="application/x-tex">x &lt; y_1</annotation></math>
        <span class="ltx_tag">(1)</span></p>
        <figure id="F1"><figure><img src="figure.png" alt="Plot" /></figure>
        <figcaption>Caption <b>best</b> <span style="color:red">red</span>.</figcaption></figure>
        <figure id="F2"><object data="vector.svg" type="image/svg+xml">Fallback text</object></figure>
        <table id="T1"><tbody><tr><th rowspan="2">Method</th><th colspan="2">Score</th></tr>
        <tr><td><span class="ltx_font_bold">1.25</span></td><td>2.50</td></tr></tbody></table>
        <div class="ltx_note" id="fn1"><sup>1</sup>Footnote text.</div>
        <figure><h3>Algorithm 1</h3><ol start="3"><li>Input x</li><li>Return <i>x</i></li></ol></figure>
        <h2>Appendix</h2><p>Appendix detail.</p>
        <ul><li class="ltx_bibitem" id="bib1">Reference <a href="https://example.org">link</a>.</li></ul>
        </article></html>''', {"figure.png": "assets/f.png", "vector.svg": "assets/v.svg"})
        self.assertTrue(result.audit["complete"], result.audit["issues"])
        self.assertNotIn("Site chrome", result.markdown)
        self.assertEqual(len(result.audit["math"]), 1)
        self.assertEqual(result.markdown.count("x &lt; y_1"), 1)
        self.assertIn('rowspan="2"', result.markdown)
        self.assertIn('colspan="2"', result.markdown)
        self.assertIn('font-weight:bold">1.25', result.markdown)
        self.assertIn('assets/v.svg', result.markdown)
        self.assertIn('Fallback text', result.markdown)
        self.assertEqual(result.audit["references"], ["bib1"])
        self.assertEqual(result.audit["footnotes"], ["fn1"])
        self.assertTrue(all(span["verified"] for span in result.audit["text_spans"]))

    def test_unresolved_asset_blocks_complete(self):
        result = convert('<article><img src="missing.svg" /></article>')
        self.assertFalse(result.audit["complete"])
        self.assertEqual(result.audit["issues"][0]["kind"], "unresolved_asset")

    def test_mathml_fallback_and_unknown_tag_are_retained(self):
        result = convert('<article><custom>Unusual content</custom><math><mi>x</mi></math></article>')
        self.assertTrue(result.audit["complete"], result.audit["issues"])
        self.assertIn("Unusual content", result.markdown)
        self.assertIn("&lt;mi&gt;x&lt;/mi&gt;", result.markdown)
        self.assertEqual(result.audit["unknown_tags"], ["custom"])

    def test_symbols_and_inline_svg(self):
        result = convert('<article><p>A &amp; B &lt; C * D</p><svg viewBox="0 0 10 10"><text>Axis</text><path d="M0 0L1 1" /></svg></article>')
        self.assertTrue(result.audit["complete"], result.audit["issues"])
        self.assertIn('A &amp; B &lt; C &#42; D', result.markdown)
        self.assertIn('<text>Axis</text>', result.markdown)
        self.assertIn('viewBox="0 0 10 10"', result.markdown)

    def test_verifier_detects_removed_text_and_changed_table_span(self):
        html = '<article><p>First passage.</p><p>Second passage.</p><table><tr><td colspan="2">Value</td></tr></table></article>'
        result = convert(html)
        self.assertTrue(result.audit["complete"], result.audit)
        damaged = result.markdown.replace("Second passage.", "").replace('colspan="2"', 'colspan="1"')
        verified = paper_html.verify(damaged, result.audit, html)
        self.assertFalse(verified["complete"])
        self.assertIn("missing_source_text", [issue["kind"] for issue in verified["issues"]])
        self.assertIn("table_attribute_mismatch", [issue["kind"] for issue in verified["issues"]])

    def test_verifier_detects_duplicate_equation_or_asset_removed(self):
        html = '<article><math alttext="x"><mi>x</mi></math><math alttext="x"><mi>x</mi></math><img src="a.png"/><img src="a.png"/></article>'
        result = convert(html, {"a.png": "assets/a.png"})
        self.assertTrue(result.audit["complete"], result.audit)
        damaged = result.markdown.replace('<code data-m>x</code>', '', 1).replace('<img src="assets/a.png" alt="Figure asset" />', '', 1)
        verified = paper_html.verify(damaged, result.audit, html)
        self.assertFalse(verified["complete"])
        self.assertIn("equation_sequence_mismatch", [i["kind"] for i in verified["issues"]])
        self.assertIn("asset_multiplicity_mismatch", [i["kind"] for i in verified["issues"]])

    def test_embed_nonspan_styles_and_mathml_verification(self):
        html = '<article><p style="color:red">Important</p><table><tr><td class="ltx_font_bold">Winner</td></tr></table><embed src="a.svg"/><math><mi>x</mi></math></article>'
        result = convert(html, {"a.svg": "assets/a.svg"})
        self.assertTrue(result.audit["complete"], result.audit)
        self.assertIn('color:red', result.markdown)
        self.assertIn('font-weight:bold', result.markdown)
        self.assertIn('assets/a.svg', result.markdown)
        damaged = result.markdown.replace('color:red', '').replace('&lt;math&gt;&lt;mi&gt;x&lt;/mi&gt;&lt;/math&gt;', '')
        issues = paper_html.verify(damaged, result.audit, html)["issues"]
        self.assertIn('semantic_style_sequence_mismatch', [i['kind'] for i in issues])
        self.assertIn('mathml_sequence_mismatch', [i['kind'] for i in issues])

    def test_listing_uses_exact_downloaded_source_and_whitespace(self):
        import base64
        source = 'def f():\n    return 1\n\n\n\n'
        encoded = base64.b64encode(source.encode()).decode()
        html = f'<article><div class="ltx_listing"><div class="ltx_listing_data"><a href="data:text/plain;base64,{encoded}">⬇</a></div><div class="ltx_listingline"><span class="ltx_font_bold">def</span> f():</div><div class="ltx_listingline"> return 1</div></div></article>'
        result = convert(html)
        self.assertTrue(result.audit['complete'], result.audit)
        self.assertNotIn(encoded, result.markdown)
        self.assertIn(source, result.markdown)
        damaged = result.markdown.replace('    return 1', 'return 1')
        self.assertIn('listing_source_mismatch', [i['kind'] for i in paper_html.verify(damaged,result.audit,html)['issues']])

    def test_unsupported_graphics_fail_and_source_links_are_checked(self):
        result = convert('<article><video src="experiment.mp4">Fallback</video></article>')
        self.assertFalse(result.audit['complete'])
        self.assertIn('<video src="experiment.mp4">Fallback</video>', result.markdown)
        html = '<article><section id="S1"><span id="S1.p1">Passage</span></section><a href="#S1.p1">Reference</a><cite>Ordinary wrapper</cite><img src="a.png"/></article>'
        result = convert(html, {'a.png': 'assets/a.png'})
        self.assertTrue(result.audit['complete'], result.audit)
        damaged = result.markdown.replace('href="#S1"', 'href="#wrong"')
        self.assertIn('missing_source_link', [i['kind'] for i in paper_html.verify(damaged,result.audit,html)['issues']])
        altered = dict(result.audit)
        altered['assets'] = []
        self.assertIn('source_asset_ledger_mismatch', [i['kind'] for i in paper_html.verify(result.markdown,altered,html)['issues']])

    def test_nested_math_svg_and_external_vector_mapping(self):
        html = '<article><nav><a href="#S1">Contents</a></nav><section id="S1"><math alttext="drawing"><mtext><svg id="drawing" viewBox="0 0 2 2">\n\n\n<svg><path d="M0 0L1 1"/></svg><text>Label</text></svg></mtext></math></section></article>'
        result = convert(html)
        self.assertTrue(result.audit['complete'], result.audit)
        sources = paper_html.inline_svg_sources(html)
        self.assertEqual(len(sources), 1)
        self.assertIn(sources[0]['source'], result.markdown)
        linked = convert(html, {sources[0]['key']: 'assets/exact.svg'})
        self.assertTrue(linked.audit['complete'], linked.audit)
        self.assertIn('assets/exact.svg', linked.markdown)
        self.assertNotIn('<path', linked.markdown)
        damaged = linked.markdown.replace('assets/exact.svg', 'assets/missing.svg')
        self.assertFalse(paper_html.verify(damaged, linked.audit, html)['complete'])

    def test_listing_without_download_keeps_emphasis(self):
        html = '<article><div class="ltx_listing"><div class="ltx_listingline"><span class="ltx_font_bold">for</span> each sample</div></div></article>'
        result = convert(html)
        self.assertTrue(result.audit['complete'], result.audit)
        self.assertIn('font-weight:bold', result.markdown)

    def test_svg_external_visual_dependencies_prevent_certification(self):
        html = '<article><svg id="chart"><image href="plot.png"/><use href="#local"/><style>.a{fill:url(gradient.svg#color)}</style><a href="https://example.org"><text>Reference</text></a></svg></article>'
        svg = paper_html.inline_svg_sources(html)[0]
        result = convert(html, {svg['key']: 'assets/exact.svg', 'plot.png': 'assets/hash-plot.png'})
        self.assertFalse(result.audit['complete'])
        issues = result.audit['independent_verification']['issues']
        dependencies = next(i['sources'] for i in issues if i['kind'] == 'external_svg_dependencies')
        self.assertEqual(dependencies, ['gradient.svg#color', 'plot.png'])

    def test_svg_embedded_downloadable_listing_has_exact_text_supplement(self):
        import base64
        source = 'def f():\n    return 1\n'
        encoded = base64.b64encode(source.encode()).decode()
        html = f'<article><svg id="algorithm"><foreignObject><div class="ltx_listing"><div class="ltx_listing_data"><a href="data:text/plain;base64,{encoded}">⬇</a></div><div class="ltx_listingline">def f():</div><div class="ltx_listingline"> return 1</div></div></foreignObject></svg></article>'
        svg = paper_html.inline_svg_sources(html)[0]
        result = convert(html, {svg['key']: 'assets/algorithm.svg'})
        self.assertTrue(result.audit['complete'], result.audit)
        self.assertIn('assets/algorithm.svg', result.markdown)
        self.assertIn(source, result.markdown)
        self.assertEqual(result.audit['assets'][0]['source_sha256'], svg['sha256'])
        missing = result.markdown.replace(source, '')
        self.assertFalse(paper_html.verify(missing, result.audit, html)['complete'])

    def test_cached_real_latexml_regressions(self):
        cached = Path(__file__).parents[1] / 'markdown'
        patterns = ['2022-smets*', '2022-niu*', '2024-dao*', '2024-setlur*', '2025-bagatella*']
        sources = [p for pattern in patterns for p in cached.glob(pattern + '/source/article.html')]
        if not sources:
            self.skipTest('No cached corpus available')
        from bs4 import BeautifulSoup
        for source in sources:
            with self.subTest(paper=source.parent.parent.name):
                html = source.read_text()
                article = BeautifulSoup(html, 'lxml').find('article')
                mapping = {}
                for node in article.select('img, object, image, embed'):
                    uri = node.get('src') or node.get('data') or node.get('href') or node.get('xlink:href')
                    if uri:
                        mapping[uri] = 'assets/test.png'
                for svg in paper_html.inline_svg_sources(html):
                    mapping[svg['key']] = 'assets/' + svg['sha256'] + '.svg'
                result = convert(html, mapping)
                dependencies = [svg for svg in paper_html.inline_svg_sources(html) if paper_html.svg_dependencies(svg['source'])]
                if dependencies:
                    self.assertFalse(result.audit['complete'])
                    self.assertTrue(all(i['kind'] == 'external_svg_dependencies' for i in result.audit['independent_verification']['issues']))
                else:
                    self.assertTrue(result.audit['complete'], result.audit['independent_verification']['issues'][:3])


if __name__ == "__main__":
    unittest.main()
