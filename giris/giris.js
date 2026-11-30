<script>
/* ---------- Giriş ekranı ---------- */
(function(){
 const H='ff11264c0acff254f46697d79d27394328b521d649acc85fb719c610a8859c13',R=document.documentElement,$=i=>document.getElementById(i);
 const G={t:T4('Ekip girişi','Jamoa kirishi','Вход для команды','Team sign-in'),
  s:T4('Devam etmek için ekip parolasını girin.','Davom etish uchun jamoa parolini kiriting.','Введите пароль команды, чтобы продолжить.','Enter the team password to continue.'),
  l:T4('Parola','Parol','Пароль','Password'),b:T4('Giriş yap','Kirish','Войти','Sign in'),
  e:T4('Parola yanlış, yeniden deneyin.','Parol notoʻgʻri, qayta urinib koʻring.','Неверный пароль, попробуйте ещё раз.','Wrong password, please try again.'),
  n:T4('Yalnız Fabriq ekibi','Faqat Fabriq jamoasi','Только команда Fabriq','Fabriq team only')};
 let gl=L,err=false;
 const lg=$('gk').querySelector('[data-i="event360"]');if(lg&&IK.event360)lg.innerHTML=IK.event360;
 function draw(){$('gkt').textContent=G.t[gl];$('gks').textContent=G.s[gl];$('gkl').textContent=G.l[gl];$('gkb').textContent=G.b[gl];$('gkn').textContent=G.n[gl];$('gke').textContent=err?G.e[gl]:'';
  $('gklg').innerHTML=LANGS.map(x=>'<button type="button" data-l="'+x+'" class="'+(x===gl?'on':'')+'">'+x.toUpperCase()+'</button>').join('')}
 $('gklg').onclick=e=>{const b=e.target.closest('[data-l]');if(!b)return;gl=b.dataset.l;try{localStorage.setItem('e360uz-l',gl)}catch(_){}draw()};
 async function sha(s){const d=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s));return[...new Uint8Array(d)].map(x=>x.toString(16).padStart(2,'0')).join('')}
 $('gkf').onsubmit=async e=>{e.preventDefault();const p=$('gkp');let ok=false;try{ok=(await sha(p.value.trim()))===H}catch(_){}
  if(ok){try{localStorage.setItem('e360uz-g',H)}catch(_){}if(gl!==L){location.reload();return}R.classList.remove('gl');window.dispatchEvent(new Event('resize'))}
  else{err=true;p.classList.add('bad');p.select();draw()}};
 $('gkp').oninput=()=>{if(err){err=false;$('gkp').classList.remove('bad');draw()}};
 draw();if(R.classList.contains('gl'))setTimeout(()=>$('gkp').focus(),50);
})();
</script>
