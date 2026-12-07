# UZ-v35 · Tarama ve düzeltme yaması (07.12.2026)
# Kullanım: python3 -I tarama-yamasi.py KAYNAK.html CIKTI.html
#   KAYNAK: UZ-v34 kaynağı (kaynak/uz.src.UZ-v34.html). CIKTI: yeni kaynak (VER ve CHANGES yamada set edilir).
# Her değişiklik tam metin eşleşmesiyle yapılır; eşleşme sayısı beklenenden farklıysa durur.
import os,re,sys
h=os.path.dirname(os.path.abspath(__file__))
s=open(sys.argv[1],encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old)
    assert c==n,('eşleşme sayısı',c,'beklenen',n,old[:90])
    s=s.replace(old,new)

# ---------- 0. sürüm ----------
rep("const VER='UZ-v34';","const VER='UZ-v35';")
rep("const CHANGES=[[","const CHANGES=[['UZ-v35','07.12.2026','Tarama ve düzeltme: 31 ekran 4 dil ve 8 rolde tarandı. Etkinlik silince çöken ekranlar düzeldi (bağlı kayıtlar birlikte silinir, Geri al var); not ve ad alanlarından kod sızması kapandı; sayı alanları sınırlandı; üst üste binen başlık ve düğmeler, telefonda taşma, boş görünen alanlar ve dil eksikleri giderildi; ana sayfa düzeni sıkılaştı; bir ekran hata verirse uygulama açık kalır.'],[")

# ---------- 1. etkinlik kaydı güvenliği: ev() hiçbir zaman undefined dönmez ----------
rep("const ev=id=>EV.find(e=>e.id===id);",
    "const EVX={id:'',n:'—',city:'',d:'',src:'self',org:'—',st:0,tr:0,uz:0,m:0,inc:0,cost:0,pay:'mu',payer:'—',sec:'',ty:['b2b'],mods:[]},EVLOCK=['makine','tekstil'];\n"
    "const ev=id=>EV.find(e=>e.id===id)||EVX,evHas=id=>EV.some(e=>e.id===id);")
rep("${ev(PZ.ev)?ev(PZ.ev).n:''}","${evHas(PZ.ev)?ev(PZ.ev).n:''}")
rep("const e=ev(id)||ev('tekstil'),m=","const e=evHas(id)?ev(id):ev('tekstil'),m=")
# Teklif ekranı 'tekstil'e, program ekranları 'makine'ye bağlı: ikisi de silinmez
rep("${e.id==='makine'?`<span class=\"gl\" style=\"display:inline;align-self:center\">","${EVLOCK.includes(e.id)?`<span class=\"gl\" style=\"display:inline;align-self:center\">")
# silme: bağlı tahsilat ve takip kayıtları birlikte gider, Geri al ile döner
rep("if(evDel===id){EV.splice(EV.findIndex(x=>x.id===id),1);evDel='';curEv='makine';toast(t('del')+' ✓')}else evDel=id;render()}",
    "if(evDel===id){evRemove(id)}else evDel=id;render()}")
# silinen etkinliğin teklifi listede kalmasın
rep("o5:'won'}[o.id]||'sent')}));","o5:'won'}[o.id]||'sent')})).filter(o=>evHas(o.e));")

# ---------- 2. Geri al: oturum ve gezi durağı silme ----------
rep("else if(b.dataset.akx){AK[curEv]=AK[curEv].filter(x=>x.id!==b.dataset.akx);render()}",
    "else if(b.dataset.akx){const k0=curEv,l0=AK[k0]||[],ix=l0.findIndex(x=>x.id===b.dataset.akx),it=l0[ix];AK[k0]=l0.filter(x=>x.id!==b.dataset.akx);render();if(it)toast(t('deleted'),()=>{(AK[k0]=AK[k0]||[]).splice(ix,0,it);render()})}")
rep("else if(b.dataset.gr){const [a,c]=b.dataset.gr.split(':').map(Number);GZ[a].it.splice(c,1);render()}",
    "else if(b.dataset.gr){const [a,c]=b.dataset.gr.split(':').map(Number),g0=GZ[a],it=g0.it.splice(c,1)[0];render();if(it)toast(t('deleted'),()=>{if(GZ[a]===g0){g0.it.splice(c,0,it);render()}})}")

# ---------- 3. bildirim: tek seferde bir tane, ekran okuyucuya duyurulur, Geri al düğmesi ----------
rep("function toast(m){const d=document.createElement('div');d.className='toast';d.textContent=m;document.body.appendChild(d);setTimeout(()=>d.remove(),2200)}",
    "function toast(m,un){document.querySelectorAll('.toast').forEach(x=>x.remove());const d=document.createElement('div');d.className='toast';d.setAttribute('role','status');d.setAttribute('aria-live','polite');const sp=document.createElement('span');sp.textContent=m;d.appendChild(sp);\n"
    " if(un){const b=document.createElement('button');b.type='button';b.className='tun';b.textContent=t('undo');b.addEventListener('click',e=>{e.stopPropagation();d.remove();un()});d.appendChild(b)}\n"
    " document.body.appendChild(d);setTimeout(()=>d.remove(),un?7000:2400)}")
rep("else if(b.dataset.toast){toast('Prototip · örnek veri')}","else if(b.dataset.toast){toast(T4('Prototip · örnek veri','Prototip · namunaviy maʼlumot','Прототип · примерные данные','Prototype · sample data')[L])}")

# ---------- 4. sayı sınırları ----------
rep("if(!isFinite(v)||v<0){toast(t('tf_bad'));render();return}","if(!isFinite(v)||v<0||v>1e6){toast(t('tf_bad'));render();return}")
rep("if(el.dataset.c){COST[el.dataset.c]=+el.value.replace(/\\D/g,'')||0}","if(el.dataset.c){COST[el.dataset.c]=Math.min(9999999,+el.value.replace(/\\D/g,'')||0)}")
rep("<input id=\"c-${k}\" data-c=\"${k}\" inputmode=\"numeric\" value=\"${COST[k]}\">","<input id=\"c-${k}\" data-c=\"${k}\" inputmode=\"numeric\" maxlength=\"7\" value=\"${COST[k]}\">")
rep("<input class=\"tfi\" data-tf=\"${f.k}\" inputmode=\"decimal\" value=\"${v}\"","<input class=\"tfi\" data-tf=\"${f.k}\" inputmode=\"decimal\" maxlength=\"9\" value=\"${v}\"")

# ---------- 5. çizim koruması: bir ekran hata verirse uygulama açık kalır ----------
rep(" document.getElementById('pg').innerHTML=canR(ROLE,r)?V[r]():vLock(r);\n document.querySelectorAll('[data-i]').forEach(s=>s.innerHTML=IK[s.dataset.i]);\n fold(r,anc);enhance(r);",
    " {let h_;try{h_=canR(ROLE,r)?V[r]():vLock(r)}catch(x){console.error('[event360 UZ] '+r,x);h_=vErr(r)}document.getElementById('pg').innerHTML=h_}\n"
    " document.querySelectorAll('[data-i]').forEach(s=>s.innerHTML=IK[s.dataset.i]);\n"
    " try{fold(r,anc);enhance(r)}catch(x){console.error('[event360 UZ] '+r,x)}\n"
    " document.title=t(r)+' · event360 UZ';\n"
    " {const q=id=>document.getElementById(id),hq=t('hlpq');q('profLoc').textContent=T4('Taşkent · iç sistem','Toshkent · ichki tizim','Ташкент · внутренняя система','Tashkent · internal system')[L];q('mb').setAttribute('aria-label',T4('Menü','Menyu','Меню','Menu')[L]);q('hlp').setAttribute('aria-label',hq);q('hlp').title=hq}")
rep("<span>Taşkent · iç sistem</span>","<span id=\"profLoc\">Taşkent · iç sistem</span>")

# ---------- 6. ana sayfa (yönetici): boş kalan geniş kart yerine iki dengeli sütun ----------
rep("<div class=\"grid g21\">\n  <div class=\"c\"><div class=\"ch\"><div><h2>${t('next')}: ${n.n}</h2>",
    "<div class=\"grid g21\">\n  <div class=\"grid\" style=\"align-content:start\"><div class=\"c\"><div class=\"ch\"><div><h2>${t('next')}: ${n.n}</h2>")
rep("<b class=\"pos\">${fmtK(n.inc-cst(n))}</b></div></div>\n  </div>\n  <div class=\"grid\" style=\"align-content:start\">${inboxCard()}${tkHome()}<div class=\"c\"><h2>${t('todo')}</h2>",
    "<b class=\"pos\">${fmtK(n.inc-cst(n))}</b></div></div>\n  </div>${tkHome()}</div>\n  <div class=\"grid\" style=\"align-content:start\">${inboxCard()}<div class=\"c\"><h2>${t('todo')}</h2>")
rep("(k<(r==='uz-ana'||r==='uz-gun'?3:1)&&!big)","(k<(r==='uz-ana'||r==='uz-acil'?9:r==='uz-gun'?3:1)&&!big)")
# Acil durum ekranında telefonlar ve hastaneler açık gelir (yukarıdaki satır); "+ Sponsor ekle" gibi düğmelerde çift artı olmaz
rep("  b.insertAdjacentHTML('afterbegin',ik(n,'ik-16 bi'))});","  if(n==='plus'){const tn=[...b.childNodes].find(x=>x.nodeType===3&&/^\\s*\\+/.test(x.nodeValue));if(tn)tn.nodeValue=tn.nodeValue.replace(/^\\s*\\+\\s*/,'')}\n  b.insertAdjacentHTML('afterbegin',ik(n,'ik-16 bi'))});")

# ---------- 7. boş görünen alanlar ----------
rep(".join(', ')||'✓'}</p><a class=\"btn\" href=\"#uz-riza\" style=\"margin-top:8px\">",
    ".join(', ')||T4('Eksik yok: heyetin tamamı sigortalı.','Kamchilik yoʻq: butun delegatsiya sugʻurtalangan.','Всё в порядке: вся делегация застрахована.','All set: the whole delegation is insured.')[L]}</p><a class=\"btn\" href=\"#uz-riza\" style=\"margin-top:8px\">")
rep("blPub[k]?`<span class=\"pill\">${t('published')}</span>`:'<span class=\"pill mu\">—</span>'}",
    "blPub[k]?`<span class=\"pill\">${t('published')}</span>`:`<span class=\"pill mu\">${T4('Taslak','Qoralama','Черновик','Draft')[L]}</span>`}")
rep("<span class=\"pill ok\">✓</span></div>`).join(''):`<p class=\"cs\">—</p>`}</div>\n  </div>\n </div>`;\n}\n\n/* ---- Mekân ve tercüman ---- */",
    "<span class=\"pill ok\">✓</span></div>`).join(''):`<p class=\"cs\" style=\"margin:0\">${TT('Henüz rapor gönderilmedi.','Hali hisobot yuborilmagan.','Отчёты ещё не отправлялись.','No reports sent yet.')[L]}</p>`}</div>\n  </div>\n </div>`;\n}\n\n/* ---- Mekân ve tercüman ---- */")
rep("${H.map(h=>kpi(h[0],h[1])).join('')}</div>\n   ${(AK[e.id]||[]).length?","${H.filter(h=>h[1]!=='—').map(h=>kpi(h[0],h[1])).join('')}</div>\n   ${(AK[e.id]||[]).length?")

# ---------- 8. küçük bileşenler ----------
# Numune: çift noktalı etiketsiz hap yerine tek durum noktası
rep("<span class=\"pill ${s[2]}\" style=\"margin-left:4px\">●</span>","<span class=\"sdot ${s[2]}\" aria-hidden=\"true\"></span>")
# Sponsor: logo yeri düğmesi; açıkken beyaz onay işareti görünür, kapalıyken boş halka (ok ikonu eklenmez)
rep("${SPP.map(([k])=>`<td style=\"text-align:center\"><button type=\"button\" data-spp=\"${i}:${k}\" class=\"btn\" style=\"padding:2px 9px;${s.pl[k]?'background:var(--rc2);color:#fff;border-color:transparent':''}\" aria-pressed=\"${s.pl[k]?'true':'false'}\">${s.pl[k]?'✓':'—'}</button></td>`).join('')}",
    "${SPP.map(([k,lb])=>`<td style=\"text-align:center\"><button type=\"button\" data-spp=\"${i}:${k}\" class=\"btn spt${s.pl[k]?' p':''}\" aria-pressed=\"${s.pl[k]?'true':'false'}\" aria-label=\"${s.n} · ${lb[L]}\" title=\"${lb[L]}\">${s.pl[k]?ik('check','ik-16'):'<svg class=\"ik ik-16\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"7.5\" opacity=\".45\"/></svg>'}</button></td>`).join('')}")
# Gün akışı: kısa oturum kutusunda metin kesilmesin (tek satır + üç nokta)
rep("\"><b style=\"color:${c}\">${s.s}–${s.e}</b> ${AKY[s.ty][0][L]}<div style=\"font-weight:600\">${sTi(s,L)}</div></div>`}).join('')}</div>`).join('')}",
    "\">${hh<34?`<div class=\"akn\"><b style=\"color:${c}\">${s.s}–${s.e}</b> <span style=\"font-weight:600\">${sTi(s,L)}</span></div>`:`<div class=\"akn\"><b style=\"color:${c}\">${s.s}–${s.e}</b> ${AKY[s.ty][0][L]}</div><div class=\"akt\" style=\"font-weight:600;-webkit-line-clamp:${Math.max(1,Math.floor((hh-20)/13.6))}\">${sTi(s,L)}</div>`}</div>`}).join('')}</div>`).join('')}")
# Kullanım rehberi: "ekranı aç" düğmesinde ikon + ok üst üste biniyordu
rep("aria-label=\"${t('openscr')}: ${t(k)}\">↗</a>`:''}</div></div>`}).join('')}</div></div>`).join('')}</div>`}\nV['uz-yardim']=vYardim;",
    "aria-label=\"${t('openscr')}: ${t(k)}\">${ik('arrow','ik-16')}</a>`:''}</div></div>`}).join('')}</div></div>`).join('')}</div>`}\nV['uz-yardim']=vYardim;")
# Simülasyon: "16 türk firma" → "16 Türk firma"
rep("PXL.tr[L].toLowerCase()","lcN(PXL.tr[L])",2)
rep("PXL.uz[L].toLowerCase()","lcN(PXL.uz[L])",1)

# ---------- 8b. telefon: üst çubuk, kioska aktar bandı; etkinlik kartında boş tutar kutuları ----------
rep("document.getElementById('crumb').innerHTML=`event360 UZ › <b>${t(r)}</b>`;","document.getElementById('crumb').innerHTML=`<span class=\"cr0\">event360 UZ › </span><b>${t(r)}</b>`;")
rep("${ik('kiosk','ik-16')}<span style=\"flex:1\"><b>${t('pg_'+k)}</b>","${ik('kiosk','ik-16')}<span class=\"pbt\" style=\"flex:1\"><b>${t('pg_'+k)}</b>")
rep("<span class=\"gl\">${evWhen(x)}</span>\n   <div class=\"money\"><div><small>${t('income')}</small><b>${x.inc?fmt(x.inc):'—'}</b></div><div><small>${t('cost')}</small><b>${cst(x)?fmt(cst(x)):'—'}</b></div><div><small>${t('profit')}</small><b class=\"pos\">${x.inc?fmtK(x.inc-cst(x)):'—'}</b></div></div></div>`).join('')}",
    "<span class=\"gl\">${evWhen(x)}</span>\n   ${x.inc||cst(x)?`<div class=\"money\"><div><small>${t('income')}</small><b>${x.inc?fmt(x.inc):'—'}</b></div><div><small>${t('cost')}</small><b>${cst(x)?fmt(cst(x)):'—'}</b></div><div><small>${t('profit')}</small><b class=\"pos\">${x.inc?fmtK(x.inc-cst(x)):'—'}</b></div></div>`:`<div class=\"evq\">${T4('Tutarlar teklif kabul edilince görünür.','Summalar taklif qabul qilingach koʻrinadi.','Суммы появятся после принятия предложения.','Figures appear once the offer is accepted.')[L]}</div>`}</div>`).join('')}")

rep("TT('Teminatlar','Teminatlar','Покрытие','Cover')","TT('Teminatlar','Sugʻurta qoplamasi','Покрытие','Cover')")

# savunma: etkinlik adı kayıtta da temizlenir; Sponsor ekranı güvenli erişimle okur
rep("const n=g('fn').trim()||(ty.map(","const n=g('fn').replace(/[<>]/g,'').trim()||(ty.map(")
rep("function vSponsor(){\n const e=EV.find(x=>x.id==='makine'),","function vSponsor(){\n const e=ev('makine'),")

# ---------- 9. erişilebilirlik etiketleri (ham anahtar yerine çevrilmiş ad) ----------
n_=len(re.findall(r'aria-label="(start|end|topic|hall|rehber|gün|firma)"',s));assert n_==7,n_
s=re.sub(r'aria-label="(start|end|topic|hall|rehber|gün|firma)"',lambda m:'aria-label="${alb(\''+m.group(1)+'\')}"',s)
rep("sel=(a,opts,v,lab)=>`<select data-aka=\"${a}\" style=\"width:100%;min-width:0\" aria-label=\"${lab}\">","sel=(a,opts,v,lab)=>`<select data-aka=\"${a}\" style=\"width:100%;min-width:0\" aria-label=\"${alb(lab)}\">")
rep("const segSel=(k,items,cur,lab,st)=>`<select data-sg=\"${k}\" aria-label=\"${lab||''}\"","const segSel=(k,items,cur,lab,st)=>`<select data-sg=\"${k}\" aria-label=\"${alb(lab||'')}\"")

# ---------- 10. ek CSS ve JS blokları ----------
css=open(os.path.join(h,'tarama.css'),encoding='utf-8').read()
js=open(os.path.join(h,'tarama.js'),encoding='utf-8').read()
i=s.index('</style>');s=s[:i]+css+s[i:]
# ana betiğin sonuna (giriş ekranı betiğinden önce)
# 10) Kayıt ve rıza tutarlılığı: Kiosk imza listesinden ya da Mekân'dan sonradan eklenen kişi
#     rıza kaydı olmadan kalıyor, Acil durum ve Rıza ve belgeler ekranı çöküyordu.
rep("syncCOST();syncREG();b2bSync();","syncCOST();syncREG();rzFix();b2bSync();")
rep("REG.push({id:o?o.id:'i'+i,n:x[0]","REG.push({id:o?o.id:'ix'+(REGN++),n:x[0]")

# 11) Yayın sayfası arama özeti (başlığın hemen altında)
rep("<title>event360 UZ</title>\n",
    "<title>event360 UZ</title>\n<meta name=\"claude:search\" content=\"event360 UZ is a prototype of an internal B2B event organisation tool: events, offers, matchmaking and 15-minute meeting programme, logistics, tours, kiosk and badges, follow-up, finance and reports on 31 screens. It opens with a team password screen and works in Turkish, Uzbek, Russian and English with sample data only. Light white and ice-blue dashboard with a grouped left menu.\">\n")

# ilk çizimden önce (ana betiğin sonundaki render() çağrısının önüne)
mk="\nrender();ddEnh();\n</script>"
assert s.count(mk)==1
s=s.replace(mk,js+mk)
open(sys.argv[2],'w',encoding='utf-8').write(s)
print('ok',len(s))
