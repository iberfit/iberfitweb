from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
root=Path(__file__).resolve().parents[1]/'dist'
class Page(HTMLParser):
 def __init__(self):super().__init__();self.refs=[];self.ids=set();self.meta=[];self.scenes=[];self.h1=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  if tag=='h1':self.h1+=1
  if 'data-scene' in a:self.scenes.append(a['data-scene'])
  for k in ('href','src','poster'):
   if k in a:self.refs.append(a[k])
  if 'srcset' in a:self.refs.extend(x.strip().split()[0] for x in a['srcset'].split(','))
  if tag=='meta' and a.get('http-equiv')=='refresh':self.refs.append(a['content'].split('url=')[1])
pages={}
for p in root.rglob('*.html'):
 if p.name.startswith('test'):continue
 x=Page();x.feed(p.read_text());pages[p]=x
errors=[]
for p,x in pages.items():
 for u in x.refs:
  parsed=urlsplit(u)
  if parsed.scheme or parsed.netloc:continue
  if parsed.path:
   t=(root/parsed.path.lstrip('/')) if parsed.path.startswith('/') else (p.parent/unquote(parsed.path))
   t=t.resolve()
   if t.is_dir():t=t/'index.html'
   if not t.exists():errors.append((str(p.relative_to(root)),u))
   elif parsed.fragment and t in pages and not parsed.fragment in pages[t].ids:errors.append((str(p.relative_to(root)),u,'missing anchor'))
  elif parsed.fragment and parsed.fragment not in x.ids:errors.append((str(p.relative_to(root)),u,'missing anchor'))
 if 'journal' not in p.parts and ('>Journal<' in p.read_text() or 'href="/journal/' in p.read_text()):errors.append((str(p),'obsolete name'))
 for s in x.scenes:
  for w in [768,1536]:
   if not (root/'assets'/f'{s}-{w}.webp').exists():errors.append((str(p),s,w))
assert not errors,errors
assert all(len(pages[root/p].scenes)==3 for p in ('index.html','en.html','en/index.html'))
assert len(list((root/'cuaderno').rglob('index.html')))==4
assert len(list((root/'journal').rglob('index.html')))==4
print(f'PASS: {len(pages)} HTML routes, all internal references, image variants and editorial aliases.')
