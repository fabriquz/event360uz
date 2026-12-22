# -*- coding: utf-8 -*-
OK="Kaynakta var"; KISMI="Kısmi"; TEYIT="Teyit gerekir"
S_HY="https://www.hyatt.com/hyatt-regency/en-US/tasrt-hyatt-regency-tashkent/meetings"
S_JW="https://www.marriott.com/en-us/hotels/tasjw-jw-marriott-hotel-tashkent/events"
S_HI="https://www.cvent.com/venues/th-TH/tashkent/hotel/hilton-tashkent-city/venue-a6ae862c-74e0-4c7a-906b-599d29e049d2"
S_IC="https://www.ihg.com/intercontinental/hotels/gb/en/tashkent/tasat/hoteldetail/meetings-events"
S_DT="https://www.hilton.com/en/hotels/tasdidi-doubletree-tashkent/events/"
S_AF="https://www.afisha.uz/ru/gorod/2026/11/15/business-meetings"
S_OX="https://orexca.com/uzbekistan/mice-tourism/conference_halls/tashkent.htm"
S_OXS="https://orexca.com/uzbekistan/mice-tourism/conference_halls/samarkand.htm"
S_WT="https://www.wyndhamhotels.com/en-ca/wyndham/tashkent-uzbekistan/wyndham-tashkent/meetings-events/meetings"
S_SR="https://silkroad-samarkand.com/resort/"
S_SRC="https://www.silkroad-samarkand.com/banquets-and-events/congress-centre/"
S_UN="https://unwto.org/25-session-of-the-unwto-general-assembly/accomodation"
S_MV="https://movenpick.accor.com/en/asia/uzbekistan/samarkand/movenpick-samarkand/meetings-and-events.html"
S_WB="https://www.wyndhamhotels.com/wyndham/bukhara-uzbekistan/wyndham-bukhara/meetings-events/meetings"
S_FK="https://www.centralasia-travel.com/en/countries/uzbekistan/hotel/khiva/farorovon-hotel-khiva"
S_AK="https://www.centralasia-travel.com/en/countries/uzbekistan/hotel/khiva?hid=53"
SRADR="Rowing canal (Eshkak eshish kanali), Konigil massivi, 140319"
SRTEL="+998 55 705 55 55 (kompleks rezervasyon)"
SRWEB="reservations@silkroad-samarkand.com · silkroad-samarkand.com"
# otel, şehir, yıldız, adres, telefon, e-posta/web, oda, en büyük salon, not, kaynak, durum
OTEL=[
 ("Hyatt Regency Tashkent","Toshkent","5","Navoiy koʻchasi 1A","+998 71 207 12 34","tashkent.regency@hyatt.com","","Ballroom 844 m² · 800 kişi (tiyatro), 460 (yemek)","7 toplantı alanı; toplam 2.300 m² üzeri etkinlik alanı.",S_HY,OK),
 ("JW Marriott Hotel Tashkent","Toshkent","5","Botir Zokirov koʻchasi 5-7, 100013","+998 55 000 07 77","","","Grand Ballroom 820 m² · 600 kişi (tiyatro), 450 (yemek)","6 etkinlik salonu + 6 küçük oda.",S_JW,OK),
 ("Hilton Tashkent City","Toshkent","5","Ukchi koʻchasi 1, 100027","","","258","Grand Ballroom ~724 m² · 500 kişi (tiyatro), 400 (yemek)","5 adet 140 m² Tashkent salonu (100'er kişi). Havalimanına ~7 km. Telefon kaynakta yok.",S_HI,KISMI),
 ("InterContinental Tashkent","Toshkent","5","","","tashkent@ihg.com (etkinlik talepleri)","","Ballroom 820 m² · 900 kişiye kadar (ikiye bölünür)","Amudaryo ve Sirdaryo salonları 290'ar kişi, üçe bölünür. Adres ve telefon kaynakta yok.",S_IC,KISMI),
 ("DoubleTree by Hilton Tashkent","Toshkent","4","Maxtumquli koʻchasi 120, 100047","","","165","Grand Ballroom 341 m² · 300 kişi (tiyatro), 250 (yemek)","16 farklı salon düzeni. Yerel telefon kaynakta yok.",S_DT,KISMI),
 ("Wyndham Tashkent","Toshkent","4","Amir Temur koʻchasi","+998 78 120 37 00","","","10–500 kişi (orexca listesi)","5 etkinlik alanı.",S_WT,KISMI),
 ("Swissôtel Tashkent","Toshkent","5","Shahrisabz tor koʻchasi","","","","700 m² · 450 kişiye kadar","Toplam 10 toplantı alanı. İletişim kaynakta yok.",S_AF,KISMI),
 ("Radisson Blu Hotel, Tashkent","Toshkent","4","Amir Temur shoh koʻchasi","","","","25–250 kişi; Turquoise 70 kişi (tiyatro)","3 salon. İletişim kaynakta yok.",S_AF,KISMI),
 ("Crowne Plaza Tashkent","Toshkent","5","Zulfiyaxonim koʻchasi","","","","Davan salonu 100 kişiye kadar","İkiye bölünür. İletişim kaynakta yok.",S_AF,KISMI),
 ("International Hotel Tashkent","Toshkent","5","","","","","25–500 kişi","6 konferans salonu. İletişim kaynakta yok.",S_OX,KISMI),
 ("Lotte City Hotel Tashkent Palace","Toshkent","4","","","","","15–120 kişi","3 konferans salonu + 1 ziyafet salonu. İletişim kaynakta yok.",S_OX,KISMI),
 ("Hilton Samarkand Regency (Silk Road Samarkand)","Samarqand","5",SRADR,SRTEL,SRWEB,"","Kongre Merkezi yanında","Kompleks toplam ~1.200 oda. Kongre merkezine 400 m.",S_SR,OK),
 ("Silk Road by Minyoun (Silk Road Samarkand)","Samarqand","5",SRADR,SRTEL,SRWEB,"241","Kongre Merkezi yanında","22 katlı. 2023 etkinlik fiyatı: standart oda 230 EUR/gece (KDV ve kahvaltı dahil). Güncel fiyat istenmeli.",S_UN,OK),
 ("Savitsky Plaza (Silk Road Samarkand)","Samarqand","4",SRADR,SRTEL,SRWEB,"","Kongre Merkezi yanında","2023 etkinlik fiyatı: standart oda 160–165 EUR/gece. Güncel fiyat istenmeli.",S_UN,OK),
 ("Lia! by Minyoun Stars of Ulugbek (Silk Road Samarkand)","Samarqand","4",SRADR,SRTEL,SRWEB,"","Kongre Merkezi yanında","",S_SR,OK),
 ("Hilton Garden Inn Samarkand Afrosiyob (Silk Road Samarkand)","Samarqand","",SRADR,SRTEL,SRWEB,"","Kongre Merkezi yanında","Yıldız sayısı kaynakta yok.",S_SR,KISMI),
 ("Hilton Garden Inn Samarkand Sogd (Silk Road Samarkand)","Samarqand","",SRADR,SRTEL,SRWEB,"","Kongre Merkezi yanında","Yıldız sayısı kaynakta yok.",S_SR,KISMI),
 ("Mövenpick Samarkand","Samarqand","5","Shohruh Mirzo koʻchasi 53, 140100","+998 55 703 08 08","HC076-SL@accor.com","","Toplantı salonları var; kapasite kaynakta yok","Şehir merkezi. Rezervasyon sitelerinde eski adı Registan Plaza olarak geçiyor (benim çıkarımım; orexca Registan Plaza için 2 salon, 12–150 kişi yazıyor).",S_MV,KISMI),
 ("Grand Hotel Sogdiana","Samarqand","","","","","","40–150 kişi","1 konferans salonu. İletişim kaynakta yok.",S_OXS,KISMI),
 ("Asia Samarkand","Samarqand","","","","","","40–100 kişi","1 konferans salonu. İletişim kaynakta yok.",S_OXS,KISMI),
 ("Orient Star Samarkand","Samarqand","","","","","","36–80 kişi","1 konferans salonu. İletişim kaynakta yok.",S_OXS,KISMI),
 ("Konstantin","Samarqand","","","","","","24–80 kişi","1 konferans salonu. İletişim kaynakta yok.",S_OXS,KISMI),
 ("Emirhan","Samarqand","","","","","","30–50 kişi","1 konferans salonu. İletişim kaynakta yok.",S_OXS,KISMI),
 ("Grand Samarkand","Samarqand","","","","","","20–50 kişi","1 konferans salonu. İletişim kaynakta yok.",S_OXS,KISMI),
 ("Wyndham Bukhara","Buxoro","4","Alisher Navoiy koʻchasi 8, 200100","+998 55 305 00 00","","212","300 kişi (yemek düzeni)","Toplam 1.047 m² etkinlik alanı. Konferans kapasitesi sayfada çelişkili (70 ve 250).",S_WB,OK),
 ("Mercure Bukhara Old Town","Buxoro","","","","","","","Otel listelerde var; adres, telefon ve salon bilgisi alınamadı.","https://www.northstarmeetingsgroup.com/Meeting-Event-Venues/Bukhara-Uzbekistan/Convention-Hotel/Mercure-Bukhara-Old-Town-p58392946",TEYIT),
 ("Farovon Khiva Hotel","Xiva","4","Buyuk koʻchasi 1-A, Qiyot mahallasi","","","106","Konferans salonu 700 kişi","3 restoran. Otel telefonu kaynakta yok.",S_FK,KISMI),
 ("Asia Khiva Hotel","Xiva","4","Yakubov koʻchasi","","","127","Konferans salonu 60 kişi (sayfada 40 da yazıyor)","Otel telefonu kaynakta yok.",S_AK,KISMI),
 ("Orient Star Khiva","Xiva","3","","","","","","Otel listelerde var; ayrıntı alınamadı.","https://www.goldenpages.uz/en/company/?Id=41046",TEYIT),
]
# mekan, şehir, salon, alan m2, kapasite, not, kaynak, durum
SALON=[
 ("Silk Road Samarkand Kongre Merkezi","Samarqand","Grand Hall",3500,"3.000 kişi","Kongre merkezi toplam 18.000 m² etkinlik alanı. Tel +998 55 705 55 55 · sales@silkroad-samarkand.com",S_SRC,OK),
 ("Silk Road Samarkand Kongre Merkezi","Samarqand","Ballroom",796,"760 kişi","",S_SRC,OK),
 ("Silk Road Samarkand Kongre Merkezi","Samarqand","Diamond",396,"60–400 kişi","",S_SRC,OK),
 ("Silk Road Samarkand Kongre Merkezi","Samarqand","Zircon",300,"150 kişi","",S_SRC,OK),
 ("Silk Road Samarkand Kongre Merkezi","Samarqand","Agate",185,"20–80 kişi","",S_SRC,OK),
 ("Silk Road Samarkand Kongre Merkezi","Samarqand","Crystal · Ruby · Sapphire (her biri)",93,"24–80 kişi","",S_SRC,OK),
 ("Silk Road Samarkand Kongre Merkezi","Samarqand","Lazurite · Topaz (her biri)",92,"24–80 kişi","",S_SRC,OK),
 ("Silk Road Samarkand Kongre Merkezi","Samarqand","Amber",92,"18 kişi","",S_SRC,OK),
 ("Hyatt Regency Tashkent","Toshkent","Ballroom",844,"800 tiyatro · 600 kokteyl · 460 yemek","",S_HY,OK),
 ("Hyatt Regency Tashkent","Toshkent","Regency Terrace (açık hava)",1193,"800 kişi","",S_HY,OK),
 ("Hyatt Regency Tashkent","Toshkent","Samarkand + Lounge",152,"150 kişi","",S_HY,OK),
 ("Hyatt Regency Tashkent","Toshkent","Fergana",135,"110 kişi","",S_HY,OK),
 ("Hyatt Regency Tashkent","Toshkent","Bukhara",120,"100 kişi","",S_HY,OK),
 ("Hyatt Regency Tashkent","Toshkent","Tashkent",110,"75 kişi","",S_HY,OK),
 ("Hyatt Regency Tashkent","Toshkent","Boardroom",68,"20 kişi","",S_HY,OK),
 ("JW Marriott Hotel Tashkent","Toshkent","Grand Ballroom",820,"600 tiyatro · 280 sınıf · 450 yemek · 700 kokteyl","",S_JW,OK),
 ("JW Marriott Hotel Tashkent","Toshkent","Turquoise",110,"80 tiyatro · 45 sınıf · 30 U","",S_JW,OK),
 ("JW Marriott Hotel Tashkent","Toshkent","Onyx",91,"70 tiyatro · 30 sınıf · 25 U","",S_JW,OK),
 ("JW Marriott Hotel Tashkent","Toshkent","Lazuli",65.5,"40 tiyatro · 25 sınıf · 25 U","",S_JW,OK),
 ("Hilton Tashkent City","Toshkent","Grand Ballroom",724,"500 tiyatro · 220 sınıf · 400 yemek · 80 U","Alan fit kareden çevrildi (7.790 sq ft).",S_HI,OK),
 ("Hilton Tashkent City","Toshkent","Tashkent 1–5 (her biri)",140,"100 tiyatro · 63 sınıf · 60 yemek · 30 U","",S_HI,OK),
 ("InterContinental Tashkent","Toshkent","Ballroom",820,"900 kişiye kadar","İki adet 410 m² salona bölünür.",S_IC,OK),
 ("InterContinental Tashkent","Toshkent","Amudaryo",288,"290 kişi","Üç adet 96 m² odaya bölünür (alan benim toplamım).",S_IC,OK),
 ("InterContinental Tashkent","Toshkent","Sirdaryo",288,"290 kişi","Üç adet 96 m² odaya bölünür (alan benim toplamım).",S_IC,OK),
 ("InterContinental Tashkent","Toshkent","Istanbul","","120 kişi","Alan kaynakta yok.",S_IC,OK),
 ("DoubleTree by Hilton Tashkent","Toshkent","Grand Ballroom",341,"300 tiyatro · 250 yemek","",S_DT,OK),
 ("DoubleTree by Hilton Tashkent","Toshkent","Uranus-Saturn-Neptune",251,"210 tiyatro · 170 yemek","",S_DT,OK),
 ("DoubleTree by Hilton Tashkent","Toshkent","Jupiter / Neptune / Saturn / Uranus (her biri)",87,"70 tiyatro · 48 yemek","",S_DT,OK),
 ("Central Asian Expo Uzbekistan (CAEx)","Toshkent","Fuar merkezi","","","Milliy bogʻ koʻchasi 1, Mirzo Ulugʻbek tumani, 100037 · caexuzbekistan.com · Pzt–Cmt 09:00–19:00. Alan ve telefon kaynakta yok.","https://www.goldenpages.uz/company/?Id=107592",KISMI),
 ("Uzexpocentre","Toshkent","Fuar merkezi","","","Amir Temur koʻchasi 107, 100084. Kaynak 2021 tarihli; alan ve telefon yok.","https://www.jetro.go.jp/en/database/j-messe/center/uzbekistan.html",KISMI),
 ("Farovon Khiva Hotel","Xiva","Konferans salonu","","700 kişi","",S_FK,OK),
 ("Wyndham Bukhara","Buxoro","Balo salonu + toplantı odaları",1047,"300 kişi (yemek)","Alan tüm salonların toplamı.",S_WB,OK),
]
S_RS="https://www.advantour.com/uzbekistan/samarkand/restaurants.htm"
S_RT="https://www.advantour.com/us/uzbekistan/tashkent/restaurants.htm"
S_RT2="https://www.orexca.com/uzbekistan/tashkent/restaurants.htm"
S_RB="https://www.orexca.com/uzbekistan/bukhara/restaurants.htm"
S_RK="https://www.advantour.com/us/uzbekistan/khiva/restaurants.htm"
N16="Kaynak sayfası 2016'da güncellenmiş; telefon ve saat eskimiş olabilir."
# ad, şehir, mutfak, adres, telefon, saat, not, kaynak, durum
REST=[
 ("Platan","Samarqand","Özbek, Avrupa","Pushkin koʻchasi 2","+998 66 233 80 49","10:00–23:00","",S_RS,OK),
 ("Karimbek","Samarqand","Özbek, Avrupa","Gagarin koʻchasi 194","+998 66 237 77 39","08:00–23:00","",S_RS,OK),
 ("Old City","Samarqand","Özbek, Avrupa, vejetaryen","A. Jomiy koʻchasi 100/1","+998 90 657 80 20","10:00–23:00","",S_RS,OK),
 ("Muborak-opa","Samarqand","Özbek","Turon koʻchasi 16","+998 66 237 46 21","","",S_RS,OK),
 ("Samarkand Restaurant","Samarqand","Özbek, Avrupa","M. Koshgʻariy koʻchasi 54","+998 66 233 35 91","10:00–23:00","",S_RS,OK),
 ("Istiqlol","Samarqand","Avrupa, milli","Amir Temur koʻchasi 101","+998 90 250 81 11 · +998 91 550 81 11","11:00–23:00","",S_RS,OK),
 ("New Arbat","Samarqand","Avrupa, milli","Mirzo Ulugʻbek koʻchasi 142a","+998 90 250 81 11 · +998 91 550 81 11","11:00–23:00","Istiqlol ile aynı telefon.",S_RS,OK),
 ("Khan Atlas","Samarqand","Avrupa, milli","Mahmud Koshgʻariy koʻchasi 92","+998 90 602 40 60 · +998 66 233 18 31","12:00–23:00","",S_RS,OK),
 ("Sogdiana Cafe","Samarqand","Avrupa, İtalyan, Gürcü","Alisher Navoiy koʻchasi 62","+998 97 926 00 08","07:30–23:30","",S_RS,OK),
 ("Boulevard Restaurant & Bakery","Samarqand","Avrupa, uluslararası","Universitet xiyoboni 1","+998 93 341 01 01","09:00–00:00","",S_RS,OK),
 ("Emirhan Restaurant","Samarqand","Özbek, Avrupa","Mahmudjonov koʻchasi 1/18","+998 88 891 60 00","11:00–23:00","",S_RS,OK),
 ("Shakhnoza National House","Samarqand","Özbek","Dam Ariq koʻchasi 101","+998 97 915 24 44","10:00–22:00","",S_RS,OK),
 ("Caravan","Toshkent","Özbek, Türk, Avrupa","Abdulla Qahhor koʻchasi 22","+998 71 150 75 55","11:00–02:00","",S_RT,OK),
 ("Afsona","Toshkent","Özbek","Ukchi koʻchasi 4","+998 71 252 56 81","11:00–23:00","Hilton Tashkent City'ye yakın (aynı sokak).",S_RT,OK),
 ("Hilol-house","Toshkent","Geleneksel Özbek","Olmazor tumani, 1-Umid tor koʻchasi 30/1","+998 97 411 59 54","10:00–23:00","",S_RT,OK),
 ("Tandiriy","Toshkent","Özbek, tandır","Furqat koʻchasi 2A, Tashkent City Boulevard","+998 88 100 22 55","10:00–23:00","",S_RT,OK),
 ("LALI","Toshkent","Özbek","Yunusobod tumani, Markaz-5, 57B","+998 50 333 57 57","11:00–00:00","",S_RT,OK),
 ("Plov Lounge & Banquet Hall","Toshkent","Doğu ve Avrupa","Abdulla Qodiriy koʻchasi 25","","12:00–23:00","Ziyafet salonu var; kapasite kaynakta yok.",S_RT,KISMI),
 ("Plov centre (Osh markazi)","Toshkent","Özbek pilav","Iftixor koʻchasi 1","+998 71 234 29 02","","Büyük gruplar için pilav evi. "+N16,S_RT2,KISMI),
 ("Sim Sim","Toshkent","Özbek, Avrupa","Muqimiy koʻchasi 15","+998 71 253 54 34","09:00–00:00",N16,S_RT2,KISMI),
 ("Efendi","Toshkent","Türk","Sodiq Azimov koʻchasi 79A","+998 71 233 15 02","09:00–22:00",N16,S_RT2,KISMI),
 ("Old Bukhara","Buxoro","Özbek","Samarqand koʻchasi 3","+998 90 185 70 77","11:00–00:00","",S_RB,OK),
 ("Ayvan","Buxoro","Avrupa","Husainov koʻchasi 7","+998 50 706 22 44","12:00–22:30","",S_RB,OK),
 ("JAM","Buxoro","Özbek","Xoʻja Kuchkor koʻchasi 4","+998 93 657 93 39","10:00–00:00","",S_RB,OK),
 ("Doston House","Buxoro","Özbek","Kokil Kalon koʻchasi 5","+998 91 445 27 55","12:00–21:00","Önceden rezervasyon şart.",S_RB,OK),
 ("Laziz House","Buxoro","Özbek","Xoʻja Porso koʻchasi","+998 98 774 47 47","12:00–22:00","Önceden rezervasyon şart.",S_RB,OK),
 ("Minzifa","Buxoro","Özbek","Xoʻja Rushnoi koʻchasi 6","+998 93 960 23 26","11:00–23:00","",S_RB,OK),
 ("Shafran","Buxoro","Özbek, Avrupa","Navoiy shoh koʻchasi (Buxoro Davlat Universiteti yakını)","+998 65 223 65 00","09:00–23:00","",S_RB,OK),
 ("Chinor","Buxoro","Özbek","4-mikrorayon, Qayum Murtazoyev koʻchasi","+998 93 105 99 01","10:00–23:00","Büyük etkinlik yapılabiliyor.",S_RB,OK),
 ("Lyabi House","Buxoro","Özbek","Bahouddin Naqshbandiy koʻchasi","+998 93 383 30 23","07:00–23:00","",S_RB,OK),
 ("Nadir Divan-Begi (medrese içi gösterili yemek)","Buxoro","Özbek","Lyabi-Hauz, Nodir Devonbegi madrasasi","","17:00 sonrası","Rezervasyon medresede yapılır.",S_RB,KISMI),
 ("Mavrigi","Buxoro","Özbek, Avrupa","Gavkushon koʻchasi 25","+998 90 612 88 08","09:00–23:30","",S_RB,OK),
 ("Osh Mo Salah","Buxoro","Özbek pilav","Sulaymon Murodov koʻchasi 92","+998 97 300 00 20","11:00–16:00","Yalnız öğle.",S_RB,OK),
 ("Kofteci Ramiz","Buxoro","Türk","Alisher Navoiy koʻchasi 8","+998 93 935 44 44","11:00–22:30","Wyndham Bukhara ile aynı sokak.",S_RB,OK),
 ("Zaytoon","Buxoro","Akdeniz","Zulfiya koʻchasi 11","+998 90 416 15 15","09:00–23:00","",S_RB,OK),
 ("Art Restaurant (Olloqulixon madrasasi)","Xiva","Özbek","Ichan-Qalʼa, Olloqulixon madrasasi","+998 62 375 24 55","","",S_RK,OK),
 ("Zarafshon","Xiva","Özbek","Pahlavon Mahmud koʻchasi 44","+998 91 434 98 17","","",S_RK,OK),
 ("Mirzaboshi","Xiva","Milli","Pahlavon Mahmud koʻchasi 1","+998 93 569 89 89 · +998 98 577 89 88","11:00–24:00","",S_RK,OK),
]
S_GS="https://www.saigatours.com/article/samarkand-increases-entry-fees"
S_GK="https://khivaguide.uz/places/ichan-kala/"
S_GT="https://stantours.uz/uzbekistan/uzbekistan-entrance-fees-for-sights"
NY="Yaklaşık dolar aralığı; kaynak tarihsiz. Gişede teyit edin."
# yer, şehir, giriş ücreti, para birimi, not, kaynak, durum
GEZI=[
 ("Registan","Samarqand",100000,"UZS","Yabancı ziyaretçi ücreti, Temmuz 2025 zammı (öncesi 65.000). Akşam ışık gösterisi ücretsiz: yazın ~21:00, kışın ~19:00.",S_GS,OK),
 ("Gur-Emir (Amir Temur türbesi)","Samarqand",65000,"UZS","Temmuz 2025 (öncesi 50.000).",S_GS,OK),
 ("Bibi-Hanım Camii","Samarqand",75000,"UZS","Temmuz 2025 (öncesi 50.000).",S_GS,OK),
 ("Şah-ı Zinde","Samarqand",50000,"UZS","Temmuz 2025 (öncesi 15.000).",S_GS,OK),
 ("Uluğ Bey Rasathanesi","Samarqand",40000,"UZS","Temmuz 2025 (öncesi 25.000).",S_GS,OK),
 ("Hz. Danyal Türbesi","Samarqand",30000,"UZS","Temmuz 2025 (öncesi 20.000).",S_GS,OK),
 ("İslam Kerimov Türbesi","Samarqand",15000,"UZS","Avlu ücretsiz; türbe içi ücretli.",S_GS,OK),
 ("Siyob Pazarı","Samarqand",0,"UZS","Ücretsiz.",S_GS,OK),
 ("İçan-Kale birleşik bilet","Xiva",250000,"UZS","Yaklaşık fiyat (~20 USD), 2 gün geçerli, anıtların çoğunu kapsar. Kapılar ~08:00–20:00, gişe ~09:00. Batı (Ota-Darvoza) ve Doğu (Polvon) kapısında satılır; nakit veya kart. Sayfa Kasım 2026 tarihli.",S_GK,OK),
 ("Ark Kalesi","Buxoro","4–6","USD",NY,S_GT,KISMI),
 ("Poi-Kalyan külliyesi","Buxoro","2–4","USD",NY,S_GT,KISMI),
 ("Samani Türbesi","Buxoro","2–4","USD",NY,S_GT,KISMI),
 ("Çor-Minor","Buxoro","2–3","USD",NY,S_GT,KISMI),
 ("Lyabi-Hauz","Buxoro",0,"USD","Ücretsiz.",S_GT,KISMI),
 ("Hast İmam külliyesi","Toshkent","2–5","USD",NY,S_GT,KISMI),
 ("Amir Temur Müzesi","Toshkent","3–5","USD",NY,S_GT,KISMI),
 ("Devlet Tarih Müzesi","Toshkent","4–6","USD",NY,S_GT,KISMI),
 ("Taşkent TV Kulesi","Toshkent","10–15","USD",NY,S_GT,KISMI),
 ("Çorsu Pazarı","Toshkent",0,"USD","Ücretsiz.",S_GT,KISMI),
]
S_TX="https://kohantextilejournal.com/top-textile-companies-uzbekistan/"
S_SM="https://uzsm.uz/en/investorlar-diqqatiga/products-for-export"
S_CT="https://files.acquia.undp.org/public/migration/uz/catalogue_eng_web.pdf"
S_WK="https://en.wikipedia.org/wiki/List_of_companies_of_Uzbekistan"
S_DB="https://www.dnb.com/business-directory/company-information.food_manufacturing.uz.html"
NT="Dergi listesi (2022, sayfa 2026'da güncellenmiş)."
NS="Yapı Malzemeleri Sanayi Birliği ihracat listesi."
NC="Özbekistan ihracat ürünleri kataloğu, 2019 (Yatırım ve Dış Ticaret Bakanlığı + UNDP)."
ND="Dun & Bradstreet gıda üreticileri dizini; yalnız ad ve şehir."
# firma, sektör, şehir/bölge, ürün, web, kurumsal telefon, not, kaynak, durum
FIRMA=[
 ("Uztex Group","Tekstil","Özbekistan geneli (13 fabrika)","İplik, örme kumaş, triko, çorap, havlu","uztexgroup.uz","",NT,S_TX,OK),
 ("Uz Cotton Group","Tekstil","","Pamuklu kumaş, dokusuz kumaş, giyim","uzcottongroup.uz","","~1.155 çalışan, 45+ ülkeye ihracat. "+NT,S_TX,OK),
 ("Daka-Tex","Tekstil","","Örme ürün, iplik, boyalı ve baskılı kumaş","dakatex.uz","",NT,S_TX,OK),
 ("Global Textile","Tekstil","Fargʻona, Toshkent","İplik","global-textile.uz","",NT,S_TX,OK),
 ("BCT (Bukhara Cotton Textile)","Tekstil","Buxoro","Kumaş, giyim, denim","bctdenim.com","",NT,S_TX,OK),
 ("Classtex","Tekstil","","Örme kumaş, boya ve apre","classtex.uz","",NT,S_TX,OK),
 ("Gurlan Global","Tekstil","","Pamuklu hazır giyim","gurlanglobalteks.uz","","2020'de kuruldu, ağırlıkla ihracat. "+NT,S_TX,OK),
 ("Alliance Textile","Tekstil","Özbekistan geneli","Gazlı bez, ring ve open-end pamuk ipliği","alliancetextile.uz","",NT,S_TX,OK),
 ("Indorama Kokand Textile","Tekstil","Qoʻqon","Penye ve karde pamuk ipliği","indorama.uz","",NT,S_TX,OK),
 ("POSCO International Textile","Tekstil","Fargʻona, Buxoro","Pamuklu kumaş, iplik","en.poscointltex.com","","4 fabrika. "+NT,S_TX,OK),
 ("Deniz Teks","Tekstil","Toshkent (ofis), Jizzax (fabrika)","Erkek ve kadın giyim","denizteks.uz","",NT,S_TX,OK),
 ("SamRafoatTekstil (ParisaHome)","Tekstil","","Havlu","parisahome.com","","~9.000 ton/yıl, 15+ ülkeye ihracat. "+NT,S_TX,OK),
 ("Hajtex Group","Tekstil","Gʻijduvon, Buxoro","Pamuk ipliği, örme ve dokuma kumaş, triko","hajtex.com","",NT,S_TX,OK),
 ("Bukhara Azteks / Amirtex","Tekstil","Buxoro","Triko, özel marka üretim","aztex.uz","","~1,2 milyon adet/ay. "+NT,S_TX,OK),
 ("Bonito Group","Tekstil","Toshkent","Çocuk triko giyim","bonito.uz","","~1.500 çalışan. "+NT,S_TX,OK),
 ("Elegant Garment Textile","Tekstil","Olmaliq, Toshkent viloyati","Triko, tişört, hafif dokuma giyim","elegantgarment.uz","","~30.000 adet/gün. "+NT,S_TX,OK),
 ("Dinar Textile (Dinar Group)","Tekstil","Andijon","Triko, kumaş","dinar-group.com","",NT,S_TX,OK),
 ("Ellada Textile","Tekstil","Andijon","Triko, iç giyim, pijama","elladatextile.uz","",NT,S_TX,OK),
 ("Saff Textile","Tekstil","","Örme kumaş, boyalı triko","saff.uz","","7.200 ton kumaş/yıl. "+NT,S_TX,OK),
 ("Navbahor Textile (BHR)","Tekstil","Navoiy","İplik, kumaş, giyim","bhr.uz","","2.000+ çalışan. "+NT,S_TX,OK),
 ("Arta Textile (ARTATEX)","Tekstil","","Kadın, erkek, çocuk giyim","artatex.uz","",NT,S_TX,OK),
 ("Knauf Gips Buxoro","Yapı malzemeleri","Kogon, Buxoro","Alçı levha (standart ve neme dayanıklı)","knauf.uz","+998 65 522 63 29",NS,S_SM,OK),
 ("Buxorogips (Knauf)","Yapı malzemeleri","Kogon, Buxoro","Kuru yapı karışımları","knauf.uz","+998 65 522 63 29",NS,S_SM,OK),
 ("Ales-Polizol Sintez","Yapı malzemeleri","Toshkent","Çatı membranı (Polizol, Bikrom, Folgoizol)","alespoliizol.net","+998 71 253 49 53",NS,S_SM,OK),
 ("Panelplast","Yapı malzemeleri","Toshkent","Sandviç panel, yalıtım, polistiren blok","panelplast.net","+998 71 253 49 53",NS,S_SM,OK),
 ("Osiyo Granit","Yapı malzemeleri","Toshkent","Mermer ve granit kaplama","osiyogranit.com","",NS,S_SM,OK),
 ("Mayda Tosh Technology","Yapı malzemeleri","Toshkent","Dekoratif plaka, mermer aglomera, kuvars","","",NS,S_SM,OK),
 ("Best Metall Constructions","Yapı malzemeleri","Zangiota, Toshkent viloyati","Seramik karo, lavabo, klozet","","+998 71 250 92 91",NS,S_SM,OK),
 ("Moderna Ceramic Industries Fergana","Yapı malzemeleri","Fargʻona","Dekoratif seramik karo","","",NS,S_SM,OK),
 ("Oxangaronshifer","Yapı malzemeleri","Ohangaron, Toshkent viloyati","Asbestli çimento levha, boru","shifer.uz","+998 70 645 39 99",NS,S_SM,OK),
 ("Oxangaronsement","Yapı malzemeleri","Ohangaron, Toshkent viloyati (addan çıkarım)","Portland ve cüruflu çimento","","",NC,S_CT,OK),
 ("Ande Polic","Yapı malzemeleri","Andijon","Alüminyum kompozit panel (ALCOPON)","","",NS,S_SM,OK),
 ("Osiyo Batareya (Asiyaplast)","Yapı malzemeleri","Toshkent","PP ve PVC boru, ek parça, PVC panel","asiyaplast.uz","+998 71 228 07 20",NS,S_SM,OK),
 ("Ideal Inter Plast","Yapı malzemeleri","Toshkent","Sıcak ve soğuk su borusu, ek parça","ideal-plast.uz","",NS,S_SM,OK),
 ("Mega Invest Industrial","Yapı malzemeleri","Toshkent","Bazalt donatı","bazalt.uz","+998 71 147 44 77",NS,S_SM,OK),
 ("Premium Stone Service","Yapı malzemeleri","Toshkent","Mozaik karo","","",NS,S_SM,OK),
 ("Guliston Standart Stroy Servis","Yapı malzemeleri","Buxoro","Mermer-polimer duş teknesi, küvet","","",NS,S_SM,OK),
 ("Olmaliq Gʻishtchisi","Yapı malzemeleri","","Delikli tuğla","","",NS,S_SM,OK),
 ("Leading Force Company","Ambalaj","Toshkent","Logolu polietilen poşet","","+998 71 237 10 06",NS,S_SM,OK),
 ("Artel Electronics","Elektrik ve beyaz eşya","Toshkent","Buzdolabı, TV, ocak, çamaşır makinesi, klima","","","2011'de kuruldu; ihracat: buzdolabı 58 mn $, TV 52 mn $.",S_WK,OK),
 ("Oʻzelektroapparat-Electroshield","Elektrik ve beyaz eşya","Toshkent","Güç ekipmanı (pano, şalt)","","","1941'de kuruldu.",S_WK,OK),
 ("Uzerae Cable","Elektrik ve kablo","Navoiy","Otomotiv kablosu, akü kablo demeti","uzeraecable.uz","",NC,S_CT,OK),
 ("Jizzax Akkumulyator Zavodi","Elektrik ve kablo","Jizzax","Kurşun-asit marş aküsü","daz.uz","",NC,S_CT,OK),
 ("Olmaliq KMK (Almalyk MMC)","Maden ve metal","Olmaliq, Toshkent viloyati","Bakır boru, çubuk, tel, çinko oksit, rafine bakır","agmk.uz","",NC,S_CT,OK),
 ("Navoiy KMK (NMMC)","Maden ve metal","Navoiy","Altın, uranyum, takım tezgâhı","ngmk.uz","",NC,S_CT,OK),
 ("Oʻzmetkombinat (Uzbek Steel)","Maden ve metal","Bekobod, Toshkent viloyati","İnşaat demiri, hadde çelik, öğütme bilyesi, bazalt yalıtım, kaynak elektrodu","uzbeksteel.uz (e-posta alan adından)","",NC,S_CT,OK),
 ("UzAuto Motors (eski GM Uzbekistan)","Otomotiv","Asaka, Andijon","Binek ve hafif ticari araç","","","Güncel ad benim bilgim; katalogda GM Uzbekistan geçiyor.",S_CT,KISMI),
 ("SamAuto","Otomotiv","Samarqand","Otobüs ve kamyon (Isuzu tabanlı)","","",NC,S_CT,OK),
 ("MAN Auto-Uzbekistan","Otomotiv","Samarqand","Çekici, damperli kamyon","","",NC,S_CT,OK),
 ("UzAuto Trailer","Otomotiv","Toshkent","Damper, yarı römork, frigorifik römork","uzautotrailer.uz","",NC,S_CT,OK),
 ("UZ-Tong Heung","Otomotiv yan sanayi","Andijon","Araç koltuğu","uzth.uz","",NC,S_CT,OK),
 ("UZ-Koram","Otomotiv yan sanayi","Andijon","Tampon, kapı kaplaması","uzkoram.uz","",NC,S_CT,OK),
 ("UZ Dong Won","Otomotiv yan sanayi","Asaka, Andijon","Egzoz sistemi, pres parça","uzdwn.uz","",NC,S_CT,OK),
 ("Avtooyna","Otomotiv yan sanayi","Fargʻona","Lamine ve temperli oto camı","avtooyna.uz","",NC,S_CT,OK),
 ("UZ Chasys","Otomotiv yan sanayi","Namangan","Aydınlatma sistemleri","uzchasys.uz","",NC,S_CT,OK),
 ("UZ Erae Climate Control","Otomotiv yan sanayi","Andijon","Radyatör, kondenser","uzcc.uz","",NC,S_CT,OK),
 ("UzMinda","Otomotiv yan sanayi","Navoiy","Gösterge, kilit seti, sensör, kapı kolu","uzminda.uz","",NC,S_CT,OK),
 ("Toshafus","Otomotiv yan sanayi","Toshkent","Yakıt pompası, kaldırma ekipmanı","toshafus.uz","",NC,S_CT,OK),
 ("Avtosanoat Cepla","Kimya ve plastik","Toshkent","Polimer kompaund (PP, PE, ABS, poliamid)","avtocepla.uz","",NC,S_CT,OK),
 ("Uzagrotexsanoatxolding","Tarım makineleri","Toshkent","Traktör, pamuk toplama makinesi, pulluk, mibzer (holding)","uzagrotechsanoatxolding.uz","",NC,S_CT,OK),
 ("Toshkent Qishloq Xoʻjaligi Texnikasi Zavodi","Tarım makineleri","Toshkent","Traktör (LS Mtron ile)","","",NC,S_CT,OK),
 ("Chirchiq Qishloq Xoʻjaligi Texnikasi Zavodi","Tarım makineleri","Chirchiq","Kültivatör","","",NC,S_CT,OK),
 ("Uz CLAAS Agro","Tarım makineleri","","Biçerdöver, traktör, balya makinesi","","",NC,S_CT,OK),
 ("LEMKEN Chirchiq","Tarım makineleri","Chirchiq","Toprak işleme ekipmanı","","",NC,S_CT,OK),
 ("AGRIXIM","Tarım makineleri","","Sırt ve traktör pülverizatörü","","",NC,S_CT,OK),
 ("Agromir","Gıda","Samarqand","","","",ND,S_DB,KISMI),
 ("Crafers","Gıda","Toshkent","","","",ND,S_DB,KISMI),
 ("Natural Juice","Gıda","Toshkent","","","",ND,S_DB,KISMI),
 ("Samfruit","Gıda","Gulobod, Samarqand viloyati","","","",ND,S_DB,KISMI),
 ("Angren Shakar","Gıda","Toshkent viloyati","","","",ND,S_DB,KISMI),
 ("Natura Nova","Gıda","Urgut, Samarqand viloyati","","","",ND,S_DB,KISMI),
 ("Tashkent Sut","Gıda","Toshkent","","","",ND,S_DB,KISMI),
 ("Delice Confectionery Group","Gıda","Toshkent","","","",ND,S_DB,KISMI),
 ("Snack Line","Gıda","Toshkent","","","",ND,S_DB,KISMI),
 ("Promeat Group","Gıda","Toshkent viloyati","","","",ND,S_DB,KISMI),
 ("Samarqand Choy Qadoqlash Fabrikasi","Gıda","Samarqand (addan çıkarım)","","","",ND,S_DB,KISMI),
 ("Amir Tea Samarqand","Gıda","Samarqand viloyati","","","",ND,S_DB,KISMI),
 ("Bulungur-Sandvik","Gıda","Bulungʻur, Samarqand viloyati","","","",ND,S_DB,KISMI),
 ("Good Food Organic","Gıda","Toshkent","","","",ND,S_DB,KISMI),
 ("Marwin Brands","Gıda","Toshkent","","","",ND,S_DB,KISMI),
]
S_DK="https://www.deik.org.tr/turkiye-avrasya-is-konseyleri-turkiye-ozbekistan-is-konseyi?pm=28&sm=diplomatik_misyon_temsilcilikleri"
S_TG="https://www.trade.gov/country-commercial-guides/uzbekistan-food-processing"
# kuruluş, tür, adres, telefon, e-posta/web, not, kaynak, durum
KURUM=[
 ("Özbekistan Ticaret ve Sanayi Odası","Oda","Amir Temur shoh koʻchasi 4, Mirobod tumani, 100047 Toshkent","1094 · +998 78 150 60 06","chamber.uz","Pzt–Cuma 09:00–18:00. DEİK İş Konseyi'nin karşı kanadı.","https://www.goldenpages.uz/en/company/?Id=3213",OK),
 ("T.C. Taşkent Ticaret Müşavirliği","Türk temsilciliği","Akademik Yahya Gulyamov Sok. 87, Toshkent","+998 71 206 22 70","taskent@ticaret.gov.tr","",S_DK,OK),
 ("DEİK Türkiye–Özbekistan İş Konseyi","İş konseyi","","","deik.org.tr","Kurumsal iletişim için DEİK iletişim sayfası.",S_DK,OK),
 ("Uzeltexsanoat (Elektroteknik Sanayi Birliği)","Sektör birliği","Koʻkcha Darvoza koʻchasi 10, Shayxontohur tumani, Toshkent","+998 95 145 05 54","info@uzeltexsanoat.uz · uzeltech.uz","Kablo, trafo, beyaz eşya üreticileri.","https://old.gov.uz/en/organizations/contacts/56",OK),
 ("Oʻzsanoatqurilishmateriallari (Yapı Malzemeleri Sanayi Birliği)","Sektör birliği","Mustaqillik shoh koʻchasi 5, Mirzo Ulugʻbek tumani, 100000 Toshkent","+998 55 518 80 00","uzsm.uz","120'den fazla çimento, cam, seramik, duvar ve kaplama malzemesi işletmesi.",S_SM,OK),
 ("Uztextileprom (Tekstil ve Konfeksiyon Sanayi Birliği)","Sektör birliği","","","","İletişim bilgisi alınamadı.","https://unglobalcompact.org/what-is-gc/participants/153242-UZTEXTILEPROM-UZBEKISTAN-TEXTILE-AND-GARMENT-INDUSTRY-ASSOCIATION",TEYIT),
 ("Uzagrotexsanoatxolding","Sektör holdingi","Toshkent","","uzagrotechsanoatxolding.uz","Tarım makineleri üreticileri grubu.",S_CT,KISMI),
 ("Yatırım, Sanayi ve Ticaret Bakanlığı (MIIT)","Bakanlık","","","miit.uz","",S_TG,KISMI),
 ("Tarım Bakanlığı","Bakanlık","","","agro.uz","",S_TG,KISMI),
 ("ITECA Exhibitions Uzbekistan","Fuar düzenleyici","","","iteca.uz","UzBuild, UzFood, OGU gibi fuarlar.",S_TG,KISMI),
 ("Central Asian Expo Uzbekistan (CAEx)","Fuar merkezi ve düzenleyici","Milliy bogʻ koʻchasi 1, Mirzo Ulugʻbek tumani, 100037 Toshkent","","caexuzbekistan.com","Pzt–Cmt 09:00–19:00.","https://www.goldenpages.uz/company/?Id=107592",KISMI),
 ("Silk Road Samarkand (kongre ve otel kompleksi)","Mekân","Rowing canal, Konigil massivi, 140319 Samarqand","+998 55 705 55 55","sales@silkroad-samarkand.com","Etkinlik satış birimi.",S_SRC,OK),
 ("Oʻzbekiston Temir Yoʻllari (bilet)","Ulaşım","","","eticket.railway.uz","Tren saatini bilet almadan önce buradan teyit edin (adres benim bilgim, bu çalışmada açılıp doğrulanmadı).","https://kun.uz/en/15712668",TEYIT),
]
GENEL2=[
 ("Döviz kuru (Merkez Bankası, 22.12.2026)","1 USD = 12.071,14 UZS · 1 EUR = 12.923,36 UZS · 1 TRY = 234,65 UZS · 1 RUB = 145,39 UZS. Politika faizi %14 (04.11.2026'dan beri).","https://cbu.uz/en/?mobile=Y"),
 ("Türk sermayeli firma sayısı","01.01.2026 itibarıyla 2.137 (496 ortak girişim, 1.641 tam yabancı sermayeli). Taşkent şehri 1.305 · Taşkent bölgesi 298 · Semerkant 115 · Fergana 70 · Andican 58 · Cizzah 55 · Buhara 43 · Namangan 43 · Harezm 30 · Nevai 30.","https://www.uzdaily.uz/en/number-of-companies-with-turkish-capital-in-uzbekistan-exceeds-2100/"),
 ("Türk yatırımı","2025'te Özbekistan'a 3,2 milyar dolar Türk yatırımı; ikili ticaret beş yılda %43,8 arttı; 2.200'den fazla ortak girişim (inşaat, lojistik, tekstil, imalat).","https://kun.uz/en/news/2026/05/07/uzbekistan-turkey-expand-business-partnership-as-trade-surges-438"),
 ("Elektroteknik ihracatı","Sektör ihracatı 1.047 milyon dolara çıktı: kablo ve bakır ürünleri 576, beyaz eşya 214, güç ekipmanı 257 milyon dolar.","https://belgium.mfa.uz/news/33289"),
 ("Gıda işleme","2024 ihracat 2.175, ithalat 3.696 milyon dolar. Meyve sebzenin %15'i işleniyor, %30'u depo ve işleme eksikliğinden kayboluyor.","https://www.trade.gov/country-commercial-guides/uzbekistan-food-processing"),
 ("Semerkant müze ücretleri","Temmuz 2025'te yabancı ziyaretçi ücretleri arttı; Registan 100.000 UZS.","https://www.saigatours.com/article/samarkand-increases-entry-fees"),
]
