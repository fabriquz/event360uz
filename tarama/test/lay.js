// yerleşim denetimi: başlık–düğme çakışması, kutudan taşan metin, kardeş öğe çakışması
const F=process.argv[2]||'v34.html';process.argv[2]=F;const fs=require('fs');
const run=async(w,langs)=>{const out=[];await require('./probe.js')(async p=>{await p.go('uz-ana');const routes=await p.evaluate(()=>ROUTES.map(x=>x[0]));
 for(const l of langs)for(const r of routes){const res=await p.evaluate(([l,r])=>{L=l;location.hash='#'+r;Object.keys(FZ).forEach(k=>delete FZ[k]);render();document.querySelectorAll('#pg .c.fz').forEach(c=>c.classList.remove('fzc'));document.querySelectorAll('#pg .fzsc').forEach(c=>c.classList.remove('fzsc'));
   const o=[];const vis=e=>{const q=e.getBoundingClientRect();return q.width>0&&q.height>0};
   const tr=el=>{const rg=document.createRange();rg.selectNodeContents(el);return rg.getBoundingClientRect()};
   const X=(a,b)=>Math.min(a.right,b.right)-Math.max(a.left,b.left)>3&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>3;
   const clipped=el=>{let a=el.parentElement;while(a&&a.id!=='pg'){const cs=getComputedStyle(a);if(cs.overflowX!=='visible')return true;a=a.parentElement}return false};
   document.querySelectorAll('#pg .ch').forEach(ch=>{const d=ch.firstElementChild,rr=ch.querySelector(':scope>.r');if(!d||!rr||!vis(rr))return;const h=d.querySelector('h2,h3')||d;if(X(tr(h),rr.getBoundingClientRect()))o.push('CH-OVERLAP: '+h.innerText.slice(0,40)+' × '+rr.innerText.slice(0,30).replace(/\n/g,' '))});
   document.querySelectorAll('#pg .c.fz').forEach(c=>{const b=c.querySelector(':scope>.fzb');if(!b)return;const bq=b.getBoundingClientRect();c.querySelectorAll(':scope>.fzh *').forEach(e=>{if(e.children.length||!vis(e)||!e.innerText)return;const q=tr(e);if(X(q,bq))o.push('FZB-OVERLAP: '+e.innerText.slice(0,40))})});
   document.querySelectorAll('#pg .btn,#pg .pill,#pg .tag,#pg .kp b,#pg .kp,#pg h1,#pg h2,#pg h3,#pg td,#pg th,#pg .li,#pg .yr').forEach(e=>{if(!vis(e))return;const cs=getComputedStyle(e);
     if(e.scrollWidth>e.clientWidth+2&&cs.overflowX==='visible'&&!clipped(e)&&cs.display!=='inline')o.push('SPILL: '+e.tagName+'.'+e.className+' '+e.innerText.slice(0,40).replace(/\n/g,' ')+' ('+e.scrollWidth+'>'+e.clientWidth+')')});
   // .li içinde çocuklar çakışıyor mu
   document.querySelectorAll('#pg .li,#pg .yr').forEach(li=>{const ks=[...li.children].filter(vis);for(let i=0;i<ks.length;i++)for(let j=i+1;j<ks.length;j++){const a0=tr(ks[i]),e0=ks[i].getBoundingClientRect(),a={left:Math.max(a0.left,e0.left),right:Math.min(a0.right,e0.right),top:Math.max(a0.top,e0.top),bottom:Math.min(a0.bottom,e0.bottom)},b=ks[j].getBoundingClientRect();if(X(a,b)){o.push('ROW-OVERLAP: '+li.innerText.slice(0,50).replace(/\n/g,' '));return}}});
   return [...new Set(o)]},[l,r]);
  res.forEach(x=>out.push(w+' '+l+' '+r+' '+x))}},{w,h:900});return out};
(async()=>{let all=[];all=all.concat(await run(1440,['tr','ru','en','uz']));all=all.concat(await run(1100,['tr','ru']));all=all.concat(await run(390,['tr','ru']));
 fs.writeFileSync('lay.txt',all.join('\n'));const g={};all.forEach(x=>{const [w,l,r,...rest]=x.split(' ');const k=r+' '+rest.join(' ');(g[k]=g[k]||[]).push(w+l)});
 console.log(all.length,Object.keys(g).length);Object.entries(g).forEach(([k,v])=>console.log(k.slice(0,150),' ['+v.join(',')+']'))})();
