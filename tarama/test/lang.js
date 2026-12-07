const fs=require('fs');
require('./probe.js')(async p=>{
 await p.go('uz-ana');const routes=await p.evaluate(()=>ROUTES.map(x=>x[0]));
 const grab=async(l,r)=>p.evaluate(([l,r])=>{L=l;location.hash='#'+r;Object.keys(FZ).forEach(k=>delete FZ[k]);render();document.querySelectorAll('#pg .c.fz').forEach(c=>c.classList.remove('fzc'));document.querySelectorAll('#pg .fzsc').forEach(c=>c.classList.remove('fzsc'));
  const out=[];const w=document.createTreeWalker(document.querySelector('.app')||document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const s=n.nodeValue.trim();if(s.length<3)continue;const pe=n.parentElement;if(!pe||pe.closest('script,style,#lang,#rolSel,option'))continue;out.push(s)}
  document.querySelectorAll('.app [placeholder],.app [title],.app [aria-label]').forEach(e=>{for(const a of ['placeholder','title','aria-label']){const v=e.getAttribute(a);if(v&&v.length>2)out.push('@'+a+': '+v)}});
  document.querySelectorAll('#pg option').forEach(o=>{if(o.textContent.trim().length>2)out.push('@opt: '+o.textContent.trim())});
  return out},[l,r]);
 const res={};
 for(const r of routes){const tr=new Set(await grab('tr',r));for(const l of ['uz','ru','en']){const x=await grab(l,r);for(const s of x){if(!tr.has(s))continue; // aynı kalan metin
    const trch=/[ğşıçöüĞŞİÇÖÜâ]/.test(s);const hasCyr=/[а-яА-Я]/.test(s);const words=s.split(/\s+/).length;
    if(l==='ru'&&hasCyr)continue;if(/^[\d\s.,:%$\/+\-–—·×()→↔★●✓?!#@]+$/.test(s))continue;
    const k=s;(res[k]=res[k]||{n:0,r:new Set(),l:new Set(),trch,words});res[k].n++;res[k].r.add(r.slice(3));res[k].l.add(l)}}}
 const arr=Object.entries(res).map(([s,v])=>({s,n:v.n,r:[...v.r].slice(0,4).join(','),l:[...v.l].join(''),trch:v.trch,words:v.words}));
 fs.writeFileSync('lang.json',JSON.stringify(arr,null,0));
 console.log(arr.length);
},{});
