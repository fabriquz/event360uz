
/* ================= UZ-v35: tarama ve düzeltme ================= */
Object.assign(D,{deleted:{tr:'Silindi',uz:'Oʻchirildi',ru:'Удалено',en:'Deleted'},undo:{tr:'Geri al',uz:'Qaytarish',ru:'Отменить',en:'Undo'}});
/* erişilebilirlik etiketleri: ham anahtar yerine çevrilmiş ad */
function alb(x){const A={start:['Başlangıç','Boshlanishi','Начало','Start'],end:['Bitiş','Tugashi','Окончание','End'],topic:['Konu','Mavzu','Тема','Topic'],konu:['Konu','Mavzu','Тема','Topic'],hall:['Salon','Zal','Зал','Hall'],salon:['Salon','Zal','Зал','Hall'],saat:['Saat','Vaqt','Время','Time'],'süre':['Süre','Davomiyligi','Длительность','Duration'],'tür':['Tür','Turi','Тип','Type'],'konuşmacı':['Konuşmacı','Maʼruzachi','Спикер','Speaker'],'şablon':['Şablon','Shablon','Шаблон','Template'],kanal:['Kanal','Kanal','Канал','Channel'],rapor:['Rapor türü','Hisobot turi','Тип отчёта','Report type'],rehber:['Rehber','Gid','Гид','Guide'],'gün':['Gün','Kun','День','Day'],firma:['Firma','Firma','Компания','Firm']}[x];return A?A[LANGS.indexOf(L)]||A[0]:x}
/* küçük harfe çevirirken ulus adları büyük kalır (TR, EN) */
function lcN(s){s=String(s).toLowerCase();return L==='tr'||L==='en'?s.replace(/(^|\s)(türk|turkish|özbek|uzbek)/g,(m,a,b)=>a+b[0].toUpperCase()+b.slice(1)):s}
/* bir ekran çizilemezse: uygulama açık kalır, kullanıcı ne yapacağını görür */
function vErr(r){const T=(a,b,c,d)=>[a,b,c,d][LANGS.indexOf(L)]||a;
 return `<div class="c verr" role="alert"><div class="bx">${ik('acil')}</div><h2>${T('Bu ekran şu an açılamadı','Bu ekran hozir ochilmadi','Этот экран сейчас не открылся','This screen could not open')}</h2><p>${T('Verileriniz yerinde. Yeniden deneyin ya da ana sayfadan devam edin.','Maʼlumotlaringiz joyida. Qayta urinib koʻring yoki bosh sahifadan davom eting.','Ваши данные на месте. Попробуйте ещё раз или продолжите с главной.','Your data is safe. Try again or continue from the home screen.')}</p><div class="r"><button class="btn p" type="button" data-retry="1">${T('Yeniden dene','Qayta urinish','Повторить','Try again')}</button>${r==='uz-ana'?'':`<a class="btn" href="#uz-ana">${t('uz-ana')}</a>`}</div></div>`}
document.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('[data-retry]'))render()});
/* etkinlik silme: bağlı tahsilat ve takip kayıtları birlikte silinir; Geri al hepsini geri getirir */
function evRemove(id){const i=EV.findIndex(x=>x.id===id);if(i<0||EVLOCK.includes(id))return;
 const e=EV[i],ar=AR.filter(x=>x.e===id),tk=TKP.filter(x=>x.ev===id),S={rpE,fnE,tkev:TKS.ev,tksel:TKS.sel,cur:curEv};
 EV.splice(i,1);for(let j=AR.length-1;j>=0;j--)if(AR[j].e===id)AR.splice(j,1);for(let j=TKP.length-1;j>=0;j--)if(TKP[j].ev===id)TKP.splice(j,1);
 evDel='';if(curEv===id)curEv='makine';if(rpE===id)rpE='makine';if(fnE===id)fnE='all';if(TKS.ev===id)TKS.ev='all';if(!TKP.some(p=>p.id===TKS.sel)&&TKP[0])TKS.sel=TKP[0].id;
 if(PZ&&PZ.ev===id)PZ=pzDef();
 toast(e.n+' · '+t('deleted'),()=>{EV.splice(Math.min(i,EV.length),0,e);AR.push(...ar);TKP.push(...tk);rpE=S.rpE;fnE=S.fnE;TKS.ev=S.tkev;TKS.sel=S.tksel;curEv=S.cur;render()})}
/* giriş alanları: metinde < > kabul edilmez (ad ve notlar ekrana düz metin olarak basılır); sayı alanı kendi alt ve üst sınırında kalır */
window.addEventListener('input',e=>{const el=e.target;if(!el||!el.matches||!el.matches('textarea,input:not([type]),input[type=text],input[type=search]'))return;
 if(/[<>]/.test(el.value)){const p=el.selectionStart,v=el.value;el.value=v.replace(/[<>]/g,'');try{const q=Math.max(0,p-(v.length-el.value.length));el.setSelectionRange(q,q)}catch(_){}}},true);
window.addEventListener('change',e=>{const el=e.target;if(!el||!el.matches)return;
 if(el.matches('textarea,input:not([type]),input[type=text],input[type=search]')&&/[<>]/.test(el.value))el.value=el.value.replace(/[<>]/g,'');
 if(el.matches('input[type=number]')){const mn=el.min!==''?+el.min:0,mx=el.max!==''?+el.max:1e7;let v=parseFloat(el.value);if(!isFinite(v))v=mn;const c=Math.min(mx,Math.max(mn,v));
  if(String(c)!==el.value){el.value=c;if(v!==c){const k=el.dataset&&Object.keys(el.dataset).map(x=>'[data-'+x.replace(/[A-Z]/g,m=>'-'+m.toLowerCase())+'="'+CSS.escape(el.dataset[x])+'"]').join('');
    toast(T4('İzin verilen aralık','Ruxsat etilgan oraliq','Допустимый диапазон','Allowed range')[L]+': '+mn+'–'+(el.max!==''?mx:'∞'));
    setTimeout(()=>{const n=k&&document.querySelector('#pg input'+k);if(n){n.classList.add('nfx');setTimeout(()=>n.classList.remove('nfx'),1000)}},30)}}}},true);
/* açılan pencere: iletişim kutusu rolü, odak pencereye gelir, kapanınca eski yerine döner */
(function(){const ov=document.getElementById('ov');if(!ov||!window.MutationObserver)return;let back=null,open=false;
 new MutationObserver(()=>{const m=ov.querySelector('.modal'),d=m&&m.querySelector('.doc');
  if(d&&!open){open=true;back=document.activeElement;if(!d.getAttribute('role'))d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');if(!d.hasAttribute('tabindex'))d.tabIndex=-1;if(!d.contains(document.activeElement))try{d.focus({preventScroll:true})}catch(_){}}
  else if(!d&&open){open=false;if(back&&document.contains(back))try{back.focus({preventScroll:true})}catch(_){}back=null}}).observe(ov,{childList:true,subtree:true})})();

/* Kayıttaki her kişinin rıza satırı olsun: sonradan eklenen kişi (kiosk imza listesi, yeni tercüman)
   eksik belgeyle başlar, Rıza ve belgeler'de "Eksikler" altında görünür. */
var REGN=0;
var REGTB={};
function rzFix(){REG.forEach(function(p){
  if(!RZ[p.id])RZ[p.id]={kv:0,ft:0,sz:p.ty==='team'?1:0,sg:p.ty==='tr'?0:-1};
  /* Mekân'da masaya atanan yedek tercüman görev panosuna da düşer; masası değişirse görev yeri de değişir */
  if(p.ty==='int'){var d=DUTY[p.id];
    if(!d)DUTY[p.id]=['tercuman',p.tb,'09:45–17:00'];
    else if(REGTB[p.id]&&REGTB[p.id]!==p.tb&&d[1]===REGTB[p.id])d[1]=p.tb;
    REGTB[p.id]=p.tb}
})}
