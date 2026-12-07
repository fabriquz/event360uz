const probe=require('./probe.js');
probe(async p=>{
  await p.go('uz-mekan');
  const r0=await p.evaluate(()=>{const i=TP.findIndex(x=>!x[4]);const s=document.querySelector('select[data-tpm="'+i+'"]');if(!s)return 'yok';const free=[...s.options].map(o=>o.value).filter(v=>v&&!TP.find(x=>x[4]===v));const v=free[0]||[...s.options].map(o=>o.value).filter(Boolean)[0];s.value=v;s.dispatchEvent(new Event('change',{bubbles:true}));return i+'→'+v});
  console.log('yedek atandı',r0);
  // mevcut bir tercümanın masasını değiştir
  const r1=await p.evaluate(()=>{const s=document.querySelector('select[data-tpm="0"]');const cur=s.value;const o=[...s.options].map(o=>o.value).filter(v=>v&&v!==cur&&!TP.find(x=>x[4]===v))[0];if(!o)return 'boş masa yok';s.value=o;s.dispatchEvent(new Event('change',{bubbles:true}));return cur+'→'+o});
  console.log('masa değişti',r1);
  const r=await p.evaluate(()=>{const ids=REG.map(p=>p.id);const bad=[];for(const l of ['tr','en']){L=l;for(const r of ROUTES.map(x=>x[0])){location.hash='#'+r;render();if(document.querySelector('.verr'))bad.push(l+':'+r)}}
   return {int:REG.filter(p=>p.ty==='int').map(p=>p.id+'@'+p.tb+'/'+(DUTY[p.id]||['','YOK'])[1]),dup:ids.filter((x,i)=>ids.indexOf(x)!==i),miss:REG.filter(p=>!RZ[p.id]).length,bad}});
  console.log(JSON.stringify(r));
},{});
