/* ================= üst çubuk: dil tek düğme ================= */
Object.assign(D,{lang_l:T4('Dil','Til','Язык','Language'),hlp_l:T4('Rehber','Qoʻllanma','Справка','Guide')});
const LGN={tr:'Türkçe',uz:'Oʻzbekcha',ru:'Русский',en:'English'};
function lgSet(o){const m=document.getElementById('lgm'),b=document.getElementById('lgb');if(!m||!b)return;m.hidden=!o;b.setAttribute('aria-expanded',String(o));if(o){const f=m.querySelector('.on')||m.querySelector('button');if(f)f.focus()}}
document.addEventListener('click',e=>{const m=document.getElementById('lgm');if(!m||!e.target.closest)return;
 if(e.target.closest('#lgb')){e.stopPropagation();lgSet(m.hidden);return}
 if(!m.hidden&&!e.target.closest('#lgm'))lgSet(false)},true);
document.addEventListener('keydown',e=>{const m=document.getElementById('lgm');if(!m||m.hidden)return;
 if(e.key==='Escape'){e.preventDefault();lgSet(false);document.getElementById('lgb').focus()}
 else if(e.key==='ArrowDown'||e.key==='ArrowUp'){const b=[...m.querySelectorAll('button')],i=b.indexOf(document.activeElement);e.preventDefault();b[(i+(e.key==='ArrowDown'?1:b.length-1))%b.length].focus()}});
