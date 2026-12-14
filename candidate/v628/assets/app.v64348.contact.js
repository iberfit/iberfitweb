document.addEventListener("DOMContentLoaded",()=>{"use strict";const r=(document.documentElement.lang||"").toLowerCase().startsWith("en"),o=(e,t={})=>{try{typeof window.iberfitTrack=="function"&&window.iberfitTrack(e,t)}catch{}},d=e=>String(e||"").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[^a-z0-9\s-]/g,"").trim().slice(0,50),s=e=>{const t=d(e);return t?["las condes","vitacura","providencia","lo barnechea","nunoa","la reina","penalolen"].some(v=>t.includes(v))?"in_person_service_area":t.includes("fuera de chile")||t.includes("outside chile")?"international":"outside_primary_area":"not_selected"},i=document.querySelector("[data-menu-toggle]"),l=document.querySelector("[data-navlinks]"),h=r?{menu:"Menu",close:"Close"}:{menu:"Men\xFA",close:"Cerrar"},y=()=>{!l||!i||(l.classList.remove("open"),i.setAttribute("aria-expanded","false"),i.textContent=h.menu)};i&&l&&(i.textContent=h.menu,i.addEventListener("click",()=>{const e=l.classList.toggle("open");i.setAttribute("aria-expanded",String(e)),i.textContent=e?h.close:h.menu,o(e?"mobile_menu_open":"mobile_menu_close")}),l.querySelectorAll("a").forEach(e=>e.addEventListener("click",y)),document.addEventListener("click",e=>{l.classList.contains("open")&&!l.contains(e.target)&&!i.contains(e.target)&&y()}),document.addEventListener("keydown",e=>{e.key==="Escape"&&y()}));const b=document.querySelector(".site-header");if(b){const e=()=>b.classList.toggle("scrolled",window.scrollY>20);addEventListener("scroll",e,{passive:!0}),e()}const c=document.querySelectorAll(".reveal");if("IntersectionObserver"in window){const e=new IntersectionObserver(t=>{t.forEach(n=>{n.isIntersecting&&(n.target.classList.add("visible"),e.unobserve(n.target))})},{threshold:.1,rootMargin:"0px 0px -30px 0px"});c.forEach(t=>e.observe(t))}else c.forEach(e=>e.classList.add("visible"));document.querySelectorAll("[data-track]").forEach(e=>{e.addEventListener("click",()=>o(e.dataset.track,{cta_position:e.dataset.ctaPosition||"not_set",destination_type:(()=>{const t=e.getAttribute("href")||"";return t.includes("wa.me")?"whatsapp":/^https?:/i.test(t)&&!t.includes(location.hostname)?"external":"internal"})()}))}),document.querySelectorAll("a[href]").forEach(e=>{const t=e.getAttribute("href")||"";t.startsWith("#")&&t.length>1&&e.addEventListener("click",()=>o("anchor_navigation",{target:d(t.slice(1))})),t.includes("wa.me")&&(e.target="_blank",e.rel="noopener noreferrer",e.addEventListener("click",()=>o("whatsapp_click",{page_group:document.body.dataset.page||"general",cta_position:e.dataset.ctaPosition||e.closest("section")?.id||"content"})))});const a=document.querySelector("[data-orientador-form]");if(a){const e=Array.from(a.querySelectorAll("[data-step]")),t=Array.from(document.querySelectorAll("[data-progress-dot]")),n=a.querySelector("[data-orientador-result]"),v=a.querySelector("[data-orientador-whatsapp]");let u=0,L=!1,A=!1;const f=m=>a.elements[m]?.value?.trim()||"",S=()=>({selected_format:d(f("modalidad")||"not_selected"),coverage_scope:s(f("zona"))}),k=m=>{u=Math.max(0,Math.min(m,e.length-1)),e.forEach((p,g)=>p.classList.toggle("active",g===u)),n&&(n.hidden=!0,n.classList.remove("active")),t.forEach((p,g)=>p.classList.toggle("active",g<=u)),e[u]?.querySelector(".choice-chip.is-active,.choice-chip,select:not(.is-enhanced),button")?.focus({preventScroll:!0}),o("format_guide_step_view",{step:u+1})},q=()=>{const m=r?[["Main goal",f("objetivo")],["Training background",f("experiencia")],["Format considered",f("modalidad")],["Location",f("zona")],["General availability",f("disponibilidad")],["Training environment",f("material")]]:[["Objetivo principal",f("objetivo")],["Experiencia",f("experiencia")],["Modalidad considerada",f("modalidad")],["Ubicaci\xF3n",f("zona")],["Disponibilidad general",f("disponibilidad")],["Entorno de entrenamiento",f("material")]];return[r?"Hello IBERFIT, I completed the guide and would like to know which training option might fit me best.":"Hola IBERFIT, complet\xE9 el orientador y quiero saber qu\xE9 opci\xF3n de entrenamiento puede encajar mejor conmigo.",...m.filter(([,g])=>g).map(([g,w])=>`${g}: ${w}`)].join(`
`)};a.addEventListener("click",m=>{const p=m.target.closest("[data-next-step]"),g=m.target.closest("[data-prev-step]");if(p){if(L||(L=!0,o("format_guide_start")),u===0&&!f("objetivo")){a.elements.objetivo?.nextElementSibling?.querySelector("button")?.focus(),o("format_guide_validation",{field:"goal"});return}o("format_guide_step_complete",{step:u+1}),k(u+1)}g&&k(u-1)}),a.addEventListener("submit",m=>{m.preventDefault();if(!f("objetivo")){k(0);a.elements.objetivo?.nextElementSibling?.querySelector("button")?.focus();return}if(u<e.length-1){k(u+1);return}A=!0,e.forEach(p=>p.classList.remove("active")),n&&(n.hidden=!1,n.classList.add("active"),n.focus()),t.forEach(p=>p.classList.add("active")),v&&(v.href=`https://wa.me/56944040032?text=${encodeURIComponent(q())}`),o("format_guide_complete",S())}),v?.addEventListener("click",()=>o("format_guide_whatsapp_open",S()));const x=()=>{L&&!A&&(o("format_guide_abandon",{step:u+1}),L=!1)};document.addEventListener("visibilitychange",()=>{document.visibilityState==="hidden"&&x()}),addEventListener("pagehide",x),a.querySelectorAll("select").forEach(m=>{const p=document.createElement("div");p.className="choice-grid",p.setAttribute("role","group");const g=a.querySelector(`label[for="${m.id}"]`);g&&p.setAttribute("aria-label",g.textContent.trim()),Array.from(m.options).forEach(w=>{if(!w.value)return;const E=document.createElement("button");E.type="button",E.className="choice-chip",E.textContent=w.textContent,E.dataset.value=w.value,E.addEventListener("click",()=>{m.value=E.dataset.value,m.dispatchEvent(new Event("change",{bubbles:!0})),p.querySelectorAll(".choice-chip").forEach(_=>_.classList.toggle("is-active",_===E)),o("format_guide_choice",{field:d(m.name||m.id)})}),p.appendChild(E)}),m.classList.add("is-enhanced"),m.insertAdjacentElement("afterend",p)})}if(b&&!document.querySelector(".device-dock")){const e=!!document.querySelector("#orientador"),t=r?{nav:"IBERFIT mobile navigation",home:"Home",iri:"IRI",guide:"Guide",contact:"Contact"}:{nav:"Navegaci\xF3n m\xF3vil IBERFIT",home:"Inicio",iri:"IRI",guide:"Orientador",contact:"Contacto"},n=e?"#orientador":r?"/en/contact/#orientador":"/contacto/#orientador",v=r?"/en/contact/":"/contacto/",u=document.createElement("nav");u.className="device-dock",u.setAttribute("aria-label",t.nav),u.innerHTML=`
      <a href="${r?"/en/":"/"}" data-dock="home"><strong aria-hidden="true">\u2302</strong><span>${t.home}</span></a>
      <a href="${r?"/en/iri-assessment/":"/diagnostico-iri/"}" data-dock="iri"><strong>IRI</strong><span>${t.iri}</span></a>
      <a class="is-primary" href="${n}" data-dock="guide"><img src="/assets/iberfit-isotipo-oficial.png" width="22" height="25" alt="" aria-hidden="true"><span>${t.guide}</span></a>
      <a href="${v}" data-dock="contact"><strong aria-hidden="true">\u2197</strong><span>${t.contact}</span></a>`,document.body.appendChild(u),u.addEventListener("click",L=>{const A=L.target.closest("a");A&&o("mobile_dock_click",{destination:A.dataset.dock||"unknown"})})}}),document.addEventListener("DOMContentLoaded",()=>{const r=document.querySelector("[data-orientador-form]");if(!r)return;const o=(document.documentElement.lang||"").toLowerCase().startsWith("en"),d=r.querySelector("[data-orientador-status]"),s=Array.from(r.querySelectorAll("[data-step]")),i=r.querySelector("[data-orientador-result]"),l=o?{step:"Step",of:"of",choose:"Choose a main goal to continue.",ready:"Your initial guidance is ready. Review it before opening WhatsApp."}:{step:"Paso",of:"de",choose:"Selecciona un objetivo principal para continuar.",ready:"Tu orientaci\xF3n inicial est\xE1 preparada. Rev\xEDsala antes de abrir WhatsApp."},h=c=>{d&&(d.textContent=c)},y=()=>{let c=0;s.forEach((e,t)=>{const n=e.classList.contains("active");e.setAttribute("aria-hidden",String(!n)),n&&(c=t)});const a=s[c];if(a?.classList.contains("active")){const e=a.querySelector("h3")?.textContent?.trim()||"";h(`${l.step} ${c+1} ${l.of} ${s.length}: ${e}`)}},b=new MutationObserver(y);s.forEach(c=>b.observe(c,{attributes:!0,attributeFilter:["class"]})),i&&(i.setAttribute("role","region"),i.setAttribute("aria-live","polite"),new MutationObserver(()=>{i.hidden||h(l.ready)}).observe(i,{attributes:!0,attributeFilter:["hidden","class"]})),r.addEventListener("click",c=>{c.target.closest("[data-next-step]")&&setTimeout(()=>{s[0]?.classList.contains("active")&&!r.elements.objetivo?.value&&h(l.choose)},0)}),r.querySelectorAll("select").forEach(c=>{const a=c.nextElementSibling;if(!a?.classList.contains("choice-grid"))return;const e=Array.from(a.querySelectorAll(".choice-chip")),t=()=>e.forEach(n=>n.setAttribute("aria-pressed",String(n.dataset.value===c.value)));e.forEach(n=>n.setAttribute("aria-pressed","false")),c.addEventListener("change",t),t()}),y()}),document.addEventListener("DOMContentLoaded",()=>{const r=document.querySelector(".device-dock");if(!r)return;const o=document.querySelector(".hero,.page-hero");let d=!1;const s=()=>{const l=o?Math.min(140,Math.max(72,o.offsetHeight*.18)):80;r.classList.toggle("is-visible",window.scrollY>l),d=!1},i=()=>{d||(d=!0,requestAnimationFrame(s))};s(),addEventListener("scroll",i,{passive:!0}),addEventListener("resize",i,{passive:!0})}),document.addEventListener("DOMContentLoaded",()=>{const r=matchMedia("(prefers-reduced-motion: reduce)"),o=matchMedia("(hover:hover) and (pointer:fine) and (min-width:1024px)"),d=matchMedia("(max-width:640px)"),s=Array.from(document.querySelectorAll(".photo-story-media,.report-preview-v2,.client-review,.review-proof-card,.alternative-note,.price-panel,.contact-option")),i=()=>{const a=o.matches&&!r.matches;document.documentElement.classList.toggle("motion-rich",a),s.forEach(e=>e.classList.toggle("premium-surface",a))},l=(a,e)=>{a.addEventListener?a.addEventListener("change",e):a.addListener(e)};i(),l(o,i),l(r,i);const h=()=>s.forEach(a=>{let e=0;a.addEventListener("pointermove",t=>{!o.matches||r.matches||(e&&cancelAnimationFrame(e),e=requestAnimationFrame(()=>{const n=a.getBoundingClientRect();if(!n.width||!n.height)return;const v=Math.max(0,Math.min(1,(t.clientX-n.left)/n.width)),u=Math.max(0,Math.min(1,(t.clientY-n.top)/n.height));a.style.setProperty("--mx",v*100+"%"),a.style.setProperty("--my",u*100+"%"),a.style.setProperty("--rx",(.5-u)*1.15+"deg"),a.style.setProperty("--ry",(v-.5)*1.35+"deg")}))},{passive:!0}),a.addEventListener("pointerleave",()=>{e&&cancelAnimationFrame(e),a.style.setProperty("--mx","50%"),a.style.setProperty("--my","50%"),a.style.setProperty("--rx","0deg"),a.style.setProperty("--ry","0deg")},{passive:!0})});"requestIdleCallback"in window?requestIdleCallback(h,{timeout:1500}):setTimeout(h,600);const y=Array.from(document.querySelectorAll(".system-rail,.method-cycle")),b=(document.documentElement.lang||"").toLowerCase().startsWith("en"),c=()=>y.forEach(a=>{a.classList.toggle("premium-rail",d.matches),d.matches?(a.tabIndex=0,a.dataset.premiumLabel||(a.dataset.premiumLabel="1",a.setAttribute("aria-label",b?"Training process steps. Swipe horizontally.":"Etapas del proceso. Desliza horizontalmente."))):(a.removeAttribute("tabindex"),a.dataset.premiumLabel&&(a.removeAttribute("aria-label"),delete a.dataset.premiumLabel))});c(),l(d,c)}),document.addEventListener("DOMContentLoaded",()=>{const r=document.querySelector(".device-dock");if(!r)return;const o=(document.body.dataset.page||"").trim(),d={home:"home",iri:"iri",contact:"contact"}[o]||"";r.querySelectorAll("[data-dock]").forEach(s=>{d&&s.dataset.dock===d?s.setAttribute("aria-current","page"):s.removeAttribute("aria-current")})});

// Keep the guide editable and show exactly what will be handed to WhatsApp.
document.addEventListener('DOMContentLoaded', () => {
  const form = document.querySelector('[data-orientador-form]');
  if (!form) return;
  const english = document.documentElement.lang.startsWith('en');
  const result = form.querySelector('[data-orientador-result]');
  const status = form.querySelector('[data-orientador-status]');
  const steps = [...form.querySelectorAll('[data-step]')];
  const summary = document.createElement('dl');
  summary.className = 'orientador-summary';
  const edit = document.createElement('button');
  edit.type = 'button'; edit.className = 'btn btn-secondary orientador-edit';
  edit.textContent = english ? 'Edit my answers' : 'Editar mis respuestas';
  result.querySelector('a').before(summary, edit);
  status?.classList.remove('sr-only');
  const focusChoice = step => {
    const select = step.querySelector('select');
    const grid = select?.nextElementSibling;
    if (grid && getComputedStyle(grid).display !== 'none') (grid.querySelector('.is-active') || grid.querySelector('button'))?.focus({preventScroll:true});
    else select?.focus({preventScroll:true});
  };
  form.querySelectorAll('select').forEach(select => {
    const sync = () => select.nextElementSibling?.querySelectorAll('.choice-chip').forEach(button => {
      const active = button.dataset.value === select.value;
      button.classList.toggle('is-active', active);
      button.setAttribute('aria-pressed', String(active));
    });
    select.addEventListener('change', sync); sync();
  });
  form.addEventListener('click', event => {
    if (event.target.closest('[data-next-step],[data-prev-step]')) {
      const step = steps.find(el => el.classList.contains('active'));
      if (step) focusChoice(step);
      const invalid = step === steps[0] && !form.elements.objetivo.value;
      status?.classList.toggle('is-error', invalid);
    }
  });
  form.elements.objetivo.addEventListener('change', () => status?.classList.remove('is-error'));
  form.addEventListener('submit', () => {
    if (result.hidden) return;
    summary.replaceChildren();
    form.querySelectorAll('select').forEach(select => {
      if (!select.value) return;
      const row = document.createElement('div');
      const label = document.createElement('dt');
      label.textContent = form.querySelector(`label[for="${select.id}"]`)?.textContent || select.name;
      const value = document.createElement('dd');
      value.textContent = select.selectedOptions[0].textContent;
      row.append(label, value); summary.append(row);
    });
  });
  edit.addEventListener('click', () => {
    // Use the original step controller so its index and analytics stay coherent.
    const previous = steps[steps.length - 1].querySelector('[data-prev-step]');
    previous?.click();
    steps[1]?.querySelector('[data-prev-step]')?.click();
    focusChoice(steps[0]);
  });
});

 // The guide is local-only. Keep direct contact available until enhancement is complete.
document.addEventListener('DOMContentLoaded', () => {
  const form = document.querySelector('[data-orientador-form]');
  if (!form) return;
  const selects = [...form.querySelectorAll('select')];
  if (selects.length !== 6 || selects.some(s => !s.classList.contains('is-enhanced')) || !form.querySelector('.orientador-summary')) return;
  form.hidden = false;
  const fallback = document.querySelector('[data-orientador-fallback]');
  if (fallback) fallback.hidden = true;
});
