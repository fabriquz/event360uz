require('./probe.js')(async p=>{
 const crawl=async(tag,langs=['tr'])=>{const res=await p.evaluate(async(langs)=>{const out=[];for(const l of langs)for(const [r] of ROUTES){L=l;location.hash='#'+r;try{render()}catch(e){out.push(l+' '+r+' THROW '+e.message+' @'+(e.stack||'').split('\n')[1].trim().slice(-40));continue}const tx=document.getElementById('pg').innerText;const m=[...tx.matchAll(/.{0,30}(undefined|NaN|\[object|\bnull\b|Infinity).{0,30}/g)].map(x=>x[0].replace(/\n/g,'⏎'));if(m.length)out.push(l+' '+r+' BAD '+m.slice(0,3).join(' // '));if(tx.trim().length<80)out.push(l+' '+r+' EMPTY')}return out},langs);console.log('==',tag,res.length);res.forEach(x=>console.log('  ',x))};
 const evs=await (await p.go('uz-ana'),p.evaluate(()=>EV.map(e=>e.id+':'+e.st)));console.log(evs.join(' '));
 for(const e of evs){await p.evaluate(id=>{curEv=id},e.split(':')[0]);await crawl('curEv='+e)}
 // yeni etkinlik (varsayılan form)
 await p.go('uz-etkinlik');await p.evaluate(()=>{evForm()});await p.waitForTimeout(100);
 console.log('form alanları',await p.evaluate(()=>[...document.querySelectorAll('#ov input,#ov select')].map(x=>(x.id||x.name)+':'+x.type+'='+x.value).join(' ')));
 await p.evaluate(()=>{evSave('')});await p.waitForTimeout(100);
 console.log('yeni',await p.evaluate(()=>JSON.stringify(EV[EV.length-1])));
 await crawl('yeni etkinlik varsayılan',['tr','en']);
 // sıfır/negatif
 await p.evaluate(()=>{evForm();document.getElementById('ftr').value='-5';document.getElementById('fuz').value='abc';document.getElementById('fn').value='<b>x</b>"\'';evSave('')});
 console.log('kötü',await p.evaluate(()=>JSON.stringify(EV[EV.length-1])));
 await crawl('kötü değerli etkinlik');
 console.log('html sızıntı',await p.evaluate(()=>{location.hash='#uz-etkinlik';render();return document.querySelectorAll('#pg h3 b, #pg h1 b').length+' '+[...document.querySelectorAll('#pg .ev h3')].map(x=>x.innerHTML).slice(-2).join(' | ')}));
 // hepsini sil
 await p.evaluate(()=>{EV.splice(0,EV.length);});await crawl('hiç etkinlik yok');
});
