#!/usr/bin/env python3
# Organizasyon çemberi (#uz-cember). Kullanım: python3 -I cember-yamasi.py KAYNAK CIKTI
# cember.css ve cember.js dosyalarını kaynağa ekler. VER ve CHANGES'e dokunmaz (sürüm ana başlıkta verilir). İki kez uygulanmaz.
import sys,os
src,out=sys.argv[1],sys.argv[2]
H=os.path.dirname(os.path.abspath(__file__))
s=open(src,encoding='utf-8').read()
assert "V['uz-cember']" not in s,'yama zaten uygulanmış'
css=open(os.path.join(H,'cember.css'),encoding='utf-8').read()
js=open(os.path.join(H,'cember.js'),encoding='utf-8').read()
assert '</script' not in js.lower()
i=s.index('</style>');s=s[:i]+css+s[i:]
old="\nrender();ddEnh();\n</script>"
assert s.count(old)==1
s=s.replace(old,"\n"+js+"\nrender();ddEnh();\n</script>")
open(out,'w',encoding='utf-8').write(s)
print('tamam',len(s))
