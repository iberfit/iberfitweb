(()=>{
  "use strict";
  const root=document.documentElement;
  const sample="Entrenamiento, evaluación, evolución: áéíóúñü ¿? 0123456789";
  const faces=["400 36px Newsreader","italic 400 36px Newsreader","400 16px \"Instrument Sans\"","600 16px \"Instrument Sans\"","700 16px \"Instrument Sans\""];
  const labels={loading:"Comprobando fuentes…",ready:"Newsreader + Instrument Sans cargadas",fallback:"Fuentes de respaldo",timeout:"Fuentes de respaldo (carga lenta)"};
  let done=false,link,timer;
  function updateNote(){const lab=document.querySelector(".lab-note");if(lab)lab.textContent="Imágenes provisionales · "+labels[root.dataset.fontStatus];}
  function state(key){root.dataset.fontStatus=key;updateNote();}
  function finish(key){if(done)return;done=true;clearTimeout(timer);if(key!=="ready")link?.remove();state(key);}
  document.addEventListener("DOMContentLoaded",updateNote,{once:true});
  if(!document.fonts||navigator.connection?.saveData){finish("fallback");return;}
  const remaining=2200-performance.now();
  if(remaining<=0){finish("timeout");return;}
  state("loading");
  link=document.createElement("link");link.rel="stylesheet";link.referrerPolicy="no-referrer";
  link.href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400..700&family=Newsreader:ital,opsz,wght@0,6..72,400..700;1,6..72,400..700&display=swap";
  timer=setTimeout(()=>finish("timeout"),remaining);
  link.onload=async()=>{try{const result=await Promise.all(faces.map(face=>document.fonts.load(face,sample)));const valid=result.every(group=>group.length>0&&group.every(face=>face.status==="loaded"));finish(valid&&performance.now()<2200?"ready":valid?"timeout":"fallback");}catch{finish("fallback");}};
  link.onerror=()=>finish("fallback");document.head.append(link);
})();
