import { chromium } from 'playwright';
import axe from 'axe-core';
import fs from 'node:fs';
import assert from 'node:assert/strict';

const base = new URL(process.env.BASE_URL || 'http://127.0.0.1:4173');
const out = process.env.QA_OUT || '/tmp/pages-live-qa';
fs.mkdirSync(out,{recursive:true});
const origin = base.origin;
const versionResponse=await fetch(new URL('/VERSION?release_audit='+encodeURIComponent(process.env.GITHUB_RUN_ID||'local'),base));
assert(versionResponse.ok,'VERSION unavailable');
const observedVersion=(await versionResponse.text()).trim();
assert(/^\d+\.\d+\.\d+$/.test(observedVersion),'invalid VERSION');
if(process.env.EXPECTED_VERSION)assert.equal(observedVersion,process.env.EXPECTED_VERSION,'published VERSION mismatch');
const [major,minor,patch]=observedVersion.split('.').map(Number);
const identity2027=major>6||(major===6&&(minor>43||(minor===43&&patch>=36)));
const identityNorte=major>6||(major===6&&(minor>43||(minor===43&&patch>=37)));
const identitySignature=major>6||(major===6&&(minor>43||(minor===43&&patch>=44)));
const strictA11y=major>6||(major===6&&(minor>43||(minor===43&&patch>=33)));
const sitemap = await fetch(new URL('/sitemap.xml',base));
assert(sitemap.ok,'sitemap unavailable');
const xml=await sitemap.text();
const routes=[...xml.matchAll(/<loc>(https:\/\/iberfit\.cl\/[^<]*)<\/loc>/g)].map(x=>new URL(x[1]).pathname);
assert(routes.length>0 && new Set(routes).size===routes.length,'invalid sitemap routes');
const widths=[390,768,1440];
const representative=new Set(['/','/metodo/','/diagnostico-iri/','/contacto/','/presencial/','/hibrido/','/online/','/en/','/en/method/','/en/iri-assessment/','/en/contact/']);
const browser=await chromium.launch({headless:true});
const results=[],failures=[];
function deadline(task,ms,label){
  let timer;
  return Promise.race([Promise.resolve().then(task),new Promise((_,reject)=>{timer=setTimeout(()=>reject(new Error('AUDIT_DEADLINE '+label+' '+ms+'ms')),ms);})]).finally(()=>clearTimeout(timer));
}
function writeReport(){
  const accessibility=results.flatMap(x=>x.accessibility.map(v=>({route:x.route,width:x.width,...v})));
  const report={origin,observedVersion,strictA11y,routeCount:routes.length,viewportCount:widths.length,expectedChecks:routes.length*widths.length,results,failures,accessibility,notes:'Synthetic Chromium audit with third-party traffic blocked. Axe violations and timing measurements are reported; this is not a field CWV or manual WCAG certification.'};
  const tmp=out+'/report.json.tmp';
  fs.writeFileSync(tmp,JSON.stringify(report,null,2));
  fs.renameSync(tmp,out+'/report.json');
  return accessibility;
}
writeReport();
try{
  for(const width of widths){
    const context=await browser.newContext({viewport:{width,height:900},deviceScaleFactor:1});
    // Never send synthetic test traffic to external analytics or WhatsApp.
    await context.route('**/*',route=>new URL(route.request().url()).origin===origin?route.continue():route.abort());
    await context.addInitScript(()=>{
      localStorage.setItem('iberfit_consent_v2',JSON.stringify({version:'2026-07-12-v2',necessary:true,analytics:false,marketing:false}));
      window.__releaseVitals={lcp:0,cls:0};
      try{
        new PerformanceObserver(list=>{for(const e of list.getEntries())window.__releaseVitals.lcp=e.startTime;}).observe({type:'largest-contentful-paint',buffered:true});
        new PerformanceObserver(list=>{for(const e of list.getEntries())if(!e.hadRecentInput)window.__releaseVitals.cls+=e.value;}).observe({type:'layout-shift',buffered:true});
      }catch{}
    });
    for(const route of routes){
      const page=await context.newPage();
      page.setDefaultTimeout(8000);
      const errors=[],assets=[];
      let phase='navigation';
      console.log('PAGES_ROUTE_START',JSON.stringify({route,width}));
      page.on('pageerror',e=>errors.push(String(e)));
      page.on('response',r=>{
        const type=r.request().resourceType();
        if(new URL(r.url()).origin===origin && r.status()>=400 && ['script','stylesheet','font','image'].includes(type))assets.push({status:r.status(),url:new URL(r.url()).pathname});
      });
      try{
        await deadline(async()=>{
        const response=await page.goto(new URL(route,base).href,{waitUntil:'load',timeout:25000});
        assert(response?.ok(),'non-success navigation');
        phase='fonts';
        await deadline(()=>page.evaluate(()=>document.fonts.ready),8000,'fonts');
        phase='document';
        const state=await page.evaluate(()=>{
          const n=performance.getEntriesByType('navigation')[0];
          return {
            h1:document.querySelectorAll('h1').length,
            lang:document.documentElement.lang,
            overflow:Math.max(0,document.documentElement.scrollWidth-document.documentElement.clientWidth),
            focusables:[...document.querySelectorAll('a[href],button,input,select,textarea')].filter(x=>x.getClientRects().length).length,
            ttfb:n?Math.round(n.responseStart):null,
            domReady:n?Math.round(n.domContentLoadedEventEnd):null,
            load:n?Math.round(n.loadEventEnd):null,
            transferBytes:performance.getEntriesByType('resource').reduce((s,x)=>s+(x.transferSize||0),n?.transferSize||0),
            lcp:Math.round(window.__releaseVitals.lcp),
            cls:Number(window.__releaseVitals.cls.toFixed(4))
          };
        });
        if (major>6||(major===6&&(minor>43||(minor===43&&patch>=35)))) {
          assert.equal(await page.locator('.local-place-badge').count(),0,'obsolete local badge');
        }
        if(identity2027){
          phase='brand';
          const marks=page.locator('img.brand-mark');
          assert.equal(await marks.count(),2,'header/footer marks');
          for(let i=0;i<await marks.count();i++){
            const mark=marks.nth(i);
            // Footer logos are intentionally lazy-loaded. Bring the actual
            // image into view before decoding; never await an offscreen lazy
            // resource indefinitely. Geometry/source checks remain mandatory.
            phase='brand mark '+i+' scroll';
            await mark.scrollIntoViewIfNeeded({timeout:8000});
            phase='brand mark '+i+' load';
            await page.waitForFunction(e=>e.complete&&e.naturalWidth>0&&!!e.currentSrc,await mark.elementHandle(),{timeout:8000});
            phase='brand mark '+i+' decode';
            await deadline(()=>mark.evaluate(e=>e.decode()),8000,phase);
            assert(await mark.evaluate((e,{norte,signature})=>{const path=new URL(e.currentSrc).pathname;return e.complete&&e.naturalWidth>0&&e.naturalHeight>0&&getComputedStyle(e).objectFit==='contain'&&(norte?Math.abs(e.naturalWidth/e.naturalHeight-660/140)<.05&&path==='/assets/iberfit-firma-'+(signature?'oficial-2027-':'norte-')+(e.closest('.site-footer')?'oscuro':'claro')+'.svg':e.naturalWidth===e.naturalHeight&&path==='/assets/iberfit-isotipo-2027.svg')},{norte:identityNorte,signature:identitySignature}),'brand geometry or source');
          }
          if(route==='/'&&width===390){
            const icons=await page.evaluate(async()=>{
              const m=await (await fetch('/manifest.webmanifest')).json();
              return Promise.all(m.icons.map(async i=>{
                const r=await fetch(i.src);if(!r.ok)throw Error(i.src);
                const b=await createImageBitmap(await r.blob());
                const size=b.width+'x'+b.height;b.close();return [i.src,size,i.sizes,i.purpose];
              }));
            });
            assert.equal(icons.length,identityNorte?4:2);
            for(const [src,size,declared,purpose] of icons){assert(identitySignature?/\/(?:favicon-signature-2027-|icon-signature-2027-maskable-)/.test(src):identityNorte?/\/(?:favicon-norte-|icon-norte-maskable-)/.test(src):src.includes('favicon-2027-'));assert.equal(size,declared);if(identityNorte)assert(['any','maskable'].includes(purpose))}
            if(identityNorte)assert.equal(icons.filter(i=>i[3]==='maskable').length,2);
          }
        }
        assert.equal(state.h1,1,'H1 count');
        assert.equal(state.lang,route.startsWith('/en/')?'en':'es','language');
        assert(state.overflow<=2,'horizontal overflow: '+state.overflow);
        assert(state.focusables>0,'no interactive content');
        assert.equal(errors.length,0,'JavaScript error: '+errors.join(' | '));
        assert.equal(assets.length,0,'essential asset error: '+JSON.stringify(assets));
        // Broad synthetic failure budgets, not claims of field Core Web Vitals.
        assert(state.domReady!==null && state.domReady<=15000,'DOM readiness budget');
        phase='mobile dock';
        let dockChecks=0;
        if(['6.43.39','6.43.40','6.43.41','6.43.42','6.43.43','6.43.44'].includes(observedVersion) && width===390 && await page.locator('body:not(.norte-home) .device-dock').count()){
          const dock=page.locator('.device-dock');
          await page.evaluate(()=>window.scrollTo({top:0,behavior:'instant'}));
          await page.waitForFunction(()=>{const e=document.querySelector('.device-dock');return !e.classList.contains('is-visible')&&getComputedStyle(e).visibility==='hidden'&&getComputedStyle(e).pointerEvents==='none';},{},{timeout:3000});
          await page.evaluate(()=>window.scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'}));
          await page.waitForFunction(()=>document.querySelector('.device-dock').classList.contains('is-visible'),{},{timeout:3000});
          const state=await dock.evaluate(e=>({opacity:getComputedStyle(e).opacity,visibility:getComputedStyle(e).visibility,transition:getComputedStyle(e).transitionProperty,pointerEvents:getComputedStyle(e).pointerEvents}));
          assert.equal(state.opacity,'1','dock must not fade');
          assert.equal(state.visibility,'visible','dock visibility');
          assert.equal(state.pointerEvents,'auto','dock hit testing');
          assert(!state.transition.includes('opacity')&&!state.transition.includes('all'),'dock must not animate opacity');
          dockChecks=1;
        }
        phase='Atlas local';
        let atlasChecks=0;
        if(['6.43.40','6.43.41','6.43.42','6.43.43','6.43.44'].includes(observedVersion) && await page.locator('main.atlas-local').count()){
          const main=page.locator('main.atlas-local');
          assert.equal(await main.locator('.atlas-communes a').count(),7,'Atlas local navigation');
          assert.equal(await main.locator('a[data-track="cta_local_availability"]').count(),2,'Atlas contact tracking');
          assert.equal(await main.locator('.atlas-iri-feature a').count(),1,'optional IRI link');
          if(['6.43.41','6.43.42','6.43.43','6.43.44'].includes(observedVersion)){
            assert.equal(await main.locator('.atlas-report-spread').count(),1,'Signature report spread');
            assert.equal(await main.locator('.atlas-report-page li').count(),5,'IRI five assessment areas');
            assert.equal(await main.locator('.atlas-method .atlas-step').count(),3,'session decision stages');
            assert.notEqual(await main.locator('.atlas-hero-photo img').getAttribute('src'),await main.locator('.atlas-method img').getAttribute('src'),'distinct hero and method photograph');
            const spread=await main.locator('.atlas-report-spread').boundingBox();
            assert(spread&&spread.width>0&&spread.height>0,'IRI representation visible');
          }
          for(const image of await main.locator('img').all()){
            await image.scrollIntoViewIfNeeded({timeout:8000});
            await page.waitForFunction(e=>e.complete&&e.naturalWidth>0,await image.elementHandle(),{timeout:8000});
          }
          const disclosure=main.locator('.answer-disclosure-v6437').first();
          await disclosure.locator('summary').focus();
          await page.keyboard.press('Enter');
          assert(await disclosure.evaluate(e=>e.open),'Atlas FAQ keyboard open');
          await page.keyboard.press('Enter');
          assert(await disclosure.evaluate(e=>!e.open),'Atlas FAQ keyboard close');
          atlasChecks=1;
        }
        phase='accessibility';
        let accessibility=[];
        if(strictA11y || (representative.has(route) && width!==768)){
          await page.evaluate(axe.source);
          const report=await deadline(()=>page.evaluate(async()=>window.axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}})),20000,'axe');
          accessibility=report.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.length,targets:v.nodes.map(n=>n.target),details:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))}));
          if(accessibility.length) console.error('PAGES_AXE_FINDINGS',JSON.stringify({route,width,accessibility}));
        }
        phase='keyboard';
        let keyboardChecks=0;
        if(strictA11y){
          const rails=page.locator('[data-a11y-scroll="true"]');
          for(let i=0;i<await rails.count();i++){
            const rail=rails.nth(i);
            await rail.focus();
            assert(await rail.evaluate(e=>document.activeElement===e && e.tabIndex===0 && !!(e.getAttribute('aria-label')||e.getAttribute('aria-labelledby'))),'rail focus or name');
            await page.keyboard.press('Home');
            await page.keyboard.press('ArrowRight');
            await page.waitForFunction(e=>e.scrollLeft>2,await rail.elementHandle(),{timeout:2000});
            await page.keyboard.press('End');
            await page.waitForFunction(e=>e.scrollWidth-e.clientWidth-e.scrollLeft<=3,await rail.elementHandle(),{timeout:2000});
            await page.keyboard.press('Home');
            await page.waitForFunction(e=>e.scrollLeft<=3,await rail.elementHandle(),{timeout:2000});
            keyboardChecks++;
          }
        }
        phase='screenshots';
        if(identity2027&&route==='/'&&(width===390||width===1440)){
          await page.locator('.site-header .brand').screenshot({path:out+'/brand-'+width+'.png'});
          await page.locator('.site-footer .footer-brand').screenshot({path:out+'/footer-brand-'+width+'.png'});
        }
        if(['6.43.39','6.43.40','6.43.41','6.43.42','6.43.43','6.43.44'].includes(observedVersion) && (width===390||width===1440) && ['/entrenador-personal-las-condes/','/entrenador-personal-vitacura/','/entrenamiento-personal-providencia/','/en/personal-trainer-las-condes/'].includes(route)){
          const name=route.replace(/^\//,'').replace(/\/$/,'').replaceAll('/','-');
          await page.locator(['6.43.40','6.43.41','6.43.42','6.43.43','6.43.44'].includes(observedVersion)?'.atlas-cover':'.hero').screenshot({path:out+'/local-'+name+'-'+width+'.png',timeout:8000});
          if(['6.43.41','6.43.42','6.43.43','6.43.44'].includes(observedVersion)&&route==='/entrenador-personal-las-condes/')await page.locator('.atlas-iri-feature').screenshot({path:out+'/local-iri-'+width+'.png',timeout:8000});
        }
        results.push({route,width,...state,accessibility,keyboardChecks,dockChecks,atlasChecks});
        },45000,route+' '+width);
        console.log('PAGES_ROUTE_OK',JSON.stringify({route,width,keyboardChecks:results.at(-1).keyboardChecks,axeViolations:results.at(-1).accessibility.length}));
      }catch(e){
        const failure={route,width,phase,error:String(e),errors,assets};
        failures.push(failure);
        console.error('PAGES_ROUTE_FAIL',JSON.stringify(failure));
        // A stalled renderer is not an accessibility pass. Preserve partial
        // evidence and stop instead of repeating a systemic timeout 96 times.
        if(String(e).includes('AUDIT_DEADLINE'))throw e;
      }finally{
        writeReport();
        await deadline(()=>page.close(),8000,'page.close');
      }
    }
    await deadline(()=>context.close(),8000,'context.close');
  }
}finally{
  writeReport();
  await deadline(()=>browser.close(),8000,'browser.close');
}
const accessibility=writeReport();
console.log('PAGES_BROWSER_360',JSON.stringify({routes:routes.length,checks:results.length,failures:failures.length,keyboardChecks:results.reduce((sum,x)=>sum+x.keyboardChecks,0),axeViolations:accessibility.length,critical:accessibility.filter(x=>x.impact==='critical').length,serious:accessibility.filter(x=>x.impact==='serious').length}));
if(failures.length)throw new Error(JSON.stringify(failures.slice(0,10)));
assert.equal(results.length,routes.length*widths.length,'incomplete route/viewport audit');
if(strictA11y){
  assert(results.some(x=>x.keyboardChecks>0),'keyboard checks missing');
  if(['6.43.39','6.43.40','6.43.41','6.43.42','6.43.43','6.43.44'].includes(observedVersion))assert(results.some(x=>x.dockChecks>0),'mobile dock checks missing');
  if(['6.43.40','6.43.41','6.43.42','6.43.43','6.43.44'].includes(observedVersion))assert.equal(results.filter(x=>x.atlasChecks===1).length,42,'Incomplete bilingual Atlas route checks');
  assert.equal(accessibility.length,0,'Accessibility regression: '+JSON.stringify(accessibility.slice(0,8)));
}
