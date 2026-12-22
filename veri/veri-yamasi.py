#!/usr/bin/env python3
# UZ-v36: gerçek veri. Kullanım: python3 -I veri-yamasi.py KAYNAK CIKTI
# Örnek otel/restoran/salon/tren/acil kayıtlarını açık kaynaklardan toplanan gerçek kayıtlarla değiştirir,
# rehber kartlarını (veri.js + veri-data.json) ekler. Fiyat, kapasite, blok oda ve kişi adları örnek kalır.
import sys,os
src,out=sys.argv[1],sys.argv[2]
H=os.path.dirname(os.path.abspath(__file__))
s=open(src,encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old)
    assert c==n,(c,n,old[:90])
    s=s.replace(old,new)

# --- sürüm
rep("const VER='UZ-v35';","const VER='UZ-v36';")
rep("const CHANGES=[[","const CHANGES=[['UZ-v36','22.12.2026','Gerçek veri: örnek otel, restoran, salon, tren saati, giriş ücreti ve acil numaraların yerine açık kaynaklardan toplanan gerçek kayıtlar geldi (ad, adres, telefon, kaynak linki). Yeni rehber listeleri: 80 Özbek firması, kuruluşlar ve 2027 fuar takvimi (Firma evreni), 29 otel ve 38 restoran (Lojistik), 32 salon (Mekân), tren tarifesi ve İstanbul uçuşları (Gezi planı), acil numaralar, temsilcilikler ve hastaneler (Acil durum). Fiyat, kapasite, blok oda ve kişi adları örnek kalır; kişi verisi yoktur.'],[")

rep("works in Turkish, Uzbek, Russian and English with sample data only.","works in Turkish, Uzbek, Russian and English. Hotel, restaurant, hall, train and company directories come from public sources; people, prices and the event scenario are samples.")

# --- iletişim rolü: gerçek kayıtta genel hat
rep("ihr:{tr:'İhracat müdürü',uz:'Eksport menejeri',ru:'Менеджер по экспорту',en:'Export manager'}};","ihr:{tr:'İhracat müdürü',uz:'Eksport menejeri',ru:'Менеджер по экспорту',en:'Export manager'},gen:{tr:'Genel hat',uz:'Umumiy raqam',ru:'Общий номер',en:'Main line'}};")

# --- oteller (id, fiyat ve blok aynı; ad, yıldız, telefon, adres, web gerçek)
SR="adr:'Silk Road Samarkand · Konigil massivi, 140319'"
def sup(old_n,old_tail,new_n,ph,url,adr,srcu,star=None):
    rep(old_n,new_n)
    rep(old_tail,"role:'gen',ph:'%s',url:'%s',adr:'%s',src:'%s'}"%(ph,url,adr,srcu))
rep("n:'Registan Park Otel',city:'Samarqand',star:4","n:'Savitsky Plaza',city:'Samarqand',star:4")
rep("role:'sat',ph:'+998 66 ••• •• 21',url:'https://example.com/rezervasyon/registan-park'}","role:'gen',ph:'+998 55 705 55 55',url:'https://silkroad-samarkand.com',adr:'Silk Road Samarkand · Konigil massivi, 140319',src:'https://unwto.org/25-session-of-the-unwto-general-assembly/accomodation'}")
rep("n:'Siyob Boutique',city:'Samarqand',star:3","n:'Lia! by Minyoun Stars of Ulugbek',city:'Samarqand',star:4")
rep("role:'gm',ph:'+998 66 ••• •• 48',url:'https://example.com/rezervasyon/siyob-boutique'}","role:'gen',ph:'+998 55 705 55 55',url:'https://silkroad-samarkand.com',adr:'Silk Road Samarkand · Konigil massivi, 140319',src:'https://silkroad-samarkand.com/resort/'}")
rep("n:'Taşkent City Otel',city:'Toshkent',star:4","n:'Hilton Tashkent City',city:'Toshkent',star:0")
rep("role:'sat',ph:'+998 71 ••• •• 05',url:'https://example.com/rezervasyon/tashkent-city'}","role:'gen',ph:'—',url:'',adr:'Ukchi koʻchasi 1, 100027',src:'https://www.cvent.com/venues/th-TH/tashkent/hotel/hilton-tashkent-city/venue-a6ae862c-74e0-4c7a-906b-599d29e049d2'}")
rep("n:'Amir Temur Business',city:'Toshkent',star:5","n:'Hyatt Regency Tashkent',city:'Toshkent',star:0")
rep("role:'sat',ph:'+998 71 ••• •• 63',url:'https://example.com/rezervasyon/amir-temur-business'}","role:'gen',ph:'+998 71 207 12 34',url:'',adr:'Navoiy koʻchasi 1A',src:'https://www.hyatt.com/hyatt-regency/en-US/tasrt-hyatt-regency-tashkent/meetings'}")
rep("n:'Labi Hovuz Otel',city:'Buxoro',star:3","n:'Wyndham Bukhara',city:'Buxoro',star:0")
rep("role:'gm',ph:'+998 65 ••• •• 30',url:'https://example.com/rezervasyon/labi-hovuz'}","role:'gen',ph:'+998 55 305 00 00',url:'',adr:'Alisher Navoiy koʻchasi 8, 200100',src:'https://www.wyndhamhotels.com/wyndham/bukhara-uzbekistan/wyndham-bukhara/meetings-events/meetings'}")
rep("n:'Ichan Qalʼa Otel',city:'Xiva',star:3","n:'Farovon Khiva Hotel',city:'Xiva',star:4")
rep("role:'gm',ph:'+998 62 ••• •• 14',url:'https://example.com/rezervasyon/ichan-qala'}","role:'gen',ph:'—',url:'',adr:'Buyuk koʻchasi 1-A, Qiyot mahallasi',src:'https://www.centralasia-travel.com/en/countries/uzbekistan/hotel/khiva/farorovon-hotel-khiva'}")

# --- restoranlar
ADV='https://www.advantour.com/uzbekistan/samarkand/restaurants.htm'
rep("n:'Samarqand Saroy Restoran',city:'Samarqand',kind:T4('Akşam · Özbek mutfağı','Kechki · oʻzbek oshxonasi','Ужин · узбекская кухня','Dinner · Uzbek cuisine')","n:'Samarkand Restaurant',city:'Samarqand',kind:T4('Akşam · Özbek ve Avrupa mutfağı','Kechki · oʻzbek va Yevropa oshxonasi','Ужин · узбекская и европейская кухня','Dinner · Uzbek and European cuisine')")
rep("role:'gm',ph:'+998 66 ••• •• 37',url:'https://example.com/rezervasyon/samarqand-saroy'}","role:'gen',ph:'+998 66 233 35 91',url:'',adr:'M. Koshgʻariy koʻchasi 54 · 10:00–23:00',src:'%s'}"%ADV)
rep("n:'Bibi Xonim Choyxona',city:'Samarqand',kind:T4('Öğle · çayhane','Tushlik · choyxona','Обед · чайхана','Lunch · teahouse')","n:'Karimbek',city:'Samarqand',kind:T4('Öğle · Özbek ve Avrupa mutfağı','Tushlik · oʻzbek va Yevropa oshxonasi','Обед · узбекская и европейская кухня','Lunch · Uzbek and European cuisine')")
rep("role:'gm',ph:'+998 66 ••• •• 52',url:'https://example.com/rezervasyon/bibi-xonim'}","role:'gen',ph:'+998 66 237 77 39',url:'',adr:'Gagarin koʻchasi 194 · 08:00–23:00',src:'%s'}"%ADV)
rep("n:'Anadolu Sofrası Semerkant',city:'Samarqand',kind:T4('Öğle ve akşam · Türk mutfağı','Tushlik va kechki · turk oshxonasi','Обед и ужин · турецкая кухня','Lunch and dinner · Turkish cuisine')","n:'Platan',city:'Samarqand',kind:T4('Öğle ve akşam · Özbek ve Avrupa mutfağı','Tushlik va kechki · oʻzbek va Yevropa oshxonasi','Обед и ужин · узбекская и европейская кухня','Lunch and dinner · Uzbek and European cuisine')")
rep("role:'gm',ph:'+998 66 ••• •• 09',url:'https://example.com/rezervasyon/anadolu-sofrasi'}","role:'gen',ph:'+998 66 233 80 49',url:'',adr:'Pushkin koʻchasi 2 · 10:00–23:00',src:'%s'}"%ADV)
rep("n:'Toshkent Plov Markazi',city:'Toshkent'","n:'Plov centre (Osh markazi)',city:'Toshkent'")
rep("role:'sat',ph:'+998 71 ••• •• 44',url:'https://example.com/rezervasyon/toshkent-plov'}","role:'gen',ph:'+998 71 234 29 02',url:'',adr:'Iftixor koʻchasi 1',src:'https://www.orexca.com/uzbekistan/tashkent/restaurants.htm'}")
rep("n:'Labi Hovuz Choyxona',city:'Buxoro',kind:T4('Öğle · çayhane','Tushlik · choyxona','Обед · чайхана','Lunch · teahouse')","n:'Lyabi House',city:'Buxoro',kind:T4('Öğle · Özbek mutfağı','Tushlik · oʻzbek oshxonasi','Обед · узбекская кухня','Lunch · Uzbek cuisine')")
rep("role:'gm',ph:'+998 65 ••• •• 77',url:'https://example.com/rezervasyon/labi-hovuz-choyxona'}","role:'gen',ph:'+998 93 383 30 23',url:'',adr:'Bahouddin Naqshbandiy koʻchasi · 07:00–23:00',src:'https://www.orexca.com/uzbekistan/bukhara/restaurants.htm'}")
rep("n:'Xiva Terrace',city:'Xiva',kind:T4('Öğle · teras','Tushlik · ayvon','Обед · терраса','Lunch · terrace')","n:'Mirzaboshi',city:'Xiva',kind:T4('Öğle · milli mutfak','Tushlik · milliy oshxona','Обед · национальная кухня','Lunch · national cuisine')")
rep("role:'gm',ph:'+998 62 ••• •• 58',url:'https://example.com/rezervasyon/xiva-terrace'}","role:'gen',ph:'+998 93 569 89 89',url:'',adr:'Pahlavon Mahmud koʻchasi 1 · 11:00–24:00',src:'https://www.advantour.com/us/uzbekistan/khiva/restaurants.htm'}")

# --- tedarikçi kartı: gerçek kayıtta adres, telefon kopyala, web, kaynak
rep("""<span style="font-family:var(--f-m);font-size:.78rem;white-space:nowrap">${x.ph}</span></dd>`;
 const link=x=>`<div""","""<span style="font-family:var(--f-m);font-size:.78rem;white-space:nowrap">${x.ph}</span></dd>${x.adr?`<dt>${t('vr_adr')}</dt><dd>${x.adr}</dd>`:''}`;
 const link=x=>x.src?`<div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:12px">${x.ph!=='—'?`<button class="btn p" type="button" data-cp="${x.ph}">${ik('copy','ik-16')}${t('vr_cptel')}</button>`:''}${x.url?`<a class="btn" href="${x.url}" target="_blank" rel="noopener">${x.url.replace('https://','')}</a>`:''}<a class="btn" href="${x.src}" target="_blank" rel="noopener">${t('vr_src')}</a></div><p class="cs" style="margin-top:8px">${t('vr_mix')}</p>`:`<div""")
rep("<p class=\"cs\">${h.city} · ${'★'.repeat(h.star)} · ${t('fabrate')}","<p class=\"cs\">${cityN(h.city)} · ${h.star?'★'.repeat(h.star)+' · ':''}${t('fabrate')}")
rep("<p class=\"cs\">${r.city} · ${r.kind[L]} · ${pe('rst:'+r.id)}","<p class=\"cs\">${cityN(r.city)} · ${r.kind[L]} · ${pe('rst:'+r.id)}")
rep("h.n+' · '+'★'.repeat(h.star)+' · '+pzM(h.rate)","h.n+(h.star?' · '+'★'.repeat(h.star):'')+' · '+pzM(h.rate)")
rep("<p class=\"cs\">${t('fabrate')} · USD · örnek</p>","<p class=\"cs\">USD · ${t('vr_mix')}</p>")

# --- mekân ve salon adları
rep("makine:{n:'Registan Park Otel · Kongre salonu A',m2:420,","makine:{n:'Silk Road Samarkand Congress Centre · Diamond',m2:396,")
rep("tekstil:{n:'Taşkent City Otel · Balo salonu',m2:520,","tekstil:{n:'Hilton Tashkent City · Grand Ballroom',m2:724,")
rep("su:'Registan Park',","su:'Silk Road Samarkand',")
rep("su:'Registan Park · teknik',","su:'Silk Road Samarkand · teknik',",2)
rep("KK.field[l],'Registan Park · A']","KK.field[l],'Silk Road Samarkand · A']")
rep("${CITY4.Samarqand[l]} · Registan Park · ${p.id.toUpperCase()}","${CITY4.Samarqand[l]} · Silk Road Samarkand · ${p.id.toUpperCase()}")
rep("</b> · Registan Park · 16 Şub 2027","</b> · Silk Road Samarkand · 16 Şub 2027")
rep("lobi:T4('Otel lobisi · Registan Park','Mehmonxona lobbisi · Registan Park','Лобби отеля · Registan Park','Hotel lobby · Registan Park')","lobi:T4('Otel lobisi · Savitsky Plaza','Mehmonxona lobbisi · Savitsky Plaza','Лобби отеля · Savitsky Plaza','Hotel lobby · Savitsky Plaza')")
rep(">Registan Park · ${LOC.salon[l]}<",">Silk Road Samarkand · ${LOC.salon[l]}<")
rep("const SUPN={salon:'Registan Park Otel',","const SUPN={salon:'Silk Road Samarkand Congress Centre',")
rep("otel:'Registan Park · Silk Road Boutique',","otel:'Savitsky Plaza · Lia! by Minyoun',")
rep("ikram:'Registan Park Otel',","ikram:'Silk Road Samarkand Congress Centre',")
rep("SUPN.otel='Registan Park Otel · Siyob Boutique';","SUPN.otel='Savitsky Plaza · Lia! by Minyoun';")
# kalan 3 örnek link: ulaşım firmaları (UL) için gerçek veri toplanmadı, örnek kalır
assert s.count('Registan Park')==0 and s.count('example.com/rezervasyon')==3,('kalan',s.count('Registan Park'),s.count('example.com/rezervasyon'))

# --- tren: saatler acente tarifesinden (orexca, advantour); TAS–SKD ve BHK–TAS fiyatı 01.02.2026 tarifesi, kur 12.071 UZS
rep("— örnek sefer saatleri */","— saatler acente tarifesinden; fiyat: TAS–SKD ve BHK–TAS 01.02.2026 tarifesi (311.000 / 509.000 UZS), diğerleri örnek */")
rep("['tas-skd','Afrosiyob','Toshkent','Samarqand','07:28','09:40',24],","['tas-skd','Afrosiyob','Toshkent','Samarqand','07:21','09:51',26],")
rep("['skd-buh','Afrosiyob','Samarqand','Buxoro','08:05','09:45',19],","['skd-buh','Afrosiyob','Samarqand','Buxoro','08:31','10:14',19],")
rep("['buh-tas','Afrosiyob','Buxoro','Toshkent','15:50','19:45',33],","['buh-tas','Afrosiyob','Buxoro','Toshkent','16:11','20:31',42],")
rep("['buh-hiv','Yolcu treni','Buxoro','Xiva','13:10','19:55',16],","['buh-hiv','Yolcu treni','Buxoro','Xiva','15:45','20:25',16],")
rep("['hiv-tas','Yataklı gece treni','Xiva','Toshkent','17:20','08:10 (+1)',28],","['hiv-tas','Yataklı gece treni','Xiva','Toshkent','16:25','07:02 (+1)',28],")
rep("it:[['08:05','t','skd-buh'],['10:30','p','ark'],['11:45','p','poi'],","it:[['08:31','t','skd-buh'],['10:45','p','ark'],['12:00','p','poi'],")
rep("['15:50','t','buh-tas']","['16:11','t','buh-tas']")
rep("['11:30','m','lr'],['13:10','t','buh-hiv']","['12:30','m','lr'],['15:45','t','buh-hiv']")
rep("x.it.push(['17:20','t','hiv-tas'])","x.it.push(['16:25','t','hiv-tas'])")
rep("['T1','15.02 09:30','Taşkent gar","['T1','15.02 09:51','Taşkent gar",2)
rep("<p class=\"cs\">Afrosiyob · ${t('ticket').toLowerCase()} · örnek sefer saatleri</p>","<p class=\"cs\">Afrosiyob · ${t('ticket').toLowerCase()} · ${t('vr_trn')}</p>")

# --- giriş ücretleri (Semerkant 07.2025, UZS → USD, kur 12.071)
rep("'Registan Square'),1.5,6,","'Registan Square'),1.5,8,")
rep("'Gur-e-Amir'),1,4,","'Gur-e-Amir'),1,5,")
rep("'Bibi-Khanym Mosque'),0.75,3,","'Bibi-Khanym Mosque'),0.75,6,")
rep("'Itchan Kala'),2,12,","'Itchan Kala'),2,21,")
rep("${PL.length} · ${t('entry')} USD · örnek</p>","${PL.length} · ${t('entry')} USD · ${t('vr_fee')}</p>")

# --- acil durum
rep("const SOSN=[['103',","const SOSN=[['112',Q4('Tek acil hat','Yagona raqam','Единый номер','All emergencies')],['103',")
rep(",['104',Q4('Gaz acil','Gaz avariya','Газовая служба','Gas emergency')]];","];")
rep("Q4('Semerkant bölge çok profilli tıp merkezi','Samarqand viloyat koʻp tarmoqli tibbiyot markazi','Самаркандский областной многопрофильный медцентр','Samarkand regional multi-profile medical centre'),Q4('Otelden yaklaşık 10 dk · adres teyit edilecek','Mehmonxonadan ~10 daqiqa · manzil tekshiriladi','~10 мин от отеля · адрес уточняется','~10 min from the hotel · address to confirm')",
    "Q4('Cumhuriyet Acil Tıp Merkezi · Semerkant şubesi','Respublika shoshilinch tibbiy yordam markazi · Samarqand filiali','Республиканский центр экстренной медпомощи · Самаркандский филиал','Republican Emergency Medical Centre · Samarkand branch'),Q4('Koshgariy koʻchasi 72 · +998 66 221 45 63','Koshgariy koʻchasi 72 · +998 66 221 45 63','ул. Кошгари, 72 · +998 66 221 45 63','72 Koshgariy St · +998 66 221 45 63')")
rep("Q4('Pasaport kaybı, acil seyahat belgesi · numara teyit edilecek','Pasport yoʻqolsa · raqam tekshiriladi','Утеря паспорта · номер уточняется','Lost passport, emergency travel document · number to confirm')",
    "Q4('Puşkin Sok. 4 · consulate.samarkand@mfa.gov.tr · telefon teyit edilecek','Pushkin koʻchasi 4 · consulate.samarkand@mfa.gov.tr · telefon tekshiriladi','ул. Пушкина, 4 · consulate.samarkand@mfa.gov.tr · телефон уточняется','4 Pushkin St · consulate.samarkand@mfa.gov.tr · phone to confirm')")
rep("Q4('Konsolosluğa ulaşılamazsa','Konsullikka bogʻlanib boʻlmasa','Если консульство недоступно','If the consulate cannot be reached')",
    "Q4('Y. Gʻulomov koʻchasi 87 · +998 71 206 22 59 · konsolosluğa ulaşılamazsa','Y. Gʻulomov koʻchasi 87 · +998 71 206 22 59 · konsullikka bogʻlanib boʻlmasa','ул. Я. Гулямова, 87 · +998 71 206 22 59 · если консульство недоступно','87 Y. Gulomov St · +998 71 206 22 59 · if the consulate cannot be reached')")

# --- rehber kartları
css=open(os.path.join(H,'veri.css'),encoding='utf-8').read()
js=open(os.path.join(H,'veri.js'),encoding='utf-8').read()
data=open(os.path.join(H,'veri-data.json'),encoding='utf-8').read().strip()
assert '</script' not in data.lower() and js.count('/*VRDATA*/')==1
js=js.replace('/*VRDATA*/',data)
i=s.index('</style>');s=s[:i]+css+s[i:]
rep("\nrender();ddEnh();\n</script>","\n"+js+"\nrender();ddEnh();\n</script>")
open(out,'w',encoding='utf-8').write(s)
print('tamam',len(s))
