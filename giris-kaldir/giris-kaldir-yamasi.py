#!/usr/bin/env python3
# UZ-v37: giriş ekranı ve ekip parolası kaldırılır. Kullanım: python3 -I giris-kaldir-yamasi.py KAYNAK CIKTI
# ../giris/giris-ust.html ve ../giris/giris.js parçalarını kaynaktan tam eşleşmeyle çıkarır; VER ve CHANGES'i yazar.
# Geri eklemek için: ../giris/giris-yamasi.py (parçalar yerinde durur).
import sys,os
src,out=sys.argv[1],sys.argv[2]
H=os.path.dirname(os.path.abspath(__file__));G=os.path.join(H,'..','giris')
s=open(src,encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old)
    assert c==n,(c,n,old[:90])
    s=s.replace(old,new)
rep(open(os.path.join(G,'giris-ust.html'),encoding='utf-8').read(),'')
rep(open(os.path.join(G,'giris.js'),encoding='utf-8').read().strip()+'\n','')
for k in ('id="gk"',"e360uz-g","classList.add('gl')",'html.gl'):
    assert k not in s,k
rep("const VER='UZ-v36';","const VER='UZ-v37';")
rep("const CHANGES=[[","const CHANGES=[['UZ-v37','25.12.2026','Giriş ekranı ve ekip parolası kaldırıldı: platform doğrudan açılır. Başka hiçbir ekran değişmedi.'],[")
rep("It opens with a team password screen and works in Turkish, Uzbek, Russian and English.","It works in Turkish, Uzbek, Russian and English.")
open(out,'w',encoding='utf-8').write(s)
print('tamam',len(s))
