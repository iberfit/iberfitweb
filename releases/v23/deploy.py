"""Use the existing protected Cloudflare Pages controller, not a Worker."""
from pathlib import Path
import importlib.util,sys,json,os,urllib.parse
from html.parser import HTMLParser
root=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('controller',root/'.github/scripts/pages_release_360.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
request=m.request_data(sys.argv[1]);package=Path(sys.argv[2]);dest=Path(sys.argv[3]);m.unpack(package/('IBERFIT-WEB-'+request['version']+'.zip'),package/'SHA256.json',dest,request)
cf=m.Cloudflare(os.environ['CLOUDFLARE_API_TOKEN']);previous_source=m.deployment_source(cf,request['previous_id'])
def smoke(base,directory,version,exact=False):
 m.smoke(base,directory,version,exact)
 for f in ['assets/renaissance.css','assets/atelier.js','assets/analytics-16.js','assets/product-view.js','llms.txt','b7a4d91f3e6c4820a5d8f1c73e9b264d.txt']:
  assert m.get(base+'/'+f)==(directory/f).read_bytes(),f
 # Host-level headers and indexability, including Cloudflare's anonymous response.
 import urllib.request
 with urllib.request.urlopen(urllib.request.Request(base+'/',headers={'User-Agent':'IBERFIT-Release-QA/1'}),timeout=30) as r:
  h=r.headers; body=r.read().decode()
  assert 'content-security-policy' in h and h.get('X-Content-Type-Options')=='nosniff'
  if base!=m.PUBLIC:
   assert 'noindex' in h.get('X-Robots-Tag','').lower(), 'Pages preview must be noindex'
  if base==m.PUBLIC:
   assert 'noindex' not in h.get('X-Robots-Tag','').lower()
   assert 'index,follow,max-image-preview:large' in body
 for alias in ['/sobre.html','/en/contacto/','/journal/']:
  with urllib.request.urlopen(urllib.request.Request(base+alias,headers={'User-Agent':'IBERFIT-Release-QA/1'}),timeout=25) as r: assert r.status==200 and r.geturl()!=base+alias,alias
d=m.promote(cf,request,dest,smoke_fn=smoke)
evidence={'mode':request['mode'],'source':request['source'],'version':request['version'],'deployment_id':d['id'],'url':m.immutable_url(d),'previous_id':request['previous_id'],'previous_source':previous_source}
Path('pages-v23-evidence.json').write_text(json.dumps(evidence,indent=2));print(json.dumps(evidence))
