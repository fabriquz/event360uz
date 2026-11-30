# Kullanım: python3 giris-yamasi.py [kaynak.html] -> giriş ekranını ekler, onizleme-giris.html üretir (kaynağa dokunmaz).
# Parolayı değiştirmek için: printf YENIPAROLA | sha256sum çıktısını giris-ust.html ve giris.js içindeki özetle değiştirin.
import json,os,sys
h=os.path.dirname(os.path.abspath(__file__));k=os.path.join(h,'..','kaynak')
s=open(sys.argv[1] if len(sys.argv)>1 else os.path.join(k,'uz.src.html')).read()
assert 'id="gk"' not in s and s.count('<div class="app">')==1
s=s.replace('<div class="app">',open(os.path.join(h,'giris-ust.html')).read()+'<div class="app">')
s=s.rstrip()+'\n'+open(os.path.join(h,'giris.js')).read()
open(os.path.join(h,'uz.src.giris.html'),'w').write(s)
s=s.replace("const c=calc();ts.textContent","const c=calc(),$=i=>document.getElementById(i);$('ts').textContent").replace(";tk.textContent",";$('tk').textContent").replace(";tp.textContent",";$('tp').textContent").replace(";tf.textContent",";$('tf').textContent").replace(";to.textContent",";$('to').textContent")
s=s.replace('/*IK*/',json.dumps(json.load(open(os.path.join(k,'ikonlar.json'))),ensure_ascii=False))
open(os.path.join(h,'onizleme-giris.html'),'w').write(s);print('ok')
