#!/usr/bin/env python3
# UZ-v39: çember ekranı sade ve kompakt düzene geçer, orta bölüm etkinlik simülasyonu olur; üst çubukta dil tek düğme,
# ? düğmesinde "Rehber" yazısı; pencereler koyu temada okunur. Kullanım: python3 -I cember-v39.py KAYNAK(UZ-v38) CIKTI
import sys,os
src,out=sys.argv[1],sys.argv[2]
H=os.path.dirname(os.path.abspath(__file__))
rd=lambda *p:open(os.path.join(H,*p),encoding='utf-8').read()
s=open(src,encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old)
    assert c==n,(c,n,old[:90])
    s=s.replace(old,new)
rep(rd('eski-v38','cember.css'),rd('cember.css')+rd('ust-cubuk.css'))
js=rd('cember.js');uj=rd('ust-cubuk.js')
assert '</script' not in (js+uj).lower()
rep(rd('eski-v38','cember.js'),uj+js)
rep("document.getElementById('lang').innerHTML=LANGS.map(x=>`<button type=\"button\" data-l=\"${x}\" class=\"${L===x?'on':''}\">${x.toUpperCase()}</button>`).join('');",
    "document.getElementById('lang').innerHTML=`<button type=\"button\" class=\"lgb\" id=\"lgb\" aria-haspopup=\"true\" aria-expanded=\"false\" aria-label=\"${t('lang_l')}: ${LGN[L]}\" title=\"${t('lang_l')}\">${L.toUpperCase()}<svg class=\"ik\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"m6 9 6 6 6-6\"/></svg></button><div class=\"lgm\" id=\"lgm\" hidden>${LANGS.map(x=>`<button type=\"button\" data-l=\"${x}\" class=\"${L===x?'on':''}\" lang=\"${x}\"><b>${x.toUpperCase()}</b>${LGN[x]}</button>`).join('')}</div>`;")
rep("q('hlp').setAttribute('aria-label',hq);q('hlp').title=hq}","q('hlp').setAttribute('aria-label',hq);q('hlp').title=hq;q('hlp').innerHTML='?<span>'+t('hlp_l')+'</span>'}")
# Yeni etkinlik penceresi: alanlar üstten hizalanır; tarih gün, ay, yıl, süre sırasıyla iki sütunda durur
rep('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin-top:14px">\n   ${fld(TT(\'Etkinlik adı\'','<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin-top:14px;align-items:start">\n   ${fld(TT(\'Etkinlik adı\'')
fdl="${sel('fdl',[['1','1 '+TT('gün','kun','день','day')[L]],['2','2 '+TT('gün','kun','дня','days')[L]],['3','3 '+TT('gün','kun','дня','days')[L]],['4','4 '+TT('gün','kun','дня','days')[L]]],'2')}"
fy="${sel('fy',['2026','2027','2028'],(e.d||'').includes('2026')?'2026':'2027')}"
rep(fdl,'');rep(fy,fy+fdl)
rep('<span style="display:flex;gap:6px;flex-wrap:wrap">${sel(\'fd\',','<span class="evd">${sel(\'fd\',')
rep("const VER='UZ-v38';","const VER='UZ-v39';")
rep("const CHANGES=[[","const CHANGES=[['UZ-v39','25.12.2026','Organizasyon çemberi sade ve kompakt oldu; ortadaki mekân etkinliğin simülasyonunu oynatır (başlat, duraklat, hız). Sol menü yerinde durur. Dil tek düğme, ? düğmesinde Rehber yazısı. Koyu temada pencerelerdeki yazılar okunur.'],[")
open(out,'w',encoding='utf-8').write(s)
print('tamam',len(s))
