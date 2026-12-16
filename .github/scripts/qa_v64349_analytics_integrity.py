import subprocess
import runpy
from pathlib import Path
ROOT = Path("candidate/v628")
BASE = "baad6f0ad5e573cc4dbaaa0a8de38c355a8f8078"
def prior(p):
    return subprocess.check_output(["git", "show", BASE + ":" + p.as_posix()])
def main():
    assert (ROOT / "VERSION").read_text().strip() == "6.43.49"
    pages = sorted(ROOT.rglob("*.html"))
    assert len(pages) == 33
    old = b"/assets/analytics.v64342.js"
    new = b"/assets/analytics.v64349.js"
    for p in pages:
        before = prior(p)
        assert before.count(old) == 1, p
        assert p.read_bytes() == before.replace(old, new), p
    historical = ROOT / "assets/analytics.v64342.js"
    assert historical.read_bytes() == prior(historical)
    headers = ROOT / "_headers"
    block = b"\n/assets/analytics.v64349.js\n  ! Cache-Control\n  Cache-Control: public, max-age=31536000, immutable\n  Content-Type: text/javascript; charset=utf-8\n"
    assert headers.read_bytes() == prior(headers) + block
    added = ROOT / "assets/analytics.v64349.js"
    expected = {p.as_posix() for p in pages} | {str(ROOT / p) for p in ("VERSION", "CHANGELOG.md", "_headers", "assets/analytics-config.js", "assets/analytics.v64349.js")}
    changed = set(subprocess.check_output(["git", "diff", "--name-only", BASE, "HEAD", "--", str(ROOT)], text=True).splitlines())
    assert changed == expected, (changed - expected, expected - changed)
    inventory = set(subprocess.check_output(["git", "ls-tree", "-r", "--name-only", BASE, "--", str(ROOT)], text=True).splitlines())
    assert {p.as_posix() for p in ROOT.rglob("*") if p.is_file()} == inventory | {added.as_posix()}
    runpy.run_path(".github/scripts/qa_identity_signature_2027.py")["verify_assets"]()
    subprocess.run(["node", ".github/scripts/test_acquisition_360.cjs"], check=True)
    subprocess.run(["node", "--test", "qa/analytics-integrity-360.test.mjs"], check=True)
    print("ANALYTICS_INTEGRITY_360_SCOPE_OK")
if __name__ == "__main__":
    main()
