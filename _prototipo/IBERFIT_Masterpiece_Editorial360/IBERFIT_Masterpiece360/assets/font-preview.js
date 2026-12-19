(()=>{
  "use strict";
  const lab=document.querySelector(".lab-note"), root=document.documentElement;
  const link=document.createElement("link");
  link.rel="stylesheet";
  link.referrerPolicy="no-referrer";
  link.href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400..700&family=Newsreader:ital,opsz,wght@0,6..72,400..700;1,6..72,400..700&display=swap";
  const sample="Entrenamiento, evaluación, evolución: áéíóúñü ¿?";
  const faces=["400 36px Newsreader","italic 400 36px Newsreader","400 16px \"Instrument Sans\"","600 16px \"Instrument Sans\""];
  const labels={loading:"Comprobando fuentes…",ready:"Newsreader + Instrument Sans cargadas",fallback:"Fuentes de respaldo",timeout:"Fuentes no verificadas (tiempo de espera)"};
  function state(key){root.dataset.fontStatus=key;if(lab)lab.textContent="Imágenes provisionales · "+labels[key];}
  let done=false;
  function finish(key){if(done)return;done=true;clearTimeout(timer);state(key);}
  state("loading");
  const timer=setTimeout(()=>finish("timeout"),8000);
  link.onload=async()=>{
    try{
      if(!document.fonts){finish("fallback");return;}
      const results=await Promise.all(faces.map(face=>document.fonts.load(face,sample)));
      const ok=results.every(group=>group.length>0&&group.every(face=>face.status==="loaded"));
      finish(ok?"ready":"fallback");
    }catch{finish("fallback");}
  };
  link.onerror=()=>finish("fallback");
  document.head.append(link);
})();
