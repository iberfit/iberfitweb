import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
const config=readFileSync(new URL('../candidate/v628/assets/analytics-config.js',import.meta.url),'utf8');
const analytics=readFileSync(new URL('../candidate/v628/assets/analytics.v64349.js',import.meta.url),'utf8');
function boot(url,consent,referrer=''){
 const location=new URL(url), listeners=[], scripts=[], storage=new Map();
 const localStorage={getItem:()=>JSON.stringify({version:'2026-07-12-v2',analytics:consent,marketing:false})};
 const sessionStorage={getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v),removeItem:k=>storage.delete(k)};
 const document={referrer,title:'IBERFIT',documentElement:{lang:'es'},body:{dataset:{page:'home'}},head:{appendChild:s=>scripts.push(s.src)},createElement:()=>({}),addEventListener:(n,f)=>{if(n==='DOMContentLoaded')listeners.push(f)},querySelectorAll:()=>[]};
 const ctx={URL,location,document,localStorage,sessionStorage,innerWidth:1200,addEventListener(){},setTimeout(){},console};
 ctx.window=ctx;vm.createContext(ctx);vm.runInContext(config,ctx);vm.runInContext(analytics,ctx);listeners.forEach(f=>f());
 return {ctx,scripts,events:()=>ctx.dataLayer.map(a=>Array.from(a)).filter(a=>a[0]==='event')};
}
for(const host of ['https://preview.web-iberfit.pages.dev','http://localhost','https://iberfit.cl.example.org','http://iberfit.cl']){
 test('blocks '+host,()=>{const b=boot(host,true);b.ctx.iberfitTrack('whatsapp_click');assert.equal(b.scripts.length,0);assert.equal(b.events().length,0);assert.equal(b.ctx.iberfitAcquisitionSource(),null)});
}
test('denied consent',()=>{const b=boot('https://iberfit.cl',false);b.ctx.iberfitTrack('whatsapp_click');assert.equal(b.scripts.length,0);assert.equal(b.events().length,0)});
for(const host of ['https://iberfit.cl','https://www.iberfit.cl']){
 test('production '+host,()=>{const b=boot(host+'/?utm_source=chatgpt&private=secret',true);assert.equal(b.scripts.length,1);const p=b.events().find(a=>a[1]==='page_view')[2];assert.equal(p.acquisition_source,'chatgpt');assert.equal(p.page_location,host+'/');assert.equal(p.page_referrer,'');b.ctx.iberfitTrack('whatsapp_click');b.ctx.iberfitTrack('whatsapp_click');assert.equal(b.events().filter(a=>a[1]==='generate_lead').length,2);assert.equal(b.events().filter(a=>a[1]==='contact_intent').length,2);assert.equal(b.events().filter(a=>['qualify_lead','close_convert_lead','purchase'].includes(a[1])).length,0)});
}
test('unknown source not invented',()=>{const b=boot('https://iberfit.cl/?utm_source=next',true);assert.notEqual(b.ctx.iberfitAcquisitionSource(),'next')});

test('malformed consent does not grant tracking',()=>{const b=boot('https://iberfit.cl','true');b.ctx.iberfitTrack('whatsapp_click');assert.equal(b.scripts.length,0);assert.equal(b.events().length,0)});

test('native attribution retains only recognized origin and tags',()=>{const b=boot('https://iberfit.cl/?utm_source=chatgpt&utm_medium=ai-assistant&utm_campaign=private_secret',true,'https://www.google.cl/private?q=secret');const p=b.events().find(a=>a[1]==='page_view')[2];assert.equal(p.page_referrer,'https://google.cl/');assert.equal(p.campaign_source,'chatgpt');assert.equal(p.campaign_medium,'ai-assistant');assert(!JSON.stringify(p).includes('secret'));});
test('unknown native attribution remains unclassified',()=>{const b=boot('https://iberfit.cl/?utm_source=private_secret&utm_medium=private_secret',true,'https://unknown.example/private');const p=b.events().find(a=>a[1]==='page_view')[2];assert.equal(p.page_referrer,'');assert.equal(p.campaign_source,undefined);assert.equal(p.campaign_medium,undefined);assert.equal(p.acquisition_source,'other_external');});
