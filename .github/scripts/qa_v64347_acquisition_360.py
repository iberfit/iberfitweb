import subprocess
import runpy
from pathlib import Path
ROOT = Path("candidate/v628")
BASE = "54e4bca93e54c77579707dc88bc1ee7ff711207e"

def main():
    assert (ROOT / "VERSION").read_text().strip() == "6.43.47"
    changed = set(subprocess.check_output(["git", "diff", "--name-only", BASE, "HEAD", "--", str(ROOT)], text=True).splitlines())
    expected = {str(ROOT / p) for p in ("VERSION", "CHANGELOG.md", "assets/analytics-config.js")}
    assert changed == expected, (changed - expected, expected - changed)
    original = set(subprocess.check_output(["git", "ls-tree", "-r", "--name-only", BASE, "--", str(ROOT)], text=True).splitlines())
    assert original == {p.as_posix() for p in ROOT.rglob("*") if p.is_file()}
    runpy.run_path(".github/scripts/qa_identity_signature_2027.py")["verify_assets"]()
    subprocess.run(["node", ".github/scripts/test_acquisition_360.cjs"], check=True)
    print("ACQUISITION_360_SCOPE_OK")

if __name__ == "__main__":
    main()
