// UZ-v36 rehber kartları: 5 ekran × 4 dil, süzgeç ve arama, 390 px
const exp={'uz-evren':{firma:80,kurum:13,fuar:14},'uz-lojistik':{otel:29,rest:38},'uz-mekan':{salon:32},'uz-gezi':{tren:34,ucus:6},'uz-acil':{acil:14}};
const run=async(w)=>{let bad=0;await require('./probe.js')(async p=>{
 for(const r of Object.keys(exp))for(const l of ['tr','uz','ru','en']){
  await p.go(r);await p.evaluate(([l,r])=>{L=l;Object.keys(FZ).forEach(k=>delete FZ[k]);render();document.querySelectorAll('#pg .c.fz').forEach(c=>c.classList.remove('fzc'))},[l,r]);await p.waitForTimeout(60);
  for(const [id,n] of Object.entries(exp[r])){
   const o=await p.evaluate(id=>{const c=document.getElementById('vr-'+id);if(!c)return null;const tx=c.innerText;const rows=c.querySelectorAll('tbody tr').length;
    const heads=[...c.querySelectorAll('th')].map(x=>x.textContent);const emptyH=heads.filter(h=>!h||/^vr_/.test(h)).length;
    const ov=[...c.querySelectorAll('*')].filter(e=>!e.closest('.tw')&&e.getBoundingClientRect().right>innerWidth+1).length;
    const tw=c.querySelector('.tw');return {rows,bad:/undefined|NaN|null|vr_/.test(tx),emptyH,ov,doc:document.documentElement.scrollWidth>innerWidth+1,twscroll:tw.scrollWidth>tw.clientWidth,cnt:c.querySelector('[data-vrn]').textContent,links:[...c.querySelectorAll('a[href]')].filter(a=>!/^https:\/\/[^ ]+$/.test(a.getAttribute('href'))).map(a=>a.getAttribute('href')).slice(0,3)}},id);
   if(!o||o.rows!==n||o.bad||o.emptyH||o.ov||o.doc||+o.cnt!==n||o.links.length){bad++;console.log('BULGU',w,r,l,id,JSON.stringify(o))}
  }}
 // arama + süzgeç (tr)
 await p.go('uz-evren');await p.evaluate(()=>{L='tr';Object.keys(FZ).forEach(k=>delete FZ[k]);render();document.querySelectorAll('#pg .c.fz').forEach(c=>c.classList.remove('fzc'))});
 await p.fill('#vr-firma [data-vrq]','artel');let c=await p.evaluate(()=>[document.querySelector('#vr-firma [data-vrn]').textContent,[...document.querySelectorAll('#vr-firma tbody tr:not([hidden])')].length]);console.log(w,'arama artel',c);if(+c[0]!==c[1]||c[1]<1||c[1]>3)bad++;
 await p.fill('#vr-firma [data-vrq]','');
 // özel açılır kutu üzerinden süz
 const dd=await p.evaluate(()=>{const s=document.querySelector('#vr-firma select[data-vrf]');return {opts:s.options.length,next:s.nextElementSibling&&s.nextElementSibling.className,par:s.parentElement.className,hid:getComputedStyle(s).display}});console.log(w,'açılır kutu',JSON.stringify(dd));
 const hRoute=await p.evaluate(()=>location.hash);
 await p.evaluate(()=>{const s=document.querySelector('#vr-firma select[data-vrf]');s.selectedIndex=1;s.dispatchEvent(new Event('change',{bubbles:true}))});await p.waitForTimeout(80);
 c=await p.evaluate(()=>[document.querySelector('#vr-firma [data-vrn]').textContent,[...document.querySelectorAll('#vr-firma tbody tr:not([hidden])')].length,document.querySelector('#vr-firma select[data-vrf]').selectedIndex,location.hash]);console.log(w,'süzgeç 1. sektör',c);if(+c[0]!==c[1]||c[1]<1||c[1]>=80||c[2]!==1||c[3]!==hRoute)bad++;
 },{w,h:900});return bad};
(async()=>{let b=0;for(const w of [1440,390])b+=await run(w);console.log(b,'bulgu')})();
