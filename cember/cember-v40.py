#!/usr/bin/env python3
# UZ-v40: çember ekranı sade düzene iner (etkinlik şeridi, mekân + tek yazılı halka, kutucuklar ve adımlar).
# Kullanım: python3 -I cember-v40.py KAYNAK(UZ-v39) CIKTI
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
js=rd('cember.js');assert '</script' not in js.lower()
rep(rd('eski-v39','cember.css'),rd('cember.css'))
rep(rd('eski-v39','cember.js'),js)
rep("const VER='UZ-v39';","const VER='UZ-v40';")
rep("const CHANGES=[[","const CHANGES=[['UZ-v40','25.12.2026','Organizasyon çemberi sadeleşti: üstte tek satır etkinlik şeridi, ortada mekân ve adı üstünde yazan tek halka, sağda kutucuklar ve adımlar. Çentikler, ayrı kartlar ve açıklamalar kalktı.'],[")
open(out,'w',encoding='utf-8').write(s)
print('tamam',len(s))
