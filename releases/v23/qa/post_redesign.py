"""Read-only checks of a reconstructed candidate or public iberfit.cl."""
import asyncio, json, re, sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

class IDs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
    def handle_starttag(self, tag, attrs):
        self.ids.update(v for k,v in attrs if k=='id')

def anchors(root):
    content=(root/'llms.txt').read_text()
    links={u.rstrip('.,;:') for u in re.findall(r'https://iberfit\.cl/[^\s,)]+',content)}
    for u in links:
        a=urlsplit(u)
        f=root/a.path.lstrip('/')
        if f.is_dir(): f=f/'index.html'
        assert f.is_file(),u
        if a.fragment:
            x=IDs()
            x.feed(f.read_text())
            assert a.fragment in x.ids,u
    print('Canonical references verified:',len(links))

async def audit(root,out,base):
    from playwright.async_api import async_playwright
    paths=[urlsplit(x.text).path for x in ET.parse(root/'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    assert len(paths)==39, len(paths)
    out.mkdir(parents=True,exist_ok=True)
    rows=[]
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w,h in [(390,844),(768,1024),(1024,768),(1440,900),(1920,1080)]:
            ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1, service_workers='block', reduced_motion='reduce')
            async def intercept(route):
                u=urlsplit(route.request.url)
                if route.request.url.startswith(base+'/') and route.request.method=='GET':
                    await route.continue_()
                else:
                    await route.abort()
            await ctx.route('**/*',intercept)
            page=await ctx.new_page()
            for path in paths:
                try:
                    response=await page.goto(base+path,wait_until='load',timeout=30000)
                    await page.evaluate('document.fonts.ready')
                    result=await page.evaluate("""() => { const d=document.documentElement, h=document.querySelector('h1'), r=h?.getBoundingClientRect(); return {overflow:d.scrollWidth>d.clientWidth+2,headingOutside:!r||r.left<-2||r.right>d.clientWidth+2,h1:document.querySelectorAll('h1').length}; }""")
                    rows.append(dict(path=path,width=w,height=h,status=response.status,**result))
                    if path in ['/', '/contacto/', '/diagnostico-iri/', '/aplicacion/', '/entrenador-personal-las-condes/']:
                        # Reject optional tracking before screenshots; no outbound data.
                        necessary=page.get_by_role('button',name=re.compile('Solo necesarias|Necessary only',re.I))
                        if await necessary.count() and await necessary.first.is_visible(): await necessary.first.click()
                        # A full-page screenshot alone does not trigger native lazy loading.
                        await page.evaluate("""async () => {
                            for(let y=0;y<document.documentElement.scrollHeight;y+=Math.max(250,innerHeight*.75)){
                                window.scrollTo(0,y);
                                await new Promise(r=>setTimeout(r,65));
                            }
                            window.scrollTo(0,0);
                            await new Promise(r=>setTimeout(r,200));
                        }""")
                        await page.evaluate("""async () => {
                            const visible=[...document.images].filter(i=>i.getClientRects().length&&i.offsetWidth&&i.offsetHeight);
                            await Promise.race([Promise.allSettled(visible.map(i=>i.decode())),new Promise(r=>setTimeout(r,8000))]);
                        }""")
                        broken=await page.evaluate("""() => [...document.images].filter(i=>i.getClientRects().length&&i.offsetWidth&&i.offsetHeight&&(!i.complete||!i.naturalWidth)).map(i=>i.currentSrc||i.src)""")
                        assert not broken, (path,w,broken)
                        await page.screenshot(path=str(out/f'{w}-{path.strip("/").replace("/","-") or "home"}.png'),animations='disabled',full_page=True)
                except Exception as e:
                    rows.append(dict(path=path,width=w,error=str(e)))
            await ctx.close()
        await b.close()
    (out/'responsive.json').write_text(json.dumps(rows,indent=2))
    failed=[x for x in rows if x.get('status')!=200 or x.get('overflow') or x.get('headingOutside') or x.get('h1')!=1 or x.get('error')]
    print('checks',len(rows),'failed',len(failed))
    assert not failed,failed

if __name__=='__main__':
    root=Path(sys.argv[1])
    anchors(root)
    if len(sys.argv)>2:
        asyncio.run(audit(root,Path(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else 'https://iberfit.cl'))
