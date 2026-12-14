#!/usr/bin/env python3
"""Exact candidate freeze and public IRI disclosure boundaries for 6.43.48."""
from pathlib import Path
import subprocess
import runpy
import re
import xml.etree.ElementTree as ET
from urllib.parse import urljoin,urlsplit,unquote
from html.parser import HTMLParser

ROOT=Path("candidate/v628")
BASE="baad6f0ad5e573cc4dbaaa0a8de38c355a8f8078"
APPROVED="b22f2000cf16455d2de87fa370277a5f287a0ae6"
EDITED={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.html")}|{"sitemap.xml","VERSION","CHANGELOG.md","_headers","assets/app.v64348.contact.js","assets/contact-fallback.v64348.css"}
def git(*args):
    return subprocess.check_output(["git",*args],text=True)
class Page(HTMLParser):
    def __init__(self, data):
        super().__init__(); self.images=0; self.h1=0; self.ids=[]; self.links=[]
        self.feed(data)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="img":
            self.images+=1
            assert "alt" in a, "image missing alt"
        if tag=="h1": self.h1+=1
        if a.get("id"): self.ids.append(a["id"])
        if tag=="a" and a.get("href"): self.links.append(a["href"])
def main():
    assert (ROOT/"VERSION").read_text().strip()=="6.43.48"
    assert set(git("diff","--name-only",BASE,"HEAD","--",str(ROOT)).splitlines())=={str(ROOT/p) for p in EDITED}
    subprocess.run(["git","diff","--exit-code",APPROVED,"HEAD","--",str(ROOT)],check=True)
    runpy.run_path(".github/scripts/qa_identity_signature_2027.py")["verify_assets"]()
    subprocess.run(["node",".github/scripts/test_acquisition_360.cjs"],check=True)
    urls=[x.text for x in ET.parse(ROOT/"sitemap.xml").findall("{*}url/{*}loc")]
    assert len(set(urls))==len(urls)==34
    pages={}
    for path in ROOT.rglob("*.html"):
        s=path.read_text(encoding="utf-8"); page=Page(s)
        assert page.h1==1,path
        assert re.search(r"<title>[^<]+</title>",s),path
        assert 'name="description"' in s,path
        en=path.relative_to(ROOT).as_posix().startswith("en/")
        assert ("/en/terms/" if en else "/terminos-y-condiciones/") in page.links,path
        if path.name=="404.html": assert "/en/terms/" in page.links,path
        pages[path]=page
    assert len(pages)==35
    # Fail closed: the public site has no form ingestion endpoint.
    assert "form-action 'none'" in (ROOT/"_headers").read_text()
    form_pages={p.relative_to(ROOT).as_posix() for p in pages if re.search(r"<form\b",p.read_text())}
    assert form_pages=={"contacto/index.html","en/contact/index.html"},form_pages
    for name in form_pages:
        s=(ROOT/name).read_text()
        assert re.search(r"<form\b[^>]*\bhidden=",s),name
        assert "data-orientador-fallback" in s and "/assets/app.v64348.contact.js" in s,name
    assert "[data-orientador-form][hidden], [data-orientador-fallback][hidden] { display: none !important; }" in (ROOT/"assets/contact-fallback.v64348.css").read_text()
    subprocess.run(["node","--check",str(ROOT/"assets/app.v64348.contact.js")],check=True)
    # Public asset budgets reflect the reviewed image variants, not arbitrary quality loss.
    for asset in (ROOT/"assets").glob("*.webp"):
        match=re.search(r"-(640|960|1448)\.webp$",asset.name)
        if match:
            assert asset.stat().st_size <= {"640":65536,"960":131072,"1448":430080}[match.group(1)],asset.name
    # Scan only public text files; do not print credential values.
    patterns=[r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",r"\b(?:ghp_|gho_|ghs_|github_pat_)[A-Za-z0-9_]{20,}",r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",r"\b(?:sk_live_|rk_live_)[A-Za-z0-9]{16,}"]
    for path in ROOT.rglob("*"):
        if path.is_file() and path.suffix in {".html",".js",".json",".txt",".css",".md",".svg"}:
            assert not any(re.search(pattern,path.read_text(encoding="utf-8",errors="replace")) for pattern in patterns),("potential secret",path.relative_to(ROOT))

    for path,page in pages.items():
        base_url="https://iberfit.cl/"+path.relative_to(ROOT).as_posix().removesuffix("index.html")
        for href in page.links:
            resolved=urlsplit(urljoin(base_url,href))
            if resolved.netloc!="iberfit.cl": continue
            target=ROOT/unquote(resolved.path).lstrip("/")
            if target.is_dir(): target=target/"index.html"
            if resolved.fragment and target in pages:
                assert unquote(resolved.fragment) in pages[target].ids,(path,href)
    for name in ("index.html","en/index.html","diagnostico-iri/index.html","en/iri-assessment/index.html"):
        s=(ROOT/name).read_text()
        assert "report-disclaimer" in s,name
        assert not any(x in s for x in ("dossier-stage","report-bio-grid","atlas-foot")),name
    for name in ("privacidad/index.html","en/privacy/index.html","terminos-y-condiciones/index.html","en/terms/index.html"):
        assert "https://iberfit.cl/" in (ROOT/name).read_text(),name
    print("WEB_EXCELLENCE_360_SCOPE_OK: exact candidate bytes; 34 URLs; 35 legal footer links; internal fragments; no detailed IRI extracts; original brand and acquisition tests")
if __name__=="__main__":
    main()
