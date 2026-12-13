#!/usr/bin/env python3
"""Regression tests for non-bootstrap IndexNow canonical discovery. No network."""
import os
from pathlib import Path
import runpy
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET

MODULE = runpy.run_path(str(Path(__file__).with_name("indexnow_submit.py")))
canonical = MODULE["canonical"]
urls_for_source = MODULE["urls_for_source"]
ROOT = Path("candidate/v628")
HOST = "https://iberfit.cl"
KEY_REL = MODULE["KEY_REL"]
KEY = MODULE["KEY"]


class CanonicalTests(unittest.TestCase):
    def test_attribute_order_and_serialization(self):
        for html in (
            '<link href="https://iberfit.cl/" rel="canonical"/>',
            '<link rel="canonical" href="https://iberfit.cl/">',
            "<LINK HREF='https://iberfit.cl/'\n REL='CANONICAL'>",
            '<!-- <link rel="canonical" href="https://wrong.example/"> --><link href="https://iberfit.cl/" rel="canonical">',
        ):
            with self.subTest(html=html):
                self.assertEqual(canonical(html), HOST + "/")

    def test_reject_missing_ambiguous_or_noncanonical(self):
        for html in (
            '<p>no canonical</p>',
            '<link rel="canonical" href="https://wrong.example/">',
            '<link rel="canonical" href="http://iberfit.cl/">',
            '<link rel="canonical" href="https://iberfit.cl/?utm_source=test">',
            '<link rel="canonical" href="https://iberfit.cl/#section">',
            '<link rel="canonical" href="https://iberfit.cl/" href="https://iberfit.cl/online/">',
            '<link rel="canonical" href="https://iberfit.cl/"><link rel="canonical" href="https://iberfit.cl/online/">',
        ):
            with self.subTest(html=html):
                with self.assertRaises(RuntimeError):
                    canonical(html)

    def test_every_current_sitemap_page(self):
        urls = [n.text for n in ET.parse(ROOT / "sitemap.xml").findall("{*}url/{*}loc")]
        self.assertTrue(urls)
        for url in urls:
            with self.subTest(url=url):
                relative = url.removeprefix(HOST).lstrip("/")
                self.assertEqual(canonical((ROOT / relative / "index.html").read_text(encoding="utf-8")), url)

    def test_actual_git_delta_after_bootstrap(self):
        original = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            try:
                os.chdir(tmp)
                def git(*args):
                    return subprocess.check_output(["git", *args], text=True, stderr=subprocess.DEVNULL).strip()
                git("init", "-q")
                git("config", "user.email", "test@example.invalid")
                git("config", "user.name", "IndexNow regression")
                ROOT.mkdir(parents=True)
                Path(KEY_REL).write_text(KEY + "\n")
                (ROOT / "sitemap.xml").write_text('<urlset><url><loc>https://iberfit.cl/</loc></url></urlset>')
                page = ROOT / "index.html"
                page.write_text('<link href="https://iberfit.cl/" rel="canonical"/><p>before</p>')
                git("add", ".")
                git("commit", "-qm", "initial published source")
                previous = git("rev-parse", "HEAD")
                page.write_text('<link href="https://iberfit.cl/" rel="canonical"/><p>after</p>')
                git("add", ".")
                git("commit", "-qm", "updated public page")
                source = git("rev-parse", "HEAD")
                self.assertEqual(urls_for_source(source, previous), ([HOST + "/"], False, previous))
                self.assertEqual(urls_for_source(source, source), ([], False, source))
            finally:
                os.chdir(original)


if __name__ == "__main__":
    unittest.main()
