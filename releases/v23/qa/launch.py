from pathlib import Path
from lxml import html
from collections import Counter
from urllib.parse import urlsplit,unquote
import json,sys,xml.etree.ElementTree as ET,hashlib
repo=Path(__file__).resolve().parents[1]
cfg=json.loads((repo/'tools/launch-routes.json').read_text())
root=Path(sys.argv[1]) if len(sys.argv)>1 else repo/'dist'
public=len(sys.argv)>1
titles=[];descs=[];errs=[];city_pages=[]
for route in cfg['routes']:
 p=root/route.lstrip('/')/'index.html'
 d=html.parse(str(p));expected=cfg['origin']+route
 assert d.xpath('//link[@rel="canonical"]/@href')==[expected], route
 assert len(d.xpath('//main//h1'))==1,route
 title=d.xpath('string(//title)');desc=d.xpath('string(//meta[@name="description"]/@content)')
 assert title and desc,route
 titles.append(title);descs.append(desc)
 assert d.xpath('string(//meta[@property="og:url"]/@content)')==expected,route
 for prop in ('og:title','og:description','og:image','og:image:alt'):assert d.xpath(f'string(//meta[@property="{prop}"]/@content)'),(route, prop)
 for key in ('twitter:card','twitter:title','twitter:description','twitter:image'):assert d.xpath(f'string(//meta[@name="{key}"]/@content)'),(route,key)
 image=d.xpath('string(//meta[@property="og:image"]/@content)')
 assert (root/urlsplit(image).path.lstrip('/')).exists(),(route,image)
 graph=json.loads(d.xpath('string(//script[@type="application/ld+json"])'))['@graph']
 assert any(g.get('@type')=='WebPage' and g['url']==expected for g in graph)
 assert not any(g.get('@type')=='LocalBusiness' for g in graph)
 assert ('noindex' not in d.xpath('string(//meta[@name="robots"]/@content)'))==public,route
 assert all(i.get('alt') is not None for i in d.xpath('//img')),route
 if route in cfg['language_pairs'] or route in cfg['language_pairs'].values():
  es=route if route in cfg['language_pairs'] else next(k for k,v in cfg['language_pairs'].items() if v==route)
  assert d.xpath('//footer//a[@lang]/@href')==[es if route.startswith('/en/') else cfg['language_pairs'][es]],route
  for lang,r in [('es-CL',es),('en',cfg['language_pairs'][es]),('x-default',es)]:assert d.xpath(f'//link[@hreflang="{lang}"]/@href')==[cfg['origin']+r],route
 if d.xpath('//body[@data-locality]') and not route.startswith('/en/'):
  city=d.xpath('string(//body/@data-locality)');city_pages.append(city)
  assert len(d.xpath('//*[@id="modalidades-local"]//article'))==3
  assert len(d.xpath('//*[@id="preguntas-local"]//details'))==3
  assert any('comuna='+city in unquote(a) for a in d.xpath('//main//a/@href')),city
  assert d.xpath('//*[@id="modalidades-local"]//img'),city
assert len(set(titles))==len(titles)
assert len(set(descs))==len(descs)
assert len(set(city_pages))==7
assert set(json.loads((repo/'tools/live-sitemap-routes.json').read_text()))<=set(cfg['routes'])
assert len(cfg['language_pairs'])==17
credits=json.loads((root/'assets/territory-photo-credits.json').read_text())
assert len(credits)==5
assert {c["city"] for c in credits}=={"Las Condes","Vitacura","Providencia","Ñuñoa","La Reina"}
for route in cfg['routes']:
 d=html.parse(str(root/route.lstrip('/')/'index.html'))
 if d.xpath('//body[@data-territory]'):
  assert len(d.xpath('//figure[contains(@class,"territory-photo")]//img'))==1,route
  if d.xpath('//body[@data-territory="lo-barnechea" or @data-territory="penalolen"]'):
   assert d.xpath('//figure[contains(@class,"lifestyle-photo")]//img[@aria-describedby="procedencia-visual"]'),route
   assert not d.xpath('//figure[contains(@class,"territory-photo")]//figcaption'),route
  else:assert d.xpath('//figure[contains(@class,"territory-photo")]//figcaption//a'),route
for alias,canonical in cfg['aliases'].items():
 if alias=='/index.html':continue
 f=root/alias.lstrip('/')
 if f.is_dir():f=f/'index.html'
 assert f.exists(), alias
 assert html.parse(str(f)).xpath('//link[@rel="canonical"]/@href')==[cfg['origin']+canonical],alias
if public:
 assert (root/'_redirects').read_text()==''.join(f'{a} {r} 301\n' for a,r in cfg['aliases'].items() if a!='/index.html')+'/en/contacto/ /en/contact/ 301\n/en/contacto /en/contact/ 301\n'
 assert 'User-agent: GPTBot\nDisallow: /' in (root/'robots.txt').read_text()
 assert 'User-agent: OAI-SearchBot\nAllow: /' in (root/'robots.txt').read_text()
 assert len(ET.parse(root/'sitemap.xml').getroot())==len(cfg['routes'])
 assert 'frame-ancestors \'none\'' in (root/'_headers').read_text()
 assert 'Content-Signal: search=yes, ai-input=yes, ai-train=no' in (root/'_headers').read_text()
 assert 'La revisión privada no carga' not in (root/'privacidad/index.html').read_text()
 assert 'The private preview does not load' not in (root/'en/privacy/index.html').read_text()
else:
 assert 'Disallow: /' in (root/'robots.txt').read_text()
 assert not (root/'sitemap.xml').exists()
print(f'PASS {len(cfg["routes"])} unique page titles/descriptions, canonical/OG/structured data, 17 reciprocal language pairs, 7 custom city pages, {len(cfg["aliases"])} aliases, {"public release" if public else "private preview"} indexing policy.')

# Single brand source: every active lockup is taken from the production master.
brand=json.loads((root/'assets/brand-provenance.json').read_text())
for n,v in brand.items():assert hashlib.sha256((root/'assets'/n).read_bytes()).hexdigest()==v['sha256'],n
from lxml import etree
full=etree.parse(str(root/'assets/iberfit-firma-oficial-2027-oscuro.svg'))
icon=etree.parse(str(root/'assets/iberfit-isotipo-oficial-2027.svg'))
assert full.xpath('//*[@id="isotipo"]/*/@d')==icon.xpath('//*[@id="isotipo"]/*/@d')
for p in root.rglob('*.html'):
 s=p.read_text()
 for old in ['iberfit-firma-norte','iberfit-isotipo-norte','Cerro 18','cerro 18','Quebrada de Macul','territorio-lo-barnechea','territorio-penalolen']:assert old not in s,(p,old)
 d=html.parse(str(p))
 if d.xpath('//header[contains(@class,"site-header")]'):
  assert d.xpath('//header[contains(@class,"site-header")]//img[contains(@src,"iberfit-firma-oficial-2027")]'),p
  assert d.xpath('//link[@rel="icon" and contains(@href,"favicon-signature-2027")]'),p
print('PASS official 2027 exact brand files, official paths and exclusive visual references; five licensed local locations and two lifestyle profiles.')

# V18: transparent official mark and inclusive local positioning.
from PIL import Image
from lxml import etree
f=etree.parse(str(root/'assets/favicon-signature-2027-transparent.svg'))
assert f.xpath('//*[@id="isotipo"]/*/@d')==icon.xpath('//*[@id="isotipo"]/*/@d')
for size in (48,96):
 im=Image.open(root/'assets'/f'favicon-signature-2027-transparent-{size}.png')
 assert im.mode=='RGBA' and im.getpixel((0,0))[3]==0
for route in cfg['routes']:
 d=html.parse(str(root/route.lstrip('/')/'index.html'))
 assert d.xpath('//link[@rel="icon" and @type="image/svg+xml" and contains(@href,"transparent.svg")]'),route
 if d.xpath('//body[@data-locality]'):
  desc=d.xpath('string(//meta[@name="description"]/@content)')
  assert desc==d.xpath('string(//meta[@property="og:description"]/@content)'),route
  assert any(word in desc.lower() for word in ('movilidad','mobility')),route
  assert any(word in desc.lower() for word in ('rendimiento','performance','preparación deportiva','sport preparation','sport','deporte')),route
  if d.xpath('//body[@data-territory="lo-barnechea"]'):
   assert not d.xpath('//main//img[contains(@src,"performance-resistencia") or contains(@src,"performance-pista")]'),route
print('PASS V18 transparent official icon, bilingual inclusive metadata and Lo Barnechea imagery.')
