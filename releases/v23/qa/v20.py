from pathlib import Path
from lxml import html
import sys
r=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'dist'
pages=[]
for p in r.rglob('*.html'):
 d=html.fromstring(p.read_text())
 if d.xpath('//body[contains(@class,"atelier-edition")]'):
  assert d.xpath('//body[contains(@class,"renaissance20")]'),p
  assert d.xpath('//link[@href="/assets/renaissance.css?v=23"]'),p
  pages.append(p)
for rel in ['index.html','aplicacion/index.html','online/index.html','en/index.html','en/online/index.html']:
 p=r/rel;d=html.fromstring(p.read_text())
 assert len(d.xpath('//figure[contains(@class,"product-visual")]//img'))==2,rel
 assert d.xpath('//figure[contains(@class,"product-visual")]/figcaption[not(normalize-space())]'),rel
 assert not d.xpath('//img[contains(@src,"qa-session.png")]'),rel
 for im in d.xpath('//figure[contains(@class,"product-visual")]//img'):
  assert (r/im.get("src").lstrip("/")).is_file(),rel
print(f'V20: Renaissance applied to {len(pages)} HTML pages/aliases; 5 real product compositions verified.')
