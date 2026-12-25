# Önizleme: python3 -I build.py [KAYNAK]  -> kaynak + çember yaması => onizleme-cember.html (kaynağa dokunmaz)
# Bağ rotasızsa doğrudan Organizasyon çemberi açılır ve giriş parolası sorulmaz (ikisi de yalnız önizlemede).
import json,os,subprocess,sys,tempfile
h=os.path.dirname(os.path.abspath(__file__));k=os.path.join(h,'..','kaynak')
src=sys.argv[1] if len(sys.argv)>1 else os.path.join(k,'uz.src.html')
ik=os.path.join(os.path.dirname(os.path.abspath(src)),'ikonlar.json')
tmp=os.path.join(tempfile.mkdtemp(),'uz.src.html')
subprocess.check_call([sys.executable,'-I',os.path.join(h,'cember-yamasi.py'),src,tmp])
s=open(tmp,encoding='utf-8').read()
s=s.replace("const c=calc();ts.textContent","const c=calc(),$=i=>document.getElementById(i);$('ts').textContent").replace(";tk.textContent",";$('tk').textContent").replace(";tp.textContent",";$('tp').textContent").replace(";tf.textContent",";$('tf').textContent").replace(";to.textContent",";$('to').textContent")
s=s.replace('/*IK*/',json.dumps(json.load(open(ik,encoding='utf-8')),ensure_ascii=False))
old="if(!V[r])r='uz-ana';"
assert s.count(old)==1
s=s.replace(old,"if(!V[r])r=location.hash?'uz-ana':'uz-cember';")
import re
# eski kaynaklarda (UZ-v34..v36) giriş ekranı önizlemede sorulmaz; UZ-v37'de kaynaktan da kalktı
s,n=re.subn(r"<script>try\{if\(localStorage\.getItem\('e360uz-g'\)!=='[0-9a-f]{64}'\)document\.documentElement\.classList\.add\('gl'\)\}catch\(e\)\{document\.documentElement\.classList\.add\('gl'\)\}</script>",'',s,count=1);assert n in (0,1)  # UZ-v37'den beri kaynakta giriş ekranı yok
desc='event360 UZ preview of the organisation wheel: an event venue floor plan sits in the middle, a ring of six workflow sections turns around it, the event card is on the left and boxes with step lists are on the right. Pick what the event needs, follow the steps and tick them off. It works in Turkish, Uzbek, Russian and English, and uses sample event data. Light white and ice-blue look.'
s,n=re.subn(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="'+desc+'">',s,count=1);assert n==1 and len(desc)<600
s=s.replace('<title>event360 UZ</title>','<title>event360 UZ · Organizasyon çemberi (önizleme)</title>',1)
s='<!DOCTYPE html>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'+s
open(os.path.join(h,'onizleme-cember.html'),'w',encoding='utf-8').write(s);print('onizleme-cember.html',len(s))
