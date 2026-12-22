# -*- coding: utf-8 -*-
# Kullanım: python3 gen_veri.py  -> veri-data.json (veri.js içine gömülür)
# Kaynak: d1.py + d2.py (Excel ile aynı veri) + ceviri.py (4 dil sözlükleri)
import json,re,os
import d1,d2,ceviri as C
h=os.path.dirname(os.path.abspath(__file__))
D=[];DX={}
def dx(tr,tab=None,tr4=None):
    if tr4 is None:
        if tab is not None and tr in tab: tr4=[tr]+list(tab[tr])
        else: tr4=[tr]*4
    k=json.dumps(tr4,ensure_ascii=False)
    if k not in DX: DX[k]=len(D);D.append(tr4)
    return DX[k]
ST={d2.OK:0,d2.KISMI:1,d2.TEYIT:2}
def city(c):
    c=re.sub(r"\s*\(addan çıkarım\)","",c)
    c=c.replace("Toshkent (ofis), Jizzax (fabrika)","Toshkent, Jizzax")
    if c.startswith("Özbekistan geneli"): return ""
    return c
def web(w): return re.sub(r"\s*\(.*?\)","",w)
def name(n): return n.replace("(eski GM Uzbekistan)","(GM Uzbekistan)")
firma=[[name(r[0]),dx(r[1],C.SEK),city(r[2]),(dx(r[3],C.PROD) if r[3] else -1),web(r[4]),r[5],r[7],ST[r[8]]] for r in d2.FIRMA]
otel=[[r[0],r[1],(int(r[2]) if r[0] in {"Hilton Samarkand Regency (Silk Road Samarkand)","Silk Road by Minyoun (Silk Road Samarkand)","Savitsky Plaza (Silk Road Samarkand)","Lia! by Minyoun Stars of Ulugbek (Silk Road Samarkand)","Mövenpick Samarkand","Farovon Khiva Hotel","Asia Khiva Hotel","Orient Star Khiva"} and r[2] else 0),
       r[3].replace("Rowing canal (Eshkak eshish kanali), ","Eshkak eshish kanali, "),re.sub(r"\s*\(kompleks rezervasyon\)","",r[4]),re.sub(r"\s*\(etkinlik talepleri\)","",r[5]),str(r[6]),r[9],ST[r[10]]] for r in d2.OTEL]
salon=[[r[0],r[1],r[2],r[3],r[4],r[6],ST[r[7]]] for r in d2.SALON]
def hrs(s): return s.replace("17:00 sonrası","17:00+")
rest=[[re.sub(r"\s*\(medrese içi gösterili yemek\)","",r[0]),r[1],[dx(t,C.MUT) for t in r[2].split(', ')],r[3].replace(" (Buxoro Davlat Universiteti yakını)"," · Buxoro Davlat Universiteti"),r[4],hrs(r[5]),r[7],ST[r[8]]] for r in d2.REST]
def gun(s):
    b=re.sub(r"\s*\(.*\)$","",s);return dx(b,C.GUN)
tren=[[dx(r[0],C.TREN),r[1],r[2],r[3],r[4],r[5],gun(r[6]),r[7]] for r in d1.TREN]
ucus=[[r[0],dx(r[1],C.ROTA),dx(r[2],C.UCUS),r[3],r[5]] for r in d1.UCUS]
fuar=[[r[0],r[1],r[2],dx(r[3],C.FUAR),d1.SRC_FUAR] for r in d1.FUAR]
kurum=[[dx(r[0],C.KAD),dx(r[1],C.KTUR),r[2],r[3],r[4],r[6],ST[r[7]]] for r in d2.KURUM]
def atel(s): return "" if "TEYİT" in s else s.replace("Hat ","")
def aadr(s): return re.sub(r"\s*\(Büyükelçilik binası\)","",s).replace("A. Yahya Gulyamov (Y. Gʻulomov) koʻchasi","Y. Gʻulomov koʻchasi").replace("Akademik Yahya Gulyamov Sok.","Y. Gʻulomov koʻchasi").replace("Puşkin Sok. No: 4","Pushkin koʻchasi 4")
CX={"Tüm ülke":["Tüm ülke","Butun mamlakat","Вся страна","Nationwide"],"İstanbul":["İstanbul","Istanbul","Стамбул","Istanbul"],"Ankara":["Ankara","Anqara","Анкара","Ankara"]}
acil=[[dx(r[0],C.ATUR),dx(r[1],C.AAD),r[2],aadr(r[3]),atel(r[4]),r[5],r[7],(2 if "TEYİT" in r[4] else 0)] for r in d1.ACIL]
TOK=[["Balo salonu + toplantı odaları","Bal zali + majlis xonalari","Бальный зал + переговорные","Ballroom + meeting rooms"],
["Kongre Merkezi","Kongress markazi","Конгресс-центр","Congress Centre"],["Konferans salonu","Konferens-zal","Конференц-зал","Conference hall"],
["Fuar merkezi","Koʻrgazma markazi","Выставочный центр","Exhibition centre"],["Saatler kaynakta yok","Soatlar manbada yoʻq","Время в источнике не указано","Times not in source"],
["kişiye kadar","kishigacha","чел. (макс.)","people max"],["(her biri)","(har biri)","(каждый)","(each)"],["(açık hava)","(ochiq havo)","(открытая)","(outdoor)"],
["tiyatro","teatr","театр","theatre"],["kokteyl","furshet","фуршет","reception"],["yemek","banket","банкет","banquet"],["sınıf","sinf","класс","classroom"],["kişi","kishi","чел.","people"],
["Gidiş","Borish","Туда","Outbound"],["Dönüş","Qaytish","Обратно","Return"]]
out={"d":D,"c":CX,"tok":TOK,"firma":firma,"otel":otel,"salon":salon,"rest":rest,"tren":tren,"ucus":ucus,"fuar":fuar,"kurum":kurum,"acil":acil}
s=json.dumps(out,ensure_ascii=False,separators=(',',':'))
assert '</' not in s and '`' not in s
open(os.path.join(h,'veri-data.json'),'w',encoding='utf-8').write(s)
print(len(s),'bayt',{k:len(v) for k,v in out.items()})
