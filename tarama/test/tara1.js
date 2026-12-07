// Aşama 1: her ekran × 4 dil × 8 rol çizimi; konsol hatası, undefined/NaN, taşma
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const FILE='file://'+path.resolve(process.argv[2]||'v34.html');
const H='ff11264c0acff254f46697d79d27394328b521d649acc85fb719c610a8859c13';
(async()=>{
 const b=await chromium.launch();const out=[];
 for(const W of [1440,390]){
  const ctx=await b.newContext({viewport:{width:W,height:900}});
  await ctx.addInitScript(h=>{try{localStorage.setItem('e360uz-g',h)}catch(e){};window.print=()=>{};window.open=()=>null;window.alert=()=>{};window.confirm=()=>true;window.prompt=()=>''},H);
  const p=await ctx.newPage();let errs=[];
  p.on('pageerror',e=>errs.push('PE '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push('CE '+m.text())});
  await p.goto(FILE);
  const routes=await p.evaluate(()=>ROUTES.map(x=>x[0]));const roles=await p.evaluate(()=>Object.keys(RK));
  for(const l of ['tr','uz','ru','en'])for(const role of (W===1440?roles:['yon']))for(const r of routes){
   errs=[];
   const res=await p.evaluate(([l,role,r])=>{L=l;ROLE=role;location.hash='#'+r;try{render()}catch(e){return {thrown:e.message+' '+(e.stack||'').split('\n')[1]}}
    const pg=document.getElementById('pg');const tx=pg.innerText;const bad=[];
    for(const m of tx.matchAll(/.{0,40}(undefined|NaN|\[object|\bnull\b|Infinity).{0,40}/g))bad.push(m[0].replace(/\n/g,'⏎'));
    const de=document.documentElement;const ov=de.scrollWidth-de.clientWidth;
    let ovEl=[];if(ov>1){document.querySelectorAll('#pg *').forEach(el=>{const q=el.getBoundingClientRect();if(q.right>de.clientWidth+1&&q.width>0){let a=el,clip=false;while(a&&a!==document.body){const cs=getComputedStyle(a);if(a!==el&&(cs.overflowX==='auto'||cs.overflowX==='hidden'||cs.overflowX==='scroll')){clip=true;break}a=a.parentElement}if(!clip)ovEl.push(el.tagName+'.'+el.className+':'+Math.round(q.right))}})}
    return {bad,ov,ovEl:ovEl.slice(0,4),len:tx.length,locked:!canR(ROLE,r)}
   },[l,role,r]);
   await p.waitForTimeout(40);
   if(res.thrown||res.bad&&res.bad.length||errs.length||res.ov>1||(!res.locked&&res.len<80))out.push({W,l,role,r,...res,errs:[...new Set(errs)]});
  }
  await ctx.close();
 }
 fs.writeFileSync('tara1.json',JSON.stringify(out,null,1));console.log(out.length,'bulgu');
 const g={};out.forEach(o=>{const k=o.r+' | '+(o.thrown||'')+(o.errs||[]).join(';')+' | '+(o.bad||[]).slice(0,2).join(' // ')+' | ov'+(o.ov>1?o.ov+':'+o.ovEl.join(','):'');(g[k]=g[k]||[]).push(o.W+o.l+'/'+o.role)});
 Object.entries(g).forEach(([k,v])=>console.log(k,'\n   ->',v.length,v.slice(0,6).join(' ')));
 await b.close();
})();
