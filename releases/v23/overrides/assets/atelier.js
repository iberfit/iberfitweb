(()=>{'use strict';const root=document.documentElement,menu=document.querySelector('.menu'),nav=document.querySelector('#nav'),motion=document.querySelector('#motion-toggle'),media=matchMedia('(prefers-reduced-motion: reduce)');const en=root.lang==='en',key='iberfit.motion.disabled';let userOff=false;try{userOff=localStorage.getItem(key)==='1'}catch{}let enabled=!userOff&&!media.matches;const running=new Set();function close(){nav.classList.remove('open');menu.setAttribute('aria-expanded','false')}menu.addEventListener('click',()=>{const on=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(on))});nav.addEventListener('click',e=>{if(e.target.closest('a'))close()});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){close();menu.focus()}});matchMedia('(min-width:961px)').addEventListener('change',close);
const bar=document.querySelector('.reading-progress i');let frame=0;function update(){frame=0;if(bar)bar.style.transform='scaleX('+Math.min(1,Math.max(0,scrollY/Math.max(1,root.scrollHeight-innerHeight)))+')'}function schedule(){if(!frame)frame=requestAnimationFrame(update)}addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule,{passive:true});schedule();
const quotes=[...document.querySelectorAll('[data-quote]')],controls=document.querySelector('.quote-controls'),stage=document.querySelector('#quote-stage');let i=0,wanted=false,timer=null,visible=false,hover=false,focus=false;
function animate(el,frames,opts){if(!enabled||!el.animate||document.hidden)return;const a=el.animate(frames,opts);running.add(a);a.finished.catch(()=>{}).finally(()=>running.delete(a))}
function clear(){clearInterval(timer);timer=null}
function refresh(){clear();if(wanted&&enabled&&visible&&!hover&&!focus&&!document.hidden)timer=setInterval(()=>show(i+1),6500)}
function setAuto(v){wanted=v;if(controls){let b=controls.querySelector('[data-auto]');b.textContent=v?'Pausar':'Reproducir';b.setAttribute('aria-pressed',String(v));stage.setAttribute('aria-live',v?'off':'polite')}refresh()}
function show(n,manual=false){if(!quotes.length)return;if(manual)setAuto(false);i=(n+quotes.length)%quotes.length;quotes.forEach((q,j)=>{q.hidden=j!==i;q.setAttribute('aria-hidden',String(j!==i))});controls.querySelector('[data-count]').textContent=(i+1)+' / '+quotes.length;animate(quotes[i],[{opacity:.7,transform:'translateY(4px)'},{opacity:1,transform:'none'}],{duration:350,easing:'ease-out'})}
function sync(){root.classList.toggle('motion-off',!enabled);motion.textContent=en?(enabled?'Motion enabled':'Reduced motion'):(enabled?'Movimiento activo':'Movimiento reducido');motion.setAttribute('aria-pressed',String(enabled));motion.disabled=media.matches;if(controls)controls.querySelector('[data-auto]').disabled=!enabled;if(!enabled){for(const a of running)a.cancel();setAuto(false)}}
motion.addEventListener('click',()=>{if(media.matches)return;userOff=!userOff;try{localStorage.setItem(key,userOff?'1':'0')}catch{}enabled=!userOff;sync()});media.addEventListener('change',()=>{enabled=!userOff&&!media.matches;sync()});sync();
if(controls&&quotes.length){controls.hidden=false;show(0);setAuto(false);controls.querySelector('[data-prev]').addEventListener('click',()=>show(i-1,true));controls.querySelector('[data-next]').addEventListener('click',()=>show(i+1,true));controls.querySelector('[data-auto]').addEventListener('click',()=>setAuto(!wanted));const area=controls.parentElement;area.addEventListener('pointerenter',()=>{hover=true;refresh()});area.addEventListener('pointerleave',()=>{hover=false;refresh()});area.addEventListener('focusin',()=>{focus=true;refresh()});area.addEventListener('focusout',e=>{if(!area.contains(e.relatedTarget)){focus=false;refresh()}});if('IntersectionObserver'in window)new IntersectionObserver(es=>{visible=es[0].isIntersecting;refresh()},{threshold:.25}).observe(area);else visible=true;let x=0,y=0;stage.addEventListener('touchstart',e=>{x=e.changedTouches[0].clientX;y=e.changedTouches[0].clientY},{passive:true});stage.addEventListener('touchend',e=>{let dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(dy)*1.4)show(i+(dx<0?1:-1),true)},{passive:true})}
document.addEventListener('visibilitychange',()=>{if(document.hidden)for(const a of running)a.cancel();refresh()});
// Light motion integrates photography into the scene without delaying text or affecting layout.
if('IntersectionObserver'in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;io.unobserve(e.target);if(enabled&&!document.hidden){const im=e.target.querySelector('img');if(im)animate(im,[{transform:'scale(1.022)'},{transform:'scale(1)'}],{duration:1000,easing:'cubic-bezier(.22,.61,.36,1)'})}}),{threshold:.2});document.querySelectorAll('.scene:not(.scene-home) .scene-frame').forEach(el=>io.observe(el))}
// The contact wizard is entirely local; only the final explicit link opens WhatsApp.
const form=document.querySelector('#orientation-form');if(form){const steps=[...form.querySelectorAll('fieldset')],counter=form.querySelector('.step-count'),summary=form.querySelector('output'),send=form.querySelector('[data-send]'),phase=form.querySelector('.orientation-phase');let n=0;function step(j,move=true){n=j;steps.forEach((s,k)=>s.hidden=k!==j);counter.textContent='Paso '+(j+1)+' de '+steps.length;const legend=steps[j].querySelector('legend');if(phase)phase.textContent=legend.textContent;form.querySelectorAll('.orientation-track i').forEach((m,k)=>m.classList.toggle('is-reached',k<=j));if(move)legend.focus()}form.addEventListener('click',e=>{const next=e.target.closest('[data-next]'),back=e.target.closest('[data-back]');if(next){if(n===steps.length-2){const values=[...form.querySelectorAll('select')].map(s=>s.closest('label').firstChild.textContent.trim()+': '+s.value);const msg='Hola IBERFIT, me gustaría recibir orientación sobre entrenamiento.\n'+values.join('\n');summary.textContent=msg;send.href='https://wa.me/56944040032?text='+encodeURIComponent(msg)}step(Math.min(steps.length-1,n+1))}else if(back)step(Math.max(0,n-1))});form.addEventListener('submit',e=>e.preventDefault());step(0,false)}
})();
;(()=>{'use strict';
const root=document.documentElement, reduced=matchMedia('(prefers-reduced-motion: reduce)');
const noMotion=()=>reduced.matches||root.classList.contains('motion-off');
function animate(el,frames,options){if(!noMotion()&&typeof el.animate==='function')el.animate(frames,options)}
// Image follows the visitor's selected need. No fabricated outcome or customer story.
const contexts=[...document.querySelectorAll('details[data-photo]')],visual=document.querySelector('[data-context-photo] img');
if(visual&&contexts.length){
 let current=contexts[0].dataset.photo;
 for(const d of contexts)d.addEventListener('toggle',()=>{if(!d.open)return;contexts.forEach(other=>{if(other!==d&&other.open)other.open=false});const asset=d.dataset.photo;if(asset===current)return;current=asset;visual.alt=d.dataset.alt;visual.srcset='/assets/'+asset+'-768.webp 768w, /assets/'+asset+'-1536.webp 1536w';visual.src='/assets/'+asset+'-1536.webp';animate(visual,[{opacity:.45,transform:'scale(1.025)'},{opacity:1,transform:'none'}],{duration:450,easing:'ease-out'})})
}
// A real exploration control, accessible tab semantics, keyboard and optional touch swiping.
for(const box of document.querySelectorAll('[data-mode-explorer]')){
 const tabs=[...box.querySelectorAll('[data-mode]')],panels=[...box.querySelectorAll('[data-mode-panel]')],bar=box.querySelector('.mode-tabs');bar.setAttribute('role','tablist');let active=0;
 tabs.forEach((tab,i)=>{tab.setAttribute('role','tab');panels[i].setAttribute('role','tabpanel');panels[i].setAttribute('aria-labelledby',tab.id);tab.addEventListener('click',()=>select(i));tab.addEventListener('keydown',e=>{let n;if(e.key==='ArrowRight')n=(i+1)%tabs.length;else if(e.key==='ArrowLeft')n=(i+tabs.length-1)%tabs.length;else if(e.key==='Home')n=0;else if(e.key==='End')n=tabs.length-1;else return;e.preventDefault();select(n);tabs[n].focus()})});
 function select(index,motion=true){active=index;tabs.forEach((t,i)=>{t.setAttribute('aria-selected',String(i===index));t.tabIndex=i===index?0:-1;panels[i].hidden=i!==index});if(motion)animate(panels[index],[{opacity:.6,transform:'translateY(4px)'},{opacity:1,transform:'none'}],{duration:350,easing:'ease-out'})}
 select(0,false);let start=null;
 const stage=box.querySelector('.mode-stage');stage.addEventListener('touchstart',e=>{if(e.touches.length===1)start={x:e.touches[0].clientX,y:e.touches[0].clientY}},{passive:true});stage.addEventListener('touchend',e=>{if(!start)return;const dx=e.changedTouches[0].clientX-start.x,dy=e.changedTouches[0].clientY-start.y;start=null;if(Math.abs(dx)>65&&Math.abs(dx)>Math.abs(dy)*1.6)select((active+(dx<0?1:tabs.length-1))%tabs.length)},{passive:true});stage.addEventListener('touchcancel',()=>start=null,{passive:true});
}
// Scroll interaction without locking the page, no artificial loading or content reveal.
const hero=document.querySelector('.hero-signature'),first=document.querySelector('main>section'),guide=document.querySelector('.mobile-guide'),footer=document.querySelector('.site-footer'),closing=document.querySelector('.atelier-closing'),header=document.querySelector('.site-header');const mobile=matchMedia('(max-width:760px)');
let raf=0;
const links=[...document.querySelectorAll('#nav a[href^="#"]')].map(a=>({a,section:document.getElementById(a.getAttribute('href').slice(1))})).filter(x=>x.section);
function update(){raf=0;const head=header?.offsetHeight||75;
 if(hero){const y=hero.getBoundingClientRect();if(!noMotion()&&!mobile.matches&&y.bottom>0)hero.style.setProperty('--hero-drift',Math.min(24,Math.max(0,-y.top*.045))+'px');else hero.style.removeProperty('--hero-drift')}
 updateGuide();
 if(links.length){let best=null;for(const item of links){let r=item.section.getBoundingClientRect();if(r.top<=head+120&&r.bottom>head+20)best=item}links.forEach(x=>{x.a.classList.toggle('is-current',x===best);if(x===best)x.a.setAttribute('aria-current','location');else x.a.removeAttribute('aria-current')})}
}
function updateGuide(){if(!guide)return;const head=header?.offsetHeight||75;const past=first&&first.getBoundingClientRect().bottom<head,near=(closing||footer)?.getBoundingClientRect().top<innerHeight+110;const hidden=!(mobile.matches&&past&&!near);if(guide.hidden!==hidden)guide.hidden=hidden}
function schedule(){if(!raf)raf=requestAnimationFrame(update)};addEventListener('scroll',()=>{updateGuide();schedule()},{passive:true});addEventListener('resize',schedule,{passive:true});mobile.addEventListener('change',schedule);reduced.addEventListener('change',schedule);document.getElementById('motion-toggle')?.addEventListener('click',schedule);schedule();
})();

/* Signature · cinematic photographic sequence */
(()=>{
 const cover=document.querySelector('.cover12'), en=document.documentElement.lang==='en';
 const motion=()=>!matchMedia('(prefers-reduced-motion: reduce)').matches&&!document.documentElement.classList.contains('motion-off');
 const nav=document.querySelector('#nav'),menu=document.querySelector('.menu');
 function dismiss(){if(nav?.classList.contains('open'))menu.click()}
 document.addEventListener('pointerdown',e=>{if(!e.target.closest('.site-header'))dismiss()});
 document.addEventListener('focusin',e=>{if(!e.target.closest('.site-header'))dismiss()});
 if(cover){
  const tone=()=>document.body.classList.toggle('past12',scrollY>24);
  tone();addEventListener('scroll',tone,{passive:true});addEventListener('pageshow',tone);
  const strip=cover.querySelector('.scenes12'),buttons=[...strip.querySelectorAll('[data-scene]')],frame=cover.querySelector('figure'),status=strip.querySelector('span'),play=strip.querySelector('[data-scene-play]');
  const captions=en?['A man walking beneath the trees','Tying a shoe before training at home','A woman sprinting on a track']:['Un hombre camina por un sendero bajo los árboles','Una persona se ata las zapatillas en casa','Una mujer acelera en una pista de atletismo'];
  const delay=3000, reduce=matchMedia('(prefers-reduced-motion: reduce)');
  let index=0,nextIndex=0,ticket=0,timer=null,wanted=true,visible=false,fade=null,loading=false;
  let prepared=null;
  function loadScene(i){
   if(prepared?.index===i)return prepared.promise;
   const src='/assets/'+buttons[i].dataset.scene,img=new Image();
   img.alt=captions[i];img.setAttribute('aria-describedby','procedencia-visual');
   img.sizes='100vw';img.width=1536;img.height=1024;img.decoding='async';img.dataset.sceneIndex=String(i);
   img.fetchPriority='low';img.srcset=src+'-768.webp 768w, '+src+'-1536.webp 1536w';img.src=src+'-1536.webp';
   const promise=img.decode().then(()=>img);const entry={index:i,promise};prepared=entry;
   promise.catch(()=>{if(prepared===entry)prepared=null});
   return promise;
  }
  function clear(){clearTimeout(timer);timer=null}
  function settle(){if(fade){fade.cancel();fade=null}while(frame.children.length>1)frame.firstElementChild.remove()}
  function active(){return wanted&&motion()&&visible&&!document.hidden}
  function refresh(){
   clear();const on=wanted&&motion();
   play.disabled=!motion();play.setAttribute('aria-pressed',String(on));
   const label=en?(on?'Pause photographs':'Play photographs'):(on?'Pausar fotografías':'Reproducir fotografías');
   play.setAttribute('aria-label',label);play.title=label;
   status.setAttribute('aria-live',on?'off':'polite');
   if(active()&&!loading){
    const next=(nextIndex+1)%buttons.length;
    if(!navigator.connection?.saveData){
     const initial=frame.firstElementChild;
     if(index!==0 || (initial.complete&&initial.naturalWidth))loadScene(next).catch(()=>{});
     else initial.decode().then(()=>{if(active()&&!loading&&index===0&&next===(nextIndex+1)%buttons.length)loadScene(next).catch(()=>{})}).catch(()=>{});
    }
    timer=setTimeout(()=>display(next),delay);
   }
  }
  function pause(){wanted=false;refresh()}
  async function display(i,manual=false){
   if(manual)pause();
   clear();const version=++ticket;nextIndex=i;
   if(i===index){loading=false;status.textContent=buttons[i].getAttribute('aria-label');refresh();return}
   loading=true;let img;
   try{img=await loadScene(i)}catch{if(version===ticket){loading=false;if(manual)status.textContent=en?'Try again':'Vuelve a intentarlo';refresh()}return}
   if(version!==ticket)return;loading=false;
   if(!manual&&!active()){nextIndex=index;refresh();return}
   if(prepared?.index===i)prepared=null;
   settle();const previous=frame.lastElementChild;
   previous.alt='';previous.setAttribute('aria-hidden','true');
   frame.append(img);index=i;
   buttons.forEach((b,j)=>b.setAttribute('aria-pressed',String(j===i)));status.textContent=buttons[i].getAttribute('aria-label');
   if(motion()&&img.animate&&!document.hidden){
    const animation=img.animate([{opacity:0},{opacity:1}],{duration:650,easing:'cubic-bezier(.22,.61,.36,1)'});
    fade=animation;animation.finished.catch(()=>{}).finally(()=>{if(fade===animation){fade=null;previous.remove()}});
   }else previous.remove();
   refresh();
  }
  buttons.forEach((b,i)=>{b.onclick=()=>display(i,true);b.onkeydown=e=>{
   let n;if(e.key==='ArrowRight')n=(i+1)%buttons.length;else if(e.key==='ArrowLeft')n=(i+buttons.length-1)%buttons.length;else if(e.key==='Home')n=0;else if(e.key==='End')n=buttons.length-1;else return;
   e.preventDefault();buttons[n].focus();display(n,true)
  }});
  play.addEventListener('click',()=>{wanted=!wanted;refresh()});
  let start;cover.addEventListener('touchstart',e=>start=e.touches.length===1?e.touches[0]:null,{passive:true});
  cover.addEventListener('touchend',e=>{if(!start)return;const t=e.changedTouches[0],dx=t.clientX-start.clientX,dy=t.clientY-start.clientY;start=null;if(Math.abs(dx)>60&&Math.abs(dx)>2*Math.abs(dy))display((index+(dx<0?1:buttons.length-1))%buttons.length,true)},{passive:true});
  cover.addEventListener('touchcancel',()=>start=null,{passive:true});
  if('IntersectionObserver' in window)new IntersectionObserver(es=>{visible=es[0].isIntersecting;refresh()},{threshold:.25}).observe(cover);
  else visible=true;
  function motionChanged(){if(!motion())settle();refresh()}
  reduce.addEventListener('change',motionChanged);document.getElementById('motion-toggle')?.addEventListener('click',motionChanged);
  document.addEventListener('visibilitychange',()=>{if(document.hidden)settle();refresh()});
  addEventListener('pagehide',clear);addEventListener('pageshow',refresh);
  strip.hidden=false;refresh();
 }
 for(const group of document.querySelectorAll('.explore12')){
  const all=[...group.querySelectorAll('details')],app=group.closest('.app-grid');
  all.forEach((el,i)=>el.addEventListener('toggle',()=>{
   if(el.open){all.forEach(x=>{if(x!==el)x.open=false});if(app)app.dataset.focus=i}
   else if(app&&!all.some(x=>x.open))delete app.dataset.focus
  }));
 }
})();
