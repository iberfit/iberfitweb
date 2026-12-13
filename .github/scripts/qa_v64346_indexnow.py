#!/usr/bin/env python3
"""V6.43.46: exact-scope contract for IndexNow Authority & Distribution 360."""
from __future__ import annotations

import json
import runpy
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path("candidate/v628")
BASELINE = "3110eb366da336f37c57f66e0421d4333b041707"
KEY = "b7a4d91f3e6c4820a5d8f1c73e9b264d"
KEY_PATH = ROOT / f"{KEY}.txt"


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True)


def main() -> None:
    assert (ROOT / "VERSION").read_text().strip() == "6.43.46"
    assert KEY_PATH.read_text(encoding="utf-8") == KEY + "\n"

    baseline_files = set(git("ls-tree", "-r", "--name-only", BASELINE, "--", str(ROOT)).splitlines())
    baseline_pages = sorted(p for p in baseline_files if p.endswith(".html"))
    assert len(baseline_pages) == 33

    for path in baseline_pages:
        expected = subprocess.check_output(["git", "show", f"{BASELINE}:{path}"])
        assert Path(path).read_bytes() == expected, ("HTML drift", path)

    for rel in ("sitemap.xml", "robots.txt", "llms.txt", "_headers", "manifest.webmanifest"):
        path = ROOT / rel
        expected = subprocess.check_output(["git", "show", f"{BASELINE}:{path.as_posix()}"])
        assert path.read_bytes() == expected, ("Discovery baseline drift", rel)

    changed = set(git("diff", "--name-only", BASELINE, "HEAD", "--", str(ROOT)).splitlines())
    expected_changed = {
        str(ROOT / "VERSION"),
        str(ROOT / "CHANGELOG.md"),
        str(KEY_PATH),
    }
    assert changed == expected_changed, ("Public scope drift", changed - expected_changed, expected_changed - changed)

    module = runpy.run_path(".github/scripts/indexnow_submit.py")
    payload, meta = module["payload_for"]("HEAD", BASELINE)
    sitemap = [
        n.text
        for n in ET.parse(ROOT / "sitemap.xml").findall("{*}url/{*}loc")
        if n.text
    ]
    assert meta["bootstrap"] is True
    assert meta["previous_source"] == BASELINE
    assert meta["url_count"] == 32
    assert payload["host"] == "iberfit.cl"
    assert payload["key"] == KEY
    assert payload["keyLocation"] == f"https://iberfit.cl/{KEY}.txt"
    assert payload["urlList"] == sitemap

    workflow = Path(".github/workflows/pages-release-360.yml").read_text()
    assert "Notify IndexNow after verified production publication" in workflow
    assert "--previous-source" in workflow
    assert "preview_not_indexed" in workflow
    assert "indexnow-evidence" in workflow

    # Signature 2027 binary assets must remain exactly valid.
    signature = runpy.run_path(".github/scripts/qa_identity_signature_2027.py")
    signature["verify_assets"]()

    print("INDEXNOW_360_OK: exact 6.43.45 HTML/discovery surface preserved; 32 canonical URLs bootstrap safely after verified production")


if __name__ == "__main__":
    main()
