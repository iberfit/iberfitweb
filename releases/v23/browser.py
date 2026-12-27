from pathlib import Path
from playwright.sync_api import sync_playwright
import sys, json, time, concurrent.futures
from urllib.parse import urlparse
base=sys.argv[1].rstrip('/')
qa=sys.argv[2].rstrip('/')
out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
def check(name,url,condition,timeout):
 with sync_playwright() as p:
  b=p.chromium.launch(args=['--no-sandbox'])
  ctx=b.new_context(viewport={'width':1440,'height':900},reduced_motion='no-preference')
  ctx.route('**/*',lambda r:r.continue_() if urlparse(r.request.url).netloc==urlparse(qa).netloc else r.abort())
  page=ctx.new_page(); page.goto(qa+url)
  page.wait_for_function('()=>{try{return '+condition+'}catch{return false}}',timeout=timeout)
  result=json.loads(page.locator('#out').inner_text());(out/(name+'.json')).write_text(json.dumps(result,indent=2))
  if name=='responsive':
   assert result['done']==result['total']==273 and not result['errors'] and not result['low'],result
  else: assert all(x['ok'] for x in result['results']),result
  b.close();print(name,'PASS',flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:
 fs=[e.submit(check,'responsive','/visual-v23.html','JSON.parse(document.querySelector("#out").textContent).done===273',240000),e.submit(check,'cadence-es','/cover-cadence.html?w=390','JSON.parse(document.querySelector("#out").textContent).done===true',90000),e.submit(check,'cadence-en','/cover-cadence.html?w=1440&lang=en','JSON.parse(document.querySelector("#out").textContent).done===true',90000)]
 for f in fs:f.result()
