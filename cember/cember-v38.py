#!/usr/bin/env python3
# UZ-v38: Organizasyon çemberi ana kaynağa işlenir. Kullanım: python3 -I cember-v38.py KAYNAK CIKTI
# cember-yamasi.py'yi uygular, sonra VER, CHANGES ve arama açıklamasını yazar.
import sys,os,subprocess,tempfile
src,out=sys.argv[1],sys.argv[2]
H=os.path.dirname(os.path.abspath(__file__))
tmp=os.path.join(tempfile.mkdtemp(),'uz.src.html')
subprocess.check_call([sys.executable,'-I',os.path.join(H,'cember-yamasi.py'),src,tmp])
s=open(tmp,encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old)
    assert c==n,(c,n,old[:90])
    s=s.replace(old,new)
rep("const VER='UZ-v37';","const VER='UZ-v38';")
rep("const CHANGES=[[","const CHANGES=[['UZ-v38','25.12.2026','Yeni ekran: Organizasyon çemberi. Ortada etkinlik mekânı, çevresinde dönen altı iş başlığı; solda etkinlik kartı, sağda kutucuklar ve adımlar. Menüde Ana sayfa’nın altında. Diğer ekranlar değişmedi.'],[")
rep("on 31 screens.","on 32 screens, plus an organisation wheel: a venue plan in the middle with six workflow sections turning around it.")
open(out,'w',encoding='utf-8').write(s)
print('tamam',len(s))
