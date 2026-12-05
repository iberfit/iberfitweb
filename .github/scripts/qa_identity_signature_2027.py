#!/usr/bin/env python3
"""Exact Signature assets and web-only identity migration. No deployment."""
import argparse, hashlib, io, json, re, struct, subprocess
from functools import lru_cache
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path("candidate/v628")
BASE="0c2c75e9b7d162110a15caa1e1c66f7a13c74448"
VERSION="6.43.44"
MANIFEST=Path("brand/2027/web-signature-migration.json")
MASTERS=Path("brand/2027/signature-icons")
A=ROOT/"assets"
CHANGELOG=b"## 6.43.44 \xe2\x80\x94 Identidad oficial 2027 (candidata)\n\n- Sustituci\xc3\xb3n exclusiva de firmas, isotipos y accesos directos Signature; URLs versionadas y preservaci\xc3\xb3n de los activos hist\xc3\xb3ricos.\n- Contenido, estructura, SEO, accesibilidad, enlaces y funcionalidad preservados. Certificaci\xc3\xb3n y publicaci\xc3\xb3n protegidas pendientes.\n\n"

def git(*args):
    return subprocess.check_output(["git",*args])

def prior(path):
    return git("show",BASE+":"+Path(path).as_posix())

@lru_cache(maxsize=1)
def specs():
    m=json.loads(MANIFEST.read_text())
    assert m["prior_source"]==BASE
    assert len(m["assets"])==14
    return m["assets"]

def digest(b): return hashlib.sha256(b).hexdigest()

def brand_urls(b):
    for a in specs():
        b=b.replace(("/assets/"+a["old"]).encode(),("/assets/"+a["destination"]).encode())
    return b

@lru_cache(maxsize=1)
def css_migrations():
    # Discover the complete set from the independently pinned baseline, never
    # from mutable candidate content. No style rules may change beyond URLs.
    baseline=git("ls-tree","-r","--name-only",BASE,"--",str(ROOT)).decode().splitlines()
    pages=[p for p in baseline if p.endswith(".html")]
    assert len(pages)==33
    active=set()
    for p in pages:
        active.update(re.findall(rb'/assets/[^"\'\s<>),]+\.css',prior(p)))
    result={}
    for url in sorted(active):
        old=ROOT/url.decode().lstrip("/")
        assert old.parent==A and old.as_posix() in baseline,old
        b=prior(old)
        if brand_urls(b)!=b:
            new=old.with_name(old.stem+".signature-2027.css")
            assert new.as_posix() not in baseline,new
            result[old]=new
    assert {p.name for p in result}>={"ux.v64322.norte.css","norte-institutional-finish.v2.css"},result
    return result

def transform(b):
    b=brand_urls(b)
    for old,new in css_migrations().items():
        b=b.replace(("/assets/"+old.name).encode(),("/assets/"+new.name).encode())
    return b

def verify_assets():
    for a in specs():
        p=A/a["destination"]
        assert p.is_file(),("Missing asset",str(p))
        assert digest(p.read_bytes())==a["sha256"],("Asset hash mismatch",str(p))
        assert (A/a["old"]).read_bytes()==prior(A/a["old"]),("Historical asset drift",a["old"])
    ns="{http://www.w3.org/2000/svg}"
    def paths(p):return [x.attrib["d"] for x in ET.parse(p).getroot().iter(ns+"path")]
    g=paths(A/"iberfit-isotipo-oficial-2027-dorado.svg")
    assert len(g)==9
    assert g==paths(A/"iberfit-isotipo-oficial-2027-verde.svg")
    for tone in ("claro","oscuro"):
        new=paths(A/f"iberfit-firma-oficial-2027-{tone}.svg")
        old=paths(A/f"iberfit-firma-norte-{tone}.svg")
        assert new[:9]==g and new[9:]==old[8:] and len(new)==16
    for n in ("icon-signature-2027.svg","icon-signature-2027-maskable.svg"):
        assert paths(A/n)==g
    for old,new in css_migrations().items():
        assert new.read_bytes()==transform(prior(old)),new
        assert old.read_bytes()==prior(old),old
    m=json.loads(transform(prior(ROOT/"manifest.webmanifest")))
    assert len(m["icons"])==4
    for i in m["icons"]:
        data=(ROOT/i["src"].lstrip("/")).read_bytes()
        assert data[:8]==b"\x89PNG\r\n\x1a\n"
        assert tuple(map(int,i["sizes"].split("x")))==struct.unpack(">II",data[16:24])

def render(out):
    import cairosvg
    from PIL import Image
    assert cairosvg.__version__=="2.8.2"
    import PIL
    assert PIL.__version__=="12.3.0"
    out.mkdir(parents=True,exist_ok=True)
    def image(n,size):
        return Image.open(io.BytesIO(cairosvg.svg2png(url=str(MASTERS/(n+".svg")),output_width=size*3,output_height=size*3))).resize((size,size),Image.Resampling.LANCZOS).convert("RGB")
    def png(n,size,opt=True):
        b=io.BytesIO();image(n,size).save(b,format="PNG",optimize=opt);return b.getvalue()
    sizes=[16,32,48,64,96];offset=6+16*len(sizes)
    ico=struct.pack("<HHH",0,1,len(sizes));parts=[]
    for size in sizes:
        b=png("favicon",size,False)
        ico+=struct.pack("<BBBBHHII",size,size,0,0,0,32,len(b),offset)
        parts.append(b);offset+=len(b)
    ico+=b"".join(parts)
    for a in specs():
        name=a["destination"]
        if name.endswith(".svg"):continue
        if name.endswith(".ico"):b=ico
        else:
            match=re.fullmatch(r"([a-z]+)-(\d+)\.png",Path(a["source"]).name)
            assert match,a
            b=png(match[1],int(match[2]))
        assert digest(b)==a["sha256"],("Render differs from approved bytes",name,digest(b))
        (out/name).write_bytes(b)
    print("SIGNATURE_BINARY_HASHES_OK",8)

def expected_pages():
    pages=sorted(ROOT.rglob("*.html"));assert len(pages)==33
    result={}
    for p in pages:
        original=prior(p);target=transform(original)
        assert original!=target,("No identity references",p)
        assert target.count(b'class="brand-mark"')==2
        assert target.count(b"/assets/iberfit-firma-oficial-2027-claro.svg")==1
        assert target.count(b"/assets/iberfit-firma-oficial-2027-oscuro.svg")==1
        result[p]=target
    return result

def active_reference_check(pages):
    names=set()
    for data in pages.values():
        names.update(re.findall(rb'/assets/[^"\'\s<>),]+\.(?:css|js)',data))
    reverse={new:old for old,new in css_migrations().items()}
    for name in sorted(names):
        p=ROOT/name.decode().lstrip("/")
        if p in reverse and not p.exists():
            b=transform(prior(reverse[p]))
        else:
            assert p.is_file(),("Missing active asset",str(p))
            b=p.read_bytes()
        assert transform(b)==b,("Identity reference in active immutable CSS/JS; review separately",str(p))
    print("SIGNATURE_ACTIVE_CSS_JS_OK",len(names))

def apply(binary_dir):
    pages=expected_pages()
    active_reference_check(pages)
    assert (ROOT/"VERSION").read_bytes()==prior(ROOT/"VERSION")
    assert (ROOT/"CHANGELOG.md").read_bytes()==prior(ROOT/"CHANGELOG.md")
    assert (ROOT/"manifest.webmanifest").read_bytes()==prior(ROOT/"manifest.webmanifest")
    for p in pages:assert p.read_bytes()==prior(p),("Unexpected page edit",p)
    for a in specs():
        target=A/a["destination"]
        if target.suffix==".svg":
            assert digest(target.read_bytes())==a["sha256"],target
        else:
            b=(binary_dir/target.name).read_bytes()
            assert digest(b)==a["sha256"],target
    for a in specs():
        target=A/a["destination"]
        if target.suffix!=".svg":target.write_bytes((binary_dir/target.name).read_bytes())
    for old,new in css_migrations().items():
        new.write_bytes(transform(prior(old)))
        print("SIGNATURE_CSS_URLS_ONLY",old.name,new.name)
    for p,b in pages.items():p.write_bytes(b)
    (ROOT/"manifest.webmanifest").write_bytes(transform(prior(ROOT/"manifest.webmanifest")))
    (ROOT/"VERSION").write_text(VERSION+"\n")
    (ROOT/"CHANGELOG.md").write_bytes(CHANGELOG+prior(ROOT/"CHANGELOG.md"))
    verify_assets()
    print("SIGNATURE_STAGED",len(pages),"pages")

def check():
    assert (ROOT/"VERSION").read_text().strip()==VERSION
    pages=expected_pages()
    for p,b in pages.items():assert p.read_bytes()==b,("Non-identity page change",p)
    active_reference_check(pages)
    assert (ROOT/"manifest.webmanifest").read_bytes()==transform(prior(ROOT/"manifest.webmanifest"))
    assert (ROOT/"CHANGELOG.md").read_bytes()==CHANGELOG+prior(ROOT/"CHANGELOG.md")
    verify_assets()
    expected={p.as_posix() for p in pages}|{(ROOT/n).as_posix() for n in ("VERSION","CHANGELOG.md","manifest.webmanifest")}|{(A/a["destination"]).as_posix() for a in specs()}
    expected.update(p.as_posix() for p in css_migrations().values())
    actual=set(git("diff","--name-only",BASE,"--",str(ROOT)).decode().splitlines())
    assert actual==expected,("Unexpected public changes",actual-expected,expected-actual)
    original=set(git("ls-tree","-r","--name-only",BASE,"--",str(ROOT)).decode().splitlines())
    inventory={p.as_posix() for p in ROOT.rglob("*") if p.is_file()}
    assert inventory==original|{(A/a["destination"]).as_posix() for a in specs()}|{p.as_posix() for p in css_migrations().values()}
    assert (ROOT/"sitemap.xml").read_bytes()==prior(ROOT/"sitemap.xml")
    print("SIGNATURE_IDENTITY_OK: 33 exact pages; 14 verified brand assets plus exact versioned CSS; historical assets and sitemap unchanged")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("mode",choices=("render","apply","check"))
    parser.add_argument("--binary-dir",type=Path,default=Path("/tmp/iberfit-signature-binaries"))
    args=parser.parse_args()
    if args.mode=="render":render(args.binary_dir)
    elif args.mode=="apply":apply(args.binary_dir)
    else:check()
