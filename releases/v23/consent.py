from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit
import sys,json,mimetypes
root=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
results=[]
with sync_playwright() as p:
 b=p.chromium.launch(args=['--no-sandbox'])
 for choice in ['necessary','audience','all']:
  ctx=b.new_context()
  external=[]
  def route(r):
   u=urlsplit(r.request.url)
   if u.netloc!='iberfit.cl':
    external.append(u.netloc);r.abort();return
   f=root/u.path.lstrip('/')
   if f.is_dir():f=f/'index.html'
   if f.is_file(): r.fulfill(status=200,body=f.read_bytes(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
   else:r.fulfill(status=404,body='not found')
  ctx.route('**/*',route)
  page=ctx.new_page();page.goto('https://iberfit.cl/');page.wait_for_selector('[data-consent-'+choice+']')
  assert not external,external
  page.locator('[data-consent-'+choice+']').click();page.wait_for_timeout(500)
  state=page.evaluate("JSON.parse(localStorage.getItem('iberfit_consent_v2'))")
  assert state['analytics']==(choice!='necessary') and state['marketing']==(choice=='all'),state
  assert ('www.googletagmanager.com' in external)==(choice!='necessary'),external
  assert ('connect.facebook.net' in external)==(choice=='all'),external
  if choice!='necessary':
   page.evaluate("window.iberfitTrack('whatsapp_click',{page:'home'})")
   assert page.evaluate("window.dataLayer.some(e=>e[0]==='event'&&e[1]==='contact_intent')")
  page.reload();page.wait_for_timeout(250)
  assert page.locator('[data-consent-'+choice+']').count()==0
  results.append({'choice':choice,'state':state,'external_attempts':external,'real_events_sent':False});ctx.close()
 b.close()
(out/'consent.json').write_text(json.dumps(results,indent=2));print('CONSENT PASS',len(results))
