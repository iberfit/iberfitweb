'use strict';
const assert=require('node:assert/strict'), vm=require('node:vm'), fs=require('node:fs');
const code=fs.readFileSync('candidate/v628/assets/analytics-config.js','utf8');
const key='iberfit_acquisition_v1';
function run(referrer='',tag='',consent=true,stored=null){
  const events=[], storage=new Map(), listeners={};
  let grant=consent;
  if(stored) storage.set(key,stored);
  const u=new URL('https://iberfit.cl/?utm_source='+tag+'&utm_campaign=private');
  const window={iberfitTrack:(name,params={})=>events.push({name,params})};
  const document={referrer,addEventListener:(name,fn)=>listeners[name]=fn};
  const localStorage={getItem:()=>JSON.stringify({version:'2026-07-12-v2',analytics:grant})};
  const sessionStorage={getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v),removeItem:k=>storage.delete(k)};
  vm.runInNewContext(code,{window,document,localStorage,sessionStorage,URL,location:{href:u.href,origin:u.origin,pathname:u.pathname}});
  listeners.DOMContentLoaded();
  return {events,storage,track:(name)=>window.iberfitTrack(name),consent:v=>grant=v};
}
const cases=[
 ['gemini.google.com','gemini'],['chatgpt.com','chatgpt'],['www.perplexity.ai','perplexity'],['copilot.microsoft.com','copilot'],['claude.ai','claude'],
 ['google.cl','google'],['google.es','google'],['www.bing.com','bing'],['m.facebook.com','facebook'],['l.instagram.com','instagram'],
 ['vm.tiktok.com','tiktok'],['m.youtube.com','youtube'],['youtu.be','youtube'],['www.linkedin.com','linkedin'],['lnkd.in','linkedin'],
 ['www.pinterest.com','pinterest'],['www.reddit.com','reddit'],['duckduckgo.com','duckduckgo'],['search.yahoo.com','yahoo'],
 ['youtube.com.evil.example','other_external'],['notyoutube.com','other_external'],['external.example','other_external'],
 ['app.iberfit.cl','internal_unknown'],['iberfit.cl','internal_unknown']
];
for(const [host,expected] of cases){
 const c=run('https://'+host+'/private');
 assert.equal(c.storage.get(key),expected,host);
 c.track('whatsapp_click');
 assert.equal(c.events.filter(e=>e.name==='acquisition_context').length,1);
 assert.equal(c.events.at(-1).params.acquisition_source,expected);
 assert.equal(c.events.at(-1).params.page_referrer,'');
 assert(!JSON.stringify(c.events).includes('private'),host);
}
for(const tag of ['tiktok','youtube','linkedin','pinterest','reddit','duckduckgo','yahoo','google_business_profile']){
 const c=run('',tag); assert.equal(c.storage.get(key),tag);
 assert(!JSON.stringify(c.events).includes('private'));
}
assert.equal(run('','next').storage.get(key),'direct');
assert.equal(run('https://youtube.com/watch','unknown').storage.get(key),'youtube');
assert.equal(run('https://iberfit.cl/metodo/','',true,'tiktok').storage.get(key),'tiktok');
assert.equal(run('','',true,'invalid').storage.get(key),'direct');
const c=run('','youtube',false,'linkedin');
assert.equal(c.storage.has(key),false);assert.equal(c.events.length,0);
c.consent(true);c.track('consent_updated');assert.equal(c.storage.get(key),'youtube');
c.consent(false);c.track('consent_updated');assert.equal(c.storage.has(key),false);
assert.equal(c.events.at(-1).params.acquisition_source,undefined);
c.consent(true);c.track('consent_updated');assert.equal(c.events.filter(e=>e.name==='acquisition_context').length,2);
console.log('ACQUISITION_360_OK: '+cases.length+' host cases, 8 tags, consent lifecycle and privacy');
