#!/usr/bin/env python3
"""Fail closed when current web identity diverges from the approved geometry."""
from pathlib import Path
import hashlib, json, re, struct, subprocess, xml.etree.ElementTree as ET
ROOT = Path("candidate/v628")
ASSETS = ROOT / "assets"
NS = "{http://www.w3.org/2000/svg}"
ROT = "rotate(4.51398846 347 312)"
def blob(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def paths(x): return [p.attrib["d"] for p in x.iter(NS+"path")]

def transform(html):
    """Exact, narrow migration from 6.43.36; preserve all other page bytes."""
    def signature(m):
        a, tagline, end = m.groups()
        foot = "footer-brand" in a
        variant = "oscuro" if foot else "claro"
        alt = "IBERFIT" if foot else ""
        loading = ' loading="lazy"' if foot else ""
        return a + f'<img class="brand-mark" src="/assets/iberfit-firma-norte-{variant}.svg" alt="{alt}" decoding="async"{loading} width="660" height="140"/><small class="brand-caption">{tagline}</small>' + end
    html, count = re.subn(r'(<a\b[^>]*class="brand(?: footer-brand)?"[^>]*>)<img\b[^>]*class="brand-mark"[^>]*\/?><span class="brand-text"><span>IBERFIT</span><small>([\s\S]*?)</small></span>(</a>)', signature, html)
    assert count == 2, ("expected two legacy signatures", count)
    def mark(m):
        return re.sub(r'width="\d+"', 'width="46"', m.group().replace("/assets/iberfit-isotipo-2027.svg","/assets/iberfit-isotipo-norte-verde.svg"))
    html = re.sub(r'<img\b[^>]*src="/assets/iberfit-isotipo-2027\.svg"[^>]*>', mark, html)
    for name in ("styles.v628","hardening.v630","polish.v631","quality.v632","ux.v64322"):
        html = html.replace("/assets/"+name+".css","/assets/"+name+".norte.css")
    for old,new in (("favicon-2027.ico","favicon-norte.ico"),("favicon-2027-48x48.png","favicon-norte-48x48.png"),("favicon-2027-96x96.png","favicon-norte-96x96.png"),("favicon-2027-192x192.png","favicon-norte-192x192.png"),("favicon-2027-512x512.png","favicon-norte-512x512.png"),("apple-touch-icon-2027.png","apple-touch-icon-norte.png")):
        html = html.replace(old,new)
    # The editorial cover now spans the content width; choose an appropriately sized photograph.
    html = html.replace('sizes="(max-width: 1100px) calc(100vw - 48px), 46vw"', 'sizes="(max-width: 1100px) calc(100vw - 40px), min(1280px, calc(100vw - 48px))"')
    return html

def institutional_footer(html):
    """Only replace the approved footer SVG's lazy loading; preserve every other byte."""
    count = 0
    def eager(match):
        nonlocal count
        tag = match.group()
        if 'src="/assets/iberfit-firma-norte-oscuro.svg"' not in tag:
            return tag
        assert tag.count(' loading="lazy"') == 1, "Expected legacy lazy footer"
        count += 1
        return tag.replace(' loading="lazy"', ' loading="eager"')
    result = re.sub(r'<img\b[^>]*>', eager, html)
    assert count == 1, ("Expected one footer signature", count)
    return result

def growth_home_metadata(html, name):
    """Only the approved search description; preserve all other bytes."""
    descriptions = {
        "index.html": ("Diagnóstico, planificación, control y seguimiento. Entrenamiento presencial en comunas seleccionadas de Santiago y entrenamiento personal online desde cualquier lugar.", "Entrenamiento personal a domicilio en Santiago, híbrido y online. Diagnóstico, planificación, control y seguimiento profesional, adaptados a ti."),
        "en/index.html": ("Assessment, individual planning and ongoing review. In-person training in selected areas of Santiago and online personal training worldwide.", "Personal training at home in selected areas of Santiago, hybrid and online. Professional assessment, individual planning and ongoing review."),
    }
    if name not in descriptions:
        return html
    before, after = descriptions[name]
    old = ('<meta content="' + before + '" name="description"/>').encode("utf-8")
    new = ('<meta content="' + after + '" name="description"/>').encode("utf-8")
    assert html.count(old) == 1, ("Unexpected description", name)
    return html.replace(old, new)

def check():
    version = (ROOT/"VERSION").read_text().strip()
    if version=="6.43.44":
        import runpy
        runpy.run_path(".github/scripts/qa_identity_signature_2027.py")["check"]()
        return
    if version=="6.43.45":
        import runpy
        runpy.run_path(".github/scripts/qa_v64345_ai_discoverability_360.py")["main"]()
        return
    if version=="6.43.46":
        import runpy
        runpy.run_path(".github/scripts/qa_v64346_indexnow.py")["main"]()
        return
    if version=="6.43.49":
        import runpy
        runpy.run_path(".github/scripts/qa_v64349_analytics_integrity.py")["main"]()
        return
    if version=="6.43.47":
        import runpy
        runpy.run_path(".github/scripts/qa_v64347_acquisition_360.py")["main"]()
        return
    if tuple(map(int,(ROOT/"VERSION").read_text().strip().split("."))) < (6,43,37): return
    original = Path("brand/2027/Principal_Dorado.svg").read_bytes()
    assert blob(original) == "513e821acd346cb55d1939b483507b477ea3afc7"
    geom = paths(ET.fromstring(original))
    for name, sha in {"iberfit-firma-norte-claro.svg":"3fd64a8b031c49aef570712af8019c2f2586505f","iberfit-firma-norte-oscuro.svg":"7a4177bd1f4ce856be5c0dbcaaf39892c8ff9afa","iberfit-isotipo-norte-dorado.svg":"a97753e12ff059a54f971310acde03d6b9500d9a","iberfit-isotipo-norte-verde.svg":"fd0905482979eea88b41da130b1324a1081d46be"}.items():
        b=(ASSETS/name).read_bytes()
        assert blob(b)==sha, name
        root=ET.fromstring(b)
        assert paths(root)[:8]==geom and any(g.get("transform")==ROT for g in root.iter(NS+"g")),name
    pages=list(ROOT.rglob("*.html"))
    assert len(pages)==33
    for p in pages:
        c=p.read_text(encoding="utf-8")
        if (ROOT/"VERSION").read_text().strip()=="6.43.37":
            prior=subprocess.check_output(["git","show","8c80d4b9178a99f837c7df14ee82eccec660f461:"+p.as_posix()]).decode("utf-8")
            assert p.read_bytes()==transform(prior).encode("utf-8"), ("Non-identity page change",p)
        assert c.count('class="brand-mark"')==2 and c.count("/assets/iberfit-firma-norte-claro.svg")==1 and c.count("/assets/iberfit-firma-norte-oscuro.svg")==1,p
        assert not re.search(r'brand-text|iberfit-isotipo-2027|favicon-2027|apple-touch-icon-2027',c),p
        for src in re.findall(r'href="(/assets/[^"]+\.css)"',c):
            assert (ROOT/src.lstrip("/")).is_file(),(p,src)
    if (ROOT/"VERSION").read_text().strip()=="6.43.38":
        approved = "0295f39e4d0c1f77ef9da893c576d281454204ec"
        expected = {str(ROOT / "VERSION"), str(ROOT / "CHANGELOG.md"), str(ASSETS / "norte-institutional-finish.v1.css")} | {p.as_posix() for p in pages}
        for p in pages:
            prior = subprocess.check_output(["git","show",approved+":"+p.as_posix()]).decode("utf-8")
            expected_html = institutional_footer(prior)
            if p == ROOT/"en/index.html":
                replacements = [["<b>Ideal if you</b>","<b>Ideal if</b>"],["aria-label=\"Elige tu siguiente paso\"","aria-label=\"Choose your next step\""],["aria-label=\"Comparar las tres modalidades de entrenamiento\"","aria-label=\"Compare the three training formats\""],["aria-label=\"Evaluación, sesión y seguimiento dentro del proceso IBERFIT\"","aria-label=\"Assessment, session and follow-up within the IBERFIT process\""]]
                for index, (before, after) in enumerate(replacements):
                    assert expected_html.count(before) == (3 if index == 0 else 1), before
                    expected_html = expected_html.replace(before, after)
            assert p.read_bytes() == expected_html.encode("utf-8"), ("Unexpected page edit", p)
        assert blob((ASSETS/"norte-institutional-finish.v1.css").read_bytes()) == "bb552a88aaeff15b43dae6140d9658096d722a03", "Unapproved contrast stylesheet change"
        changed = set(subprocess.check_output(["git","diff","--name-only",approved,"--",str(ROOT)],text=True).splitlines())
        assert changed == expected, ("Institutional release scope drift", changed-expected, expected-changed)
        baseline = set(subprocess.check_output(["git","ls-tree","-r","--name-only",approved,"--",str(ROOT)],text=True).splitlines())
        actual = {p.as_posix() for p in ROOT.rglob("*") if p.is_file()}
        assert actual == baseline, ("Institutional asset inventory drift", actual-baseline, baseline-actual)
        print("INSTITUTIONAL_SCOPE_OK: exact approved website with footer load and pinned contrast corrections")
    if (ROOT/"VERSION").read_text().strip()=="6.43.39":
        certified = "fbba5a161bb29d3a4bf7dba38540d04ebe7d7c76"
        expected = {str(ROOT / n) for n in ("VERSION","CHANGELOG.md","_headers","assets/norte-institutional-finish.v2.css")} | {p.as_posix() for p in pages}
        for p in pages:
            prior = subprocess.check_output(["git","show",certified+":"+p.as_posix()])
            assert prior.count(b"/assets/norte-institutional-finish.v1.css")==1,p
            assert p.read_bytes()==prior.replace(b"/assets/norte-institutional-finish.v1.css",b"/assets/norte-institutional-finish.v2.css"),("Unexpected HTML change",p)
        assert blob((ASSETS/"norte-institutional-finish.v2.css").read_bytes())=="a4b2f5d415e0b0ef6939be28949770999593e0c7", "Unreviewed v2 CSS"
        old_headers=subprocess.check_output(["git","show",certified+":"+str(ROOT/"_headers")])
        block=b"/assets/norte-institutional-finish.v1.css\n  ! Cache-Control\n  Cache-Control: public, max-age=31536000, immutable\n  Content-Type: text/css; charset=utf-8\n"
        assert old_headers.count(block)==1
        assert (ROOT/"_headers").read_bytes()==old_headers.replace(block,block+b"\n"+block.replace(b".v1.css",b".v2.css"))
        changed=set(subprocess.check_output(["git","diff","--name-only",certified,"--",str(ROOT)],text=True).splitlines())
        assert changed==expected,("Local scope drift",changed-expected,expected-changed)
        inventory=set(subprocess.check_output(["git","ls-tree","-r","--name-only",certified,"--",str(ROOT)],text=True).splitlines())
        assert {p.as_posix() for p in ROOT.rglob("*") if p.is_file()}==inventory|{str(ASSETS/"norte-institutional-finish.v2.css")}
        print("NORTE_LOCAL_SCOPE_OK: exact certified HTML except versioned stylesheet; no removed assets")
    if (ROOT/"VERSION").read_text().strip()=="6.43.40":
        certified="cd7da679971eae4d0a64ae220a45025eeaf6a6c5"
        approved={"en/personal-trainer-la-reina/index.html":"f9c93f85ff70fdaa124b367cc20eacc6bed444d4","en/personal-trainer-las-condes/index.html":"e0d983eeaa1ef14c20f16118f8642fb9d60f1f01","en/personal-trainer-lo-barnechea/index.html":"dc8a3ac5c07a6b731df3502fd66cc5ad984b042e","en/personal-trainer-nunoa/index.html":"196b41593ec46e3703e8980f9f973bc88eebf1ec","en/personal-trainer-penalolen/index.html":"0f516d3d0d5d5da3b01908738c204ba596d4ad51","en/personal-trainer-vitacura/index.html":"64321eacf6d54ee76f0dd56b5b70162bc9402066","en/personal-training-providencia/index.html":"ebac9d0e4a1128fb802cfae3372bd8f4a56a1144","entrenador-personal-la-reina/index.html":"eb943652fb66c71b56bedfdadae37cbac1f265a2","entrenador-personal-las-condes/index.html":"973d6ebd10554c6e5fc7a01641f6a3e30ff797e5","entrenador-personal-lo-barnechea/index.html":"815d56bd0cea9a397c98e4fb21cf56739203a5c6","entrenador-personal-penalolen/index.html":"180d68cf0b81b4e573ea4357dd3fc41e9b917ea7","entrenador-personal-vitacura/index.html":"c99190be2780c97e54c5e4cf17a8782f6199c616","entrenamiento-personal-providencia/index.html":"5967fd7e345038ac24cdc75bdf3a93d547847a5e","personal-trainer-nunoa/index.html":"88a11c847f1f8f6dfe549c8140bfeddfa7b1347a","assets/norte-atlas-local.v1.css":"76bb4cd6ed9ea97c5356f2023b6a30cd3d4ad581"}
        expected={str(ROOT/p) for p in approved}|{str(ROOT/p) for p in ("VERSION","CHANGELOG.md","_headers")}
        for path, sha in approved.items():
            assert blob((ROOT/path).read_bytes())==sha,("Atlas reviewed bytes drift",path)
        for p in pages:
            name=p.relative_to(ROOT).as_posix()
            prior=subprocess.check_output(["git","show",certified+":"+p.as_posix()])
            if name not in approved:
                assert p.read_bytes()==prior,("Unexpected nonlocal HTML change",p)
                continue
            actual=p.read_bytes()
            # Header, navigation, footer, scripts, metadata and JSON-LD stay byte-identical.
            outside=lambda x:re.sub(rb"<main\b[\s\S]*?</main>",b"<main></main>",x,count=1)
            link=b'<link rel="stylesheet" href="/assets/norte-atlas-local.v1.css">\n'
            assert actual.count(link)==1,p
            assert outside(actual.replace(link,b""))==outside(prior),("Shell or metadata drift",p)
        old_headers=subprocess.check_output(["git","show",certified+":"+str(ROOT/"_headers")])
        assert (ROOT/"_headers").read_bytes()==old_headers+b"\n/assets/norte-atlas-local.v1.css\n  ! Cache-Control\n  Cache-Control: public, max-age=31536000, immutable\n  Content-Type: text/css; charset=utf-8\n"
        changed=set(subprocess.check_output(["git","diff","--name-only",certified,"--",str(ROOT)],text=True).splitlines())
        assert changed==expected,("Atlas scope drift",changed-expected,expected-changed)
        inventory=set(subprocess.check_output(["git","ls-tree","-r","--name-only",certified,"--",str(ROOT)],text=True).splitlines())
        assert {p.as_posix() for p in ROOT.rglob("*") if p.is_file()}==inventory|{str(ASSETS/"norte-atlas-local.v1.css")}
        print("ATLAS_LOCAL_SCOPE_OK: 14 exact bilingual pages, original shell and metadata, scoped CSS, other pages unchanged")
    if (ROOT/"VERSION").read_text().strip()=="6.43.41":
        certified="c58d85dcdc98e4d52b636d247b7daa5f13185112"
        approved={"en/personal-trainer-la-reina/index.html":"360a60cd9ce14d6a6bad0fdc305f515a2363f963","en/personal-trainer-las-condes/index.html":"539a934e3de24c848e5427705b7179258dcc0674","en/personal-trainer-lo-barnechea/index.html":"b5a624cd7dccf350104c6812bb9f3333c0750470","en/personal-trainer-nunoa/index.html":"6986dba1bc5acf5e1f0a8976d26d846dcbc90e52","en/personal-trainer-penalolen/index.html":"d38a979f9e859076fa1fba127a14c3beb26b27b4","en/personal-trainer-vitacura/index.html":"192cf11346f4884b5b79981174afe048d59ac657","en/personal-training-providencia/index.html":"897a0e56881696ae1533f2455289c282f63a712b","entrenador-personal-la-reina/index.html":"a540bb6523f553b32e8d54d22b65a844470238e4","entrenador-personal-las-condes/index.html":"096feeed7c75f25f02241ad777a8fad93fa594a1","entrenador-personal-lo-barnechea/index.html":"6256f4e9a35003c6e13fc185652f4676dc7f38c2","entrenador-personal-penalolen/index.html":"be754e97a7b6ab0635421fbf3040ae82e8fa08cf","entrenador-personal-vitacura/index.html":"1ade9a18e607636d83e62d0add88838f50b094c5","entrenamiento-personal-providencia/index.html":"c80eb842efd325b1a47d0eb2a5a21e4800232c2f","personal-trainer-nunoa/index.html":"72d7a02b66566da035cfa74d052c27634886077a","assets/norte-atlas-local.v2.css":"a548861e16c59a657265e12433ac6656f46a6fc9"}
        expected={str(ROOT/p) for p in approved}|{str(ROOT/p) for p in ("VERSION","CHANGELOG.md","_headers")}
        for path, sha in approved.items():
            assert blob((ROOT/path).read_bytes())==sha,("Atlas Signature reviewed bytes drift",path)
        for p in pages:
            name=p.relative_to(ROOT).as_posix()
            prior=subprocess.check_output(["git","show",certified+":"+p.as_posix()])
            if name not in approved:
                assert p.read_bytes()==prior,("Unexpected nonlocal HTML change",p)
                continue
            actual=p.read_bytes()
            outside=lambda x:re.sub(rb"<main\b[\s\S]*?</main>",b"<main></main>",x,count=1)
            assert actual.count(b"/assets/norte-atlas-local.v2.css")==1,p
            assert outside(actual)==outside(prior).replace(b"/assets/norte-atlas-local.v1.css",b"/assets/norte-atlas-local.v2.css"),("Shell or metadata drift",p)
            main=lambda x:re.search(rb"<main\b[\s\S]*?</main>",x).group()
            hrefs=lambda x:re.findall(rb'<a\b[^>]*\bhref="([^"]+)"',main(x))
            assert hrefs(actual)==hrefs(prior),("Destination drift",p)
            faq=lambda x:re.search(rb'<section class="atlas-chapter answer-section"[\s\S]*?</section>',main(x)).group()
            assert faq(actual)==faq(prior),("FAQ changed",p)
        old_headers=subprocess.check_output(["git","show",certified+":"+str(ROOT/"_headers")])
        assert (ROOT/"_headers").read_bytes()==old_headers+b"\n/assets/norte-atlas-local.v2.css\n  ! Cache-Control\n  Cache-Control: public, max-age=31536000, immutable\n  Content-Type: text/css; charset=utf-8\n"
        changed=set(subprocess.check_output(["git","diff","--name-only",certified,"--",str(ROOT)],text=True).splitlines())
        assert changed==expected,("Atlas Signature scope drift",changed-expected,expected-changed)
        inventory=set(subprocess.check_output(["git","ls-tree","-r","--name-only",certified,"--",str(ROOT)],text=True).splitlines())
        assert {p.as_posix() for p in ROOT.rglob("*") if p.is_file()}==inventory|{str(ASSETS/"norte-atlas-local.v2.css")}
        print("ATLAS_SIGNATURE_SCOPE_OK: 14 exact bilingual pages; identical shell, links and FAQ; nonlocal pages untouched")
    if (ROOT/"VERSION").read_text().strip()=="6.43.42":
        certified="9e80c9c43c0eb7feb8af2da86034c1bf7e0080f2"
        old=b"/assets/analytics.v64323.js"
        new=b"/assets/analytics.v64342.js"
        for p in pages:
            prior=subprocess.check_output(["git","show",certified+":"+p.as_posix()])
            assert prior.count(old)==1 and p.read_bytes()==prior.replace(old,new),("Non-analytics page change",p)
        prior_js=subprocess.check_output(["git","show",certified+":"+str(ASSETS/"analytics.v64323.js")])
        before=b'["whatsapp_click","contact_email_click","format_guide_whatsapp_open"].includes(e)'
        after=b'["whatsapp_click","contact_email_click"].includes(e)'
        assert prior_js.count(before)==1
        assert (ASSETS/"analytics.v64342.js").read_bytes()==prior_js.replace(before,after)
        old_headers=subprocess.check_output(["git","show",certified+":"+str(ROOT/"_headers")])
        assert (ROOT/"_headers").read_bytes()==old_headers+b"\n/assets/analytics.v64342.js\n  ! Cache-Control\n  Cache-Control: public, max-age=31536000, immutable\n  Content-Type: text/javascript; charset=utf-8\n"
        expected={p.as_posix() for p in pages}|{str(ROOT/p) for p in ("VERSION","CHANGELOG.md","_headers","assets/analytics.v64342.js")}
        changed=set(subprocess.check_output(["git","diff","--name-only",certified,"--",str(ROOT)],text=True).splitlines())
        assert changed==expected,("Growth P1 scope drift",changed-expected,expected-changed)
        inventory=set(subprocess.check_output(["git","ls-tree","-r","--name-only",certified,"--",str(ROOT)],text=True).splitlines())
        assert {p.as_posix() for p in ROOT.rglob("*") if p.is_file()}==inventory|{str(ASSETS/"analytics.v64342.js")}
        print("GROWTH_META_SCOPE_OK: 33 exact pages; only script URL changed, previous asset preserved")
    if (ROOT/"VERSION").read_text().strip()=="6.43.43":
        certified="ceb04f554b1076b3e71f5a5c34ed80ae875dea52"
        for p in pages:
            prior=subprocess.check_output(["git","show",certified+":"+p.as_posix()])
            assert p.read_bytes()==growth_home_metadata(prior,p.relative_to(ROOT).as_posix()),("Unexpected change outside SEO description",p)
        expected={str(ROOT/p) for p in ("index.html","en/index.html","VERSION","CHANGELOG.md","sitemap.xml")}
        changed=set(subprocess.check_output(["git","diff","--name-only",certified,"--",str(ROOT)],text=True).splitlines())
        assert changed==expected,("Growth home metadata scope drift",changed-expected,expected-changed)
        inventory=set(subprocess.check_output(["git","ls-tree","-r","--name-only",certified,"--",str(ROOT)],text=True).splitlines())
        assert {p.as_posix() for p in ROOT.rglob("*") if p.is_file()}==inventory
        old_sitemap=ET.fromstring(subprocess.check_output(["git","show",certified+":"+str(ROOT/"sitemap.xml")]))
        new_sitemap=ET.parse(ROOT/"sitemap.xml").getroot()
        for url in (old_sitemap,new_sitemap):
            for item in url:
                if item.find("{*}loc").text in ("https://iberfit.cl/","https://iberfit.cl/en/"):
                    item.find("{*}lastmod").text="approved"
        assert ET.tostring(old_sitemap)==ET.tostring(new_sitemap),"Unrelated sitemap change"
        print("GROWTH_HOME_METADATA_OK: 2 approved descriptions; 33 pages visually identical, all other public assets preserved")
    manifest=json.loads((ROOT/"manifest.webmanifest").read_text())
    assert len(manifest["icons"])==4
    assert {i["purpose"] for i in manifest["icons"]}=={"any","maskable"}
    for i in manifest["icons"]:
        data=(ROOT/i["src"].lstrip("/")).read_bytes()
        assert data[:8]==b"\x89PNG\r\n\x1a\n"
        assert tuple(map(int,i["sizes"].split("x")))==struct.unpack(">II",data[16:24])
    print("NORTE_IDENTITY_OK: 33 HTML; exact vector hashes; four manifest icons")
if __name__=="__main__": check()
