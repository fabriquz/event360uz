// Aşama 2: her ekranda her tıklanabilir öğeye bas (taze sayfa), sonra yeni çıkan öğelere bas; hata / undefined / etkisiz buton
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const FILE='file://'+path.resolve(process.argv[2]||'v34.html');const LNG=process.argv[3]||'tr';const ONLY=process.argv[4];
const H='ff11264c0acff254f46697d79d27394328b521d649acc85fb719c610a8859c13';
const SEL='#pg button, #pg a[href^="#"], #pg [data-ev],#pg [data-cc],#pg [data-hs],#pg [data-mt],#pg [data-rs],#pg [data-us],#pg [data-gv],#pg [data-bs],#pg [data-ms],#pg [data-tgf],#pg [data-bli], #pg select, #pg input, #pg textarea, #pg summary, #pg [onclick]';
const init=([h,l])=>{try{localStorage.setItem('e360uz-g',h);localStorage.setItem('e360uz-l',l)}catch(e){};window.print=()=>{window.__fx=1};window.open=()=>{window.__fx=1;return null};window.alert=()=>{window.__fx=1};window.confirm=()=>true;window.prompt=()=>'';const o=URL.createObjectURL;URL.createObjectURL=function(){window.__fx=1;return o.apply(URL,arguments)};try{navigator.clipboard.writeText=()=>{window.__fx=1;return Promise.resolve()}}catch(e){}};
const inPage={
 list:(SEL)=>{const sig=el=>{const d=Object.entries(el.dataset||{}).map(([k,v])=>k+'='+String(v).slice(0,20)).join(',');return el.tagName+'|'+(el.type||'')+'|'+d+'|'+(el.getAttribute('href')||'')+'|'+(el.innerText||el.value||el.placeholder||'').trim().slice(0,30).replace(/\n/g,' ')+'|'+(el.id||'')};return [...document.querySelectorAll(SEL)].map(sig)},
 act:([SEL,i,sigWanted])=>{const sig=el=>{const d=Object.entries(el.dataset||{}).map(([k,v])=>k+'='+String(v).slice(0,20)).join(',');return el.tagName+'|'+(el.type||'')+'|'+d+'|'+(el.getAttribute('href')||'')+'|'+(el.innerText||el.value||el.placeholder||'').trim().slice(0,30).replace(/\n/g,' ')+'|'+(el.id||'')};
  const els=[...document.querySelectorAll(SEL)];let el=sigWanted?els.find(e=>sig(e)===sigWanted):els[i];if(!el)return {gone:1};
  window.__fx=0;window.__h0=document.body.innerHTML.length+'|'+location.hash+'|'+document.body.innerText.length+'|'+document.querySelectorAll('.on,.sel,[open],:checked').length+'|'+window.scrollY;
  window.__b0=document.body.innerHTML;
  try{
   if(el.tagName==='SELECT'){const o=[...el.options];const n=o.findIndex((x,j)=>j!==el.selectedIndex&&!x.disabled);if(n<0)return {skip:1};el.selectedIndex=n;el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}))}
   else if(el.tagName==='INPUT'&&['checkbox','radio'].includes(el.type)){el.click()}
   else if(el.tagName==='INPUT'&&el.type==='file'){return {skip:1}}
   else if(el.tagName==='INPUT'||el.tagName==='TEXTAREA'){const v=el.type==='number'||el.type==='range'?String((+el.value||0)+1):el.type==='date'?'2027-05-12':el.type==='time'?'10:30':el.type==='color'?'#123456':'Test 12';el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));el.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true}));el.dispatchEvent(new KeyboardEvent('keyup',{key:'Enter',bubbles:true}))}
   else if(el.click)el.click();else el.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true}));
  }catch(e){return {thrown:e.message}}
  return {sig:sig(el),vis:!!(el.offsetWidth||el.offsetHeight)}},
 check:()=>{const tx=document.body.innerText;const bad=[];for(const m of tx.matchAll(/.{0,40}(undefined|NaN|\[object|\bnull\b|Infinity).{0,40}/g))bad.push(m[0].replace(/\n/g,'⏎'));
  const h1=document.body.innerHTML.length+'|'+location.hash+'|'+document.body.innerText.length+'|'+document.querySelectorAll('.on,.sel,[open],:checked').length+'|'+window.scrollY;
  const de=document.documentElement;
  return {bad:bad.slice(0,3),noop:h1===window.__h0&&document.body.innerHTML===window.__b0&&!window.__fx,ov:de.scrollWidth-de.clientWidth,empty:document.getElementById('pg').innerText.trim().length<60||!!document.querySelector('#pg .verr'),etb:[...document.querySelectorAll('#pg tbody')].filter(b=>!b.children.length&&b.offsetParent).map(b=>(b.closest('.c')?b.closest('.c').querySelector('h2,h3').innerText:'?')+'::'+b.parentElement.innerText.slice(0,80)).join(' ## ')}}
};
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:1440,height:900},acceptDownloads:true});await ctx.addInitScript(init,[H,LNG]);
 const p0=await ctx.newPage();await p0.goto(FILE);
 let routes=await p0.evaluate(()=>ROUTES.map(x=>x[0]));if(ONLY)routes=routes.filter(r=>ONLY.split(',').includes(r));
 const jobs=[];for(const r of routes){await p0.goto(FILE+'#'+r);await p0.evaluate(r=>{location.hash='#'+r;render()},r);const base=await p0.evaluate(inPage.list,SEL);base.forEach((s,i)=>jobs.push({r,i,s,base}))}
 await p0.close();console.error('iş',jobs.length);
 const out=[];let done=0;
 async function worker(){
  const p=await ctx.newPage();let errs=[];p.on('pageerror',e=>errs.push('PE '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push('CE '+m.text())});p.on('dialog',d=>d.dismiss().catch(()=>{}));
  while(jobs.length){const j=jobs.shift();errs=[];
   try{
    await p.goto(FILE+'#'+j.r);
    const a=await p.evaluate(inPage.act,[SEL,j.i,null]);
    if(a.gone||a.skip){done++;continue}
    await p.waitForTimeout(j.r==='uz-kiosk'?1250:70);
    const c=await p.evaluate(inPage.check);
    const rec={r:j.r,s:j.s,lvl:1,errs:[...new Set(errs)],...c,thrown:a.thrown};
    if(rec.errs.length||rec.bad.length||rec.noop||rec.thrown||rec.ov>1||rec.empty||rec.etb)out.push(rec);
    // 2. seviye: yeni çıkan öğeler
    const now=await p.evaluate(inPage.list,SEL);const bs=new Set(j.base);const fresh=[...new Set(now.filter(s=>!bs.has(s)))].slice(0,14);
    const hash0=await p.evaluate(()=>location.hash);
    if(hash0.slice(1).split('~')[0]===j.r)for(const s of fresh){errs=[];
     const a2=await p.evaluate(inPage.act,[SEL,0,s]);if(a2.gone||a2.skip)continue;
     await p.waitForTimeout(j.r==='uz-kiosk'?1250:60);
     const c2=await p.evaluate(inPage.check);
     const rec2={r:j.r,s:j.s+'  >>  '+s,lvl:2,errs:[...new Set(errs)],...c2,thrown:a2.thrown};
     if(rec2.errs.length||rec2.bad.length||rec2.thrown||rec2.ov>1||rec2.empty||rec2.noop)out.push(rec2);
     const h=await p.evaluate(()=>location.hash);if(h.slice(1).split('~')[0]!==j.r)break;
    }
   }catch(e){out.push({r:j.r,s:j.s,crash:e.message.slice(0,200)})}
   done++;if(done%200===0)console.error(done);
  }
  await p.close();
 }
 await Promise.all(Array.from({length:8},worker));
 fs.writeFileSync('tara2-'+LNG+'.json',JSON.stringify(out,null,1));
 const hard=out.filter(o=>o.errs&&o.errs.length||o.thrown||o.crash||o.bad&&o.bad.length||o.empty||o.ov>1||o.etb);
 console.log('toplam',out.length,'sert',hard.length,'etkisiz',out.filter(o=>o.noop).length);
 const g={};hard.forEach(o=>{const k=o.r+' | '+(o.crash||'')+(o.thrown||'')+(o.errs||[]).join(';').slice(0,200)+' | '+(o.bad||[]).join(' // ').slice(0,160)+(o.empty?' EMPTY':'')+(o.etb?' BOS-TABLO '+o.etb:'')+(o.ov>1?' ov'+o.ov:'');(g[k]=g[k]||[]).push(o.s)});
 Object.entries(g).forEach(([k,v])=>console.log('\n'+k,'\n   ->',v.length,'\n     '+v.slice(0,4).join('\n     ')));
 await b.close();
})();
