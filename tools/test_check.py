import json
from pathlib import Path
import shutil
import subprocess
import unittest

from check import Page, inspect


DEMO = Path(__file__).resolve().parents[1] / "examples" / "window"
SAMPLE = (DEMO / "page.html").read_bytes()
URL = "https://example.org/okna/120-140"


class TestSnapshot(unittest.TestCase):
    def test_example(self):
        data = inspect(SAMPLE, URL)
        self.assertTrue(all(data['checks'].values()))
        self.assertEqual(data['types'], ['WebPage', 'BreadcrumbList', 'Product'])
        self.assertFalse(data['og_image_declared'])

    def test_other_url(self):
        self.assertFalse(inspect(SAMPLE, URL + "/")['checks']['canonical'])

    def test_duplicate(self):
        raw = SAMPLE.replace(b'</head>', b'<link rel="canonical" href="' + URL.encode() + b'"></head>')
        self.assertFalse(inspect(raw, URL)['checks']['canonical'])

    def test_missing_heading(self):
        self.assertFalse(inspect(SAMPLE.replace(b'h1>', b'h3>'), URL)['checks']['h1'])

    def test_two_headings(self):
        self.assertFalse(inspect(SAMPLE + b'<h1>Another</h1>', URL)['checks']['h1'])

    def test_blank_description(self):
        self.assertFalse(inspect(b'<head><meta name="description" content=" "></head>', URL)
                         ['checks']['description'])

    def test_robots(self):
        for name, value in [('ROBOTS', 'noindex,follow'), ('googlebot', ' NONE '), ('yandex', 'NoIndex')]:
            meta = f'<meta name="{name}" content="{value}">'.encode()
            self.assertFalse(inspect(SAMPLE.replace(b'</head>', meta + b'</head>'), URL)
                             ['checks']['no_meta_block'])

    def test_extras(self):
        raw = SAMPLE.replace(b'</head>', b'<meta property="og:image" content="cover.png"></head>')
        raw += b'<template><h1>Not a heading</h1></template>'
        data = inspect(raw, URL)
        self.assertTrue(data['og_image_declared'])
        self.assertTrue(data['checks']['h1'])

    def test_additional_bad_block(self):
        for body in [b'{}', b'null', b'{', b'{"@type":"Offer","price":NaN}']:
            block = b'<script type="application/ld+json">' + body + b'</script>'
            data = inspect(SAMPLE + block, URL)
            self.assertFalse(data['checks']['typed_jsonld'])
            self.assertEqual(data['invalid_or_untyped_blocks'], [2])

    def test_jsonld_list(self):
        block = b'<script type="application/ld+json">[{"@type":["Article","NewsArticle"]}]</script>'
        self.assertEqual(inspect(block, URL)['types'], ['Article', 'NewsArticle'])

    def test_bad_encoding(self):
        with self.assertRaises(UnicodeDecodeError):
            inspect(b'\xff', URL)


@unittest.skipUnless(shutil.which("php"), "PHP CLI is needed to regenerate the example")
class TestRendering(unittest.TestCase):
    def render(self, old, new):
        source = (DEMO / "page.php").read_text(encoding="utf-8")
        self.assertEqual(source.count(old), 1)
        return subprocess.run(['php'], input=source.replace(old, new).encode(),
                              stdout=subprocess.PIPE, check=True).stdout

    def test_snapshot_matches(self):
        self.assertEqual(subprocess.check_output(['php', str(DEMO / 'page.php')]), SAMPLE)

    def test_reprice(self):
        result = self.render("'price' => 18000", "'price' => 19500")
        self.assertIn("19 500 ₽", result.decode())
        self.assertIn("23 500 ₽", result.decode())
        p = Page()
        p.feed(result.decode())
        product = json.loads(p.fields['ld'][0])['@graph'][2]
        self.assertEqual(product['offers']['price'], 19500)

    def test_unconfirmed(self):
        result = self.render("'approved' => true", "'approved' => false")
        self.assertNotIn("₽", result.decode())
        self.assertNotIn(b'18000', result)
        self.assertNotIn(b'"Offer"', result)
        self.assertIn('Стоимость уточняется', result.decode())


if __name__ == "__main__":
    unittest.main()
