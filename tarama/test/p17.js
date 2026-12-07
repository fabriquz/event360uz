const probe=require('./probe.js');
probe(async p=>{
 for(const f of [process.argv[2]]){
  await p.go('uz-kiosk');
  // imza listesi: elle satır ekle, işaretle
  const r=await p.evaluate(()=>{IM.hand.push({n:'Deneme Kişi',f:'Deneme Ltd.'});const i=IM.hand.length-1;
    const b=document.createElement('button');b.dataset.imx=String(i);document.getElementById('pg').appendChild(b);b.click();
    // yeni tercüman: TP'ye dil atanmış satır ekle
    const c=TP[0].slice();c[0]='Yeni Tercüman';TP.push(c);render();
    const miss=REG.filter(p=>!RZ[p.id]).map(p=>p.id);const ids=REG.map(p=>p.id);const dup=ids.filter((x,i)=>ids.indexOf(x)!==i);
    const bad=[];for(const l of ['tr','uz','ru','en']){L=l;for(const r of ROUTES.map(x=>x[0]||x)){location.hash='#'+r;render();if(document.querySelector('.verr'))bad.push(l+':'+r)}}
    return {n:REG.length,miss,dup,bad,rz:RZ['h'+i],last:REG.slice(-2).map(p=>p.id+':'+p.n)}});
  console.log(JSON.stringify(r));
  await p.go('uz-riza');console.log(await p.evaluate(()=>document.querySelectorAll('#pg tbody tr').length+' eksik satır; '+[...document.querySelectorAll('#pg tbody tr')].filter(x=>/Deneme Kişi|Yeni Tercüman/.test(x.textContent)).length+' yeni kişi listede'));
 }
},{});
