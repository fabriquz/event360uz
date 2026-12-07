// giriş alanlarına uç değerler: boş, negatif, çok büyük, harf, 0
const F=process.argv[2]||'v34.html';process.argv[2]=F;
let NN=0,IMG=0;const FILE0='file://'+require('path').resolve(F);
require('./probe.js')(async p=>{p.on('requestfailed',q=>{if(/\/x$/.test(q.url()))IMG++});
 await p.go('uz-ana');const routes=await p.evaluate(()=>ROUTES.map(x=>x[0]));const out=[];
 for(const r of routes){await p.go(r);
  const n=await p.evaluate(()=>{Object.keys(FZ).forEach(k=>delete FZ[k]);return document.querySelectorAll('#pg input:not([type=checkbox]):not([type=radio]):not([type=file]):not([type=color]),#pg textarea').length});
  for(let i=0;i<n;i++)for(const v of ['','-5','999999999','abc','0','<img src=x onerror=window.__xss=1>','1,5']){
   await p.goto(FILE0+'?n='+(NN++)+'#'+r);await p.evaluate(r=>{location.hash='#'+r;render()},r);
   const res=await p.evaluate(async([i,v])=>{const el=document.querySelectorAll('#pg input:not([type=checkbox]):not([type=radio]):not([type=file]):not([type=color]),#pg textarea')[i];if(!el)return null;
     const sig=(el.type||'')+'|'+Object.entries(el.dataset).map(([k,x])=>k+'='+x).join(',')+'|'+(el.id||el.placeholder||el.getAttribute('aria-label')||'');
     if((el.type==='date'||el.type==='time')&&v!=='')return null;if(el.type==='number'&&/[a-z<]/.test(v))return null;if(el.type==='range')return null;
     try{el.focus();el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));el.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true}));el.blur()}catch(e){return {sig,thr:e.message}}
     await new Promise(r=>setTimeout(r,60));
     // aynı kart/satırdaki "ekle/kaydet" düğmesine bas
     let btn=null;const host=el.closest('tr,.c,.modal,form,.li');if(host)btn=[...host.querySelectorAll('button')].find(b=>/ekle|kaydet|kayda|gönder|uygula|\+/i.test(b.innerText)&&!b.disabled);
     let bt='';if(btn&&document.body.contains(btn)){bt=btn.innerText.trim().slice(0,20);try{btn.click()}catch(e){return {sig,thr:e.message}}await new Promise(r=>setTimeout(r,60))}
     const tx=document.body.innerText;const bad=[...tx.matchAll(/.{0,30}(undefined|NaN|\[object|\bnull\b|Infinity|\$\s?-\d|-\$|%-\d|-\d+ ?(kişi|oda|firma)|999\.999\.999).{0,30}/g)].map(m=>m[0].replace(/\n/g,'⏎')).slice(0,2);
     return {sig,bt,bad,xss:!!window.__xss||!!document.querySelector('#pg img[src="x"]')}},[i,v]);
   if(res&&(res.thr||res.xss||res.bad&&res.bad.length))out.push(r+' ['+res.sig+'] v="'+v.slice(0,12)+'" btn="'+(res.bt||'')+'" → '+(res.thr||'')+(res.xss?' XSS':'')+' '+(res.bad||[]).join(' // '))}}
 console.log(out.length,'img istekleri',IMG);const g={};out.forEach(x=>{const k=x.replace(/v=".*?"/,'');(g[k]=g[k]||[]).push((x.match(/v="(.*?)"/)||[])[1])});Object.entries(g).forEach(([k,v])=>console.log(k.slice(0,330),' {'+v.join('|')+'}'));
});
