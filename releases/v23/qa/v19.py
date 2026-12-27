from pathlib import Path
from lxml import html
from collections import Counter
import json,xml.etree.ElementTree as ET,sys
repo=Path(__file__).resolve().parents[1]
root=Path(sys.argv[1]) if len(sys.argv)>1 else repo/'dist'
cfg=json.loads((repo/'tools/launch-routes.json').read_text())
for route in cfg['routes']:
 d=html.parse(str(root/route.lstrip('/')/'index.html'))
 assert not d.xpath('//img[not(@alt) or not(@width) or not(@height)]'),route
 assert not [x for x,n in Counter(d.xpath('//@id')).items() if n>1],route
 assert not d.xpath('//*[@onclick or @onload or @onerror or @style]'),route
 assert not d.xpath('//script[not(@src) and not(@type="application/ld+json")]'),route
 assert all('noopener' in a.get('rel','') for a in d.xpath('//a[@target="_blank"]')),route
 assert not d.xpath('//main//h1[contains(.,"Entrena entre semana")]'),route
a=(root/'assets/analytics-16.js').read_text()
assert 'generate_lead' not in a and '"ContactIntent"' in a and 'productionHost()' in a
assert 'iberfitAcquisitionSource?.(),document' in a
assert 'window.iberfitSafeAttribution(),acquisition_source' in (root/'assets/analytics-config.js').read_text()
if (root/'sitemap.xml').exists():
 ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9','h':'http://www.w3.org/1999/xhtml'}
 urls=ET.parse(root/'sitemap.xml').findall('s:url',ns)
 assert len(urls)==39
 assert sum(len(u.findall('h:link',ns)) for u in urls)==102
 assert 'includeSubDomains' not in (root/'_headers').read_text()
print('PASS V19: 39 pages, alt/dimensions, unique IDs, CSP-compatible markup, safe links, contact intent and attribution; public hreflang if present.')
