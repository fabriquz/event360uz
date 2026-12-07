require('./probe.js')(async p=>{
 await p.go('uz-etkinlik');
 // tekstil silinemez
 console.log('tekstil sil düğmesi:',await p.evaluate(()=>{curEv='tekstil';render();return !!document.querySelector('#pg [data-evdel]')}));
 // kimya sil → tüm ekranlar → geri al
 const r=await p.evaluate(async()=>{const W=ms=>new Promise(r=>setTimeout(r,ms));curEv='kimya';render();const n0={ev:EV.length,ar:AR.length,tk:TKP.length};document.querySelector('#pg [data-evdel]').click();await W(40);document.querySelector('#pg [data-evdel]').click();await W(60);
  const n1={ev:EV.length,ar:AR.length,tk:TKP.length,cur:curEv};const errs=[];for(const l of LANGS)for(const [r] of ROUTES){L=l;location.hash='#'+r;render();if(document.querySelector('#pg .verr'))errs.push(l+r)}L='tr';
  const tb=document.querySelector('.toast');const tx=tb?tb.innerText:'toast yok';
  // toast render sırasında kaybolmuş olabilir: yeniden sil akışı yerine doğrudan geri al
  return {n0,n1,errs,tx}});
 console.log(JSON.stringify(r));
 // yeniden: sil ve Geri al'a bas
 await p.goto('about:blank');await p.go('uz-etkinlik');
 const r2=await p.evaluate(async()=>{const W=ms=>new Promise(r=>setTimeout(r,ms));curEv='kimya';render();const fin0=(location.hash='#uz-finans',render(),document.getElementById('pg').innerText.length);location.hash='#uz-etkinlik';render();document.querySelector('#pg [data-evdel]').click();await W(40);document.querySelector('#pg [data-evdel]').click();await W(60);
  const t1=document.querySelector('.toast').innerText;document.querySelector('.toast .tun').click();await W(60);location.hash='#uz-finans';render();
  return {t1,ev:EV.map(e=>e.id).join(','),ar:AR.length,tk:TKP.length,cur:curEv,finSame:fin0===document.getElementById('pg').innerText.length}});
 console.log(JSON.stringify(r2));
 // XSS: etkinlik adı
 await p.go('uz-etkinlik');await p.evaluate(()=>evForm());await p.fill('#fn','<b>x</b><img src=x onerror=window.__x=1>');
 console.log('ad alanı:',await p.inputValue('#fn'));
 // hata kartı
 console.log('hata kartı:',await p.evaluate(()=>{document.getElementById('ov').innerHTML='';const o=V['uz-pano'];V['uz-pano']=()=>{throw new Error('deneme')};location.hash='#uz-pano';render();const has=!!document.querySelector('#pg .verr');const nav=document.querySelectorAll('#nav a').length;V['uz-pano']=o;document.querySelector('[data-retry]').click();return has+' nav='+nav+' sonra='+!document.querySelector('#pg .verr')+' title='+document.title}));
 await p.go('uz-plan');
 // sayı sınırı
 const el=await p.$('#pg input[data-pz="tr"]');await el.fill('-5');await el.dispatchEvent('change');await p.waitForTimeout(150);
 console.log('tr=-5 →',await p.inputValue('#pg input[data-pz="tr"]'),'| toast:',await p.evaluate(()=>(document.querySelector('.toast')||{}).innerText));
 const el2=await p.$('#pg input[data-pz="tr"]');await el2.fill('999');await el2.dispatchEvent('change');await p.waitForTimeout(150);
 console.log('tr=999 →',await p.inputValue('#pg input[data-pz="tr"]'));
 // modal odak
 await p.go('uz-etkinlik');await p.click('#pg [data-evnew]');await p.waitForTimeout(100);
 console.log('modal:',await p.evaluate(()=>{const d=document.querySelector('#ov .doc');return d.getAttribute('role')+' modal='+d.getAttribute('aria-modal')+' odak içeride='+d.contains(document.activeElement)}));
 await p.keyboard.press('Escape');await p.waitForTimeout(100);console.log('kapandı, odak:',await p.evaluate(()=>document.activeElement.tagName+' '+(document.activeElement.dataset.evnew||'')));
});
