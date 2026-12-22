# -*- coding: utf-8 -*-
# Toplanan veri, bölüm 1: acil durum, temsilcilik, ulaşım, genel bilgi, salonlar
ACIL = [
 # tür, ad, şehir, adres, telefon, e-posta/web, not, kaynak
 ("Acil numara","Tek acil çağrı numarası 112","Tüm ülke","","112","","İçişleri, Acil Durumlar, Sağlık ve gaz acil servislerini tek numarada toplar; 25.03.2025 haberine göre tüm bölgelerde çalışıyor.","https://kun.uz/en/news/2025/03/25/uzbekistans-unified-112-emergency-system-now-fully-operational-nationwide"),
 ("Acil numara","Ambulans (Tez yordam)","Tüm ülke","","103","","İngiltere Dışişleri listesinde Taşkent ve Semerkant acil sağlık hattı 103 olarak geçer.","https://gov.uk/government/publications/uzbekistan-list-of-medical-facilitiespractitioners/uzbekistan-medical-facilities"),
 ("Temsilcilik","T.C. Taşkent Büyükelçiliği","Toshkent","A. Yahya Gulyamov (Y. Gʻulomov) koʻchasi 87, 100047","+998 71 206 22 59 · +998 71 206 22 62 · +998 71 206 22 63","embassy.tashkent@mfa.gov.tr · taskent-be.mfa.gov.tr","Konsolosluk işlemleri randevuyla (konsolosluk.gov.tr). Eski rehberlerde geçen 113 03 00 numarası resmi belgede yok.","https://taskent-be.mfa.gov.tr/Content/assets/consulate/images/localCache/12/f7866c37-47df-4f7a-a279-5334ecb83297.pdf"),
 ("Temsilcilik","T.C. Taşkent Ticaret Müşavirliği","Toshkent","Akademik Yahya Gulyamov Sok. 87 (Büyükelçilik binası)","+998 71 206 22 70","taskent@ticaret.gov.tr","Soru için ayrıca musaviredanisin.ticaret.gov.tr","https://www.deik.org.tr/turkiye-avrasya-is-konseyleri-turkiye-ozbekistan-is-konseyi?pm=28&sm=diplomatik_misyon_temsilcilikleri"),
 ("Temsilcilik","T.C. Semerkant Başkonsolosluğu","Samarqand","Puşkin Sok. No: 4","TEYİT GEREKİR (resmi sayfa açılamadı; rehber sitesinde +998 97 186 70 71 geçiyor)","consulate.samarkand@mfa.gov.tr · semerkant-bk.mfa.gov.tr","Çalışma saati: Pzt-Cuma 09:00-12:00 / 13:00-18:00. Telefon resmi kaynaktan doğrulanamadı.","https://www.deik.org.tr/turkiye-avrasya-is-konseyleri-turkiye-ozbekistan-is-konseyi?pm=28&sm=diplomatik_misyon_temsilcilikleri"),
 ("Temsilcilik","Özbekistan Ankara Büyükelçiliği","Ankara","Sancak Mah. 549. Sok. No: 3, Çankaya","+90 312 441 38 71","uzbekistanemb@gmail.com","","https://www.deik.org.tr/turkiye-avrasya-is-konseyleri-turkiye-ozbekistan-is-konseyi?pm=28&sm=diplomatik_misyon_temsilcilikleri"),
 ("Temsilcilik","Özbekistan İstanbul Başkonsolosluğu","İstanbul","Levent Mah. Levent Cad. Lale Sok. No: 8, Beşiktaş","+90 212 323 20 37","","","https://www.deik.org.tr/turkiye-avrasya-is-konseyleri-turkiye-ozbekistan-is-konseyi?pm=28&sm=diplomatik_misyon_temsilcilikleri"),
 ("Hastane","Tashkent International Clinic (özel, İngilizce konuşulur)","Toshkent","Sarikul koʻchasi 38, 100105","+998 71 291 01 42 · +998 71 291 07 26 · +998 78 120 11 20 · +998 90 327 33 78","tic@tashclinic.org · www.tashclinic.org","Yabancı heyet için ilk tercih; diller EN, RU, UZ.","https://gov.uk/government/publications/uzbekistan-list-of-medical-facilitiespractitioners/uzbekistan-medical-facilities"),
 ("Hastane","Cumhuriyet Acil Tıp Bilim Merkezi (devlet)","Toshkent","Farhod koʻchasi 2, Chilonzor","+998 78 150 46 00 · +998 78 150 46 01","info@emerg-centre.uz","Diller RU, UZ.","https://gov.uk/government/publications/uzbekistan-list-of-medical-facilitiespractitioners/uzbekistan-medical-facilities"),
 ("Hastane","MDS Service (özel)","Toshkent","Botkin koʻchasi 110/3, 100105","Hat 1080 · +998 78 140 00 80 · +998 78 140 00 55","www.mds.uz","Diller RU, UZ.","https://gov.uk/government/publications/uzbekistan-list-of-medical-facilitiespractitioners/uzbekistan-medical-facilities"),
 ("Hastane","Cumhuriyet Acil Tıp Bilim Merkezi Semerkant şubesi (devlet)","Samarqand","Koshgariy koʻchasi 72","+998 66 221 45 63 · +998 90 600 73 73","","Semerkant'ta acil vaka için. Diller RU, UZ.","https://gov.uk/government/publications/uzbekistan-list-of-medical-facilitiespractitioners/uzbekistan-medical-facilities"),
 ("Hastane","Semerkant Merkez Şehir Hastanesi (devlet)","Samarqand","Ogahiy koʻchasi 54","+998 66 225 10 53 · +998 66 239 01 02 · +998 66 239 04 13","","Diller RU, UZ.","https://gov.uk/government/publications/uzbekistan-list-of-medical-facilitiespractitioners/uzbekistan-medical-facilities"),
 ("Hastane","Semerkant Devlet Tıp Enstitüsü Kliniği (devlet)","Samarqand","Ankaboy koʻchasi 6","+998 66 238 67 26 · +998 66 233 25 33","klinikasammi@mail.ru","Diller RU, UZ.","https://gov.uk/government/publications/uzbekistan-list-of-medical-facilitiespractitioners/uzbekistan-medical-facilities"),
 ("Hastane","Cumhuriyet Acil Tıp Bilim Merkezi Buhara şubesi (devlet)","Buxoro","Bahouddin Naqshbandiy koʻchasi 159","TEYİT GEREKİR (kaynakta 66 225 22 92 yazıyor; 66 Semerkant kodu, Buhara kodu 65)","bemergency@bukhara.uzsci.net","Kaynaktaki alan kodu şüpheli, aramadan önce doğrulayın.","https://gov.uk/government/publications/uzbekistan-list-of-medical-facilitiespractitioners/uzbekistan-medical-facilities"),
]
TREN_FIYAT = [
 # güzergâh, sınıf, fiyat UZS, geçerlilik, kaynak
 ("Toshkent – Samarqand","Ekonomi",311000,"01.02.2026'dan itibaren","https://kun.uz/en/15712668"),
 ("Toshkent – Samarqand","Business",455000,"01.02.2026'dan itibaren","https://kun.uz/en/15712668"),
 ("Toshkent – Samarqand","VIP",709000,"01.02.2026'dan itibaren","https://kun.uz/en/15712668"),
 ("Toshkent – Buxoro","Ekonomi",509000,"01.02.2026'dan itibaren","https://kun.uz/en/15712668"),
 ("Toshkent – Buxoro","Business",760000,"01.02.2026'dan itibaren","https://kun.uz/en/15712668"),
 ("Toshkent – Buxoro","VIP",1138000,"01.02.2026'dan itibaren","https://kun.uz/en/15712668"),
]
SRC_TT="https://orexca.com/uzbekistan/trains/afrosiyob.htm"
SRC_TT2="https://www.advantour.com/uzbekistan/trains/timetable.htm"
TREN = [
 # tür, no, kalkış, varış, kalkış saati, varış saati, günler, kaynak
 ("Afrosiyob","778","Toshkent","Samarqand","06:03","08:21","Cuma, Cmt, Paz",SRC_TT),
 ("Afrosiyob","774","Toshkent","Samarqand","06:30","08:48","Her gün",SRC_TT),
 ("Afrosiyob","766","Toshkent","Samarqand","07:21","09:51","Her gün",SRC_TT),
 ("Afrosiyob","768","Toshkent","Samarqand","08:04","10:22","Her gün",SRC_TT),
 ("Afrosiyob","770","Toshkent","Samarqand","08:29","10:53","Her gün",SRC_TT),
 ("Afrosiyob","772","Toshkent","Samarqand","19:41","22:10","Her gün",SRC_TT),
 ("Afrosiyob","771","Samarqand","Toshkent","05:08","07:35","Her gün",SRC_TT),
 ("Afrosiyob","769","Samarqand","Toshkent","16:51","19:17","Her gün",SRC_TT),
 ("Afrosiyob","765","Samarqand","Toshkent","17:35","20:08","Her gün",SRC_TT),
 ("Afrosiyob","767","Samarqand","Toshkent","18:10","20:31","Her gün",SRC_TT),
 ("Afrosiyob","773","Samarqand","Toshkent","18:50","21:10","Her gün",SRC_TT),
 ("Afrosiyob","777","Samarqand","Toshkent","19:48","22:08","Cuma, Cmt, Paz",SRC_TT),
 ("Afrosiyob","778","Samarqand","Buxoro","08:31","10:14","Cuma, Cmt, Paz",SRC_TT),
 ("Afrosiyob","768","Samarqand","Buxoro","10:32","12:21","Her gün",SRC_TT),
 ("Afrosiyob","770","Samarqand","Buxoro","11:03","12:46","Her gün",SRC_TT),
 ("Afrosiyob","772","Samarqand","Buxoro","22:20","00:03 (+1)","Her gün",SRC_TT),
 ("Afrosiyob","771","Buxoro","Samarqand","03:15","04:58","Her gün",SRC_TT),
 ("Afrosiyob","769","Buxoro","Samarqand","14:58","16:41","Her gün",SRC_TT),
 ("Afrosiyob","767","Buxoro","Samarqand","16:11","18:00","Her gün",SRC_TT),
 ("Afrosiyob","777","Buxoro","Samarqand","17:55","19:38","Cuma, Cmt, Paz",SRC_TT),
 ("Afrosiyob","768","Toshkent","Buxoro","08:04","12:21","Her gün",SRC_TT),
 ("Afrosiyob","770","Toshkent","Buxoro","08:29","12:46","Her gün",SRC_TT),
 ("Afrosiyob","772","Toshkent","Buxoro","19:41","00:03 (+1)","Her gün",SRC_TT),
 ("Afrosiyob","769","Buxoro","Toshkent","14:58","19:17","Her gün",SRC_TT),
 ("Afrosiyob","767","Buxoro","Toshkent","16:11","20:31","Her gün",SRC_TT),
 ("Afrosiyob","771","Buxoro","Toshkent","03:15","07:35","Her gün",SRC_TT),
 ("Jaloliddin Manguberdi (hızlı)","752","Toshkent","Xiva","07:00","14:42","Her gün (Semerkant 09:13, Buhara 10:54-11:14, Urgenç 14:12)",SRC_TT2),
 ("Jaloliddin Manguberdi (hızlı)","751","Xiva","Toshkent","07:10","15:22","Her gün (Urgenç 07:30, Buhara 10:38-10:57, Semerkant 13:01)",SRC_TT2),
 ("Yolcu treni","706","Buxoro","Xiva","15:45","20:25","Salı-Pazar",SRC_TT2),
 ("Yolcu treni","707","Xiva","Buxoro","09:55","14:32","Pzt, Çar-Paz",SRC_TT2),
 ("Gece treni (yataklı)","56","Xiva","Toshkent","16:25","07:02 (+1)","Belirli günler (kaynakta Çar, Per, Cmt, Paz)",SRC_TT2),
 ("Gece treni (yataklı)","56","Toshkent","Xiva","21:24","11:10 (+1)","Belirli günler (kaynakta Çar, Per, Cmt, Paz)",SRC_TT2),
 ("Sharq","710","Toshkent","Samarqand","08:40","12:05","Her gün (Buhara 14:38)",SRC_TT2),
 ("Sharq","709","Buxoro","Toshkent","16:46","23:48","Her gün (Semerkant 19:10-19:35)",SRC_TT2),
]
UCUS = [
 # havayolu, güzergâh, sıklık, saat/sefer, not, kaynak
 ("Turkish Airlines","İstanbul (IST) – Taşkent (TAS)","Haftada 35; 29.03.2027'den 39; 07.05.2027'den 42","Gidiş TK368 01:15-07:40 · TK366 07:10-13:50 · TK362 16:20-22:55 · TK370 18:15-00:45(+1) · TK490 20:30-03:10(+1) · TK364 22:00-04:45(+1). Dönüş TK363 00:55-04:20 · TK371 02:25-05:45 · TK491 05:05-08:30 · TK365 06:05-09:30 · TK369 09:20-12:45 · TK367 15:10-18:35","2027 yaz tarifesi, 04.12.2026 tarihli haber. Saatler yerel.","https://www.aeroroutes.com/eng/261204-tkns27tas"),
 ("Turkish Airlines","İstanbul (IST) – Semerkant (SKD)","Haftada 9 (08.05.2026'dan itibaren; öncesi 10)","Saatler kaynakta yok","2026 yaz tarifesi haberi; 2027 için teyit edin.","https://www.aeroroutes.com/eng/260518-tkns26as2"),
 ("Turkish Airlines","İstanbul (IST) – Fergana (FEG)","İptal (17.05.2026'dan itibaren)","","","https://www.aeroroutes.com/eng/260518-tkns26as2"),
 ("Pegasus","İstanbul – Buhara (BHK)","Haftada 3, 14.12.2026'dan itibaren","","Özbekistan Turizm Komitesi duyurusu, 12.11.2026.","https://gov.uz/en/uzbektourism/news/view/246619"),
 ("Pegasus","İstanbul – Andican (AZN)","Haftada 2, 18.12.2026'dan itibaren","","","https://gov.uz/en/uzbektourism/news/view/246619"),
 ("Pegasus","İstanbul – Termez (TMJ)","Haftada 3, 01.03.2027'den itibaren","","","https://gov.uz/en/uzbektourism/news/view/246619"),
]
GENEL = [
 # konu, bilgi, kaynak
 ("Vize","Türk vatandaşları Özbekistan'a 30 güne kadar vizesiz girer (10.02.2018'den beri, tek taraflı).","https://en.wikipedia.org/wiki/Visa_policy_of_Uzbekistan"),
 ("Acil numara","112 tek acil çağrı numarası tüm ülkede çalışıyor (Mart 2025).","https://kun.uz/en/news/2025/03/25/uzbekistans-unified-112-emergency-system-now-fully-operational-nationwide"),
 ("Tren bileti","Afrosiyob ve diğer hızlı tren fiyatları 01.02.2026'da %15 arttı. Taşkent–Semerkant ekonomi 311.000 UZS, business 455.000 UZS, VIP 709.000 UZS.","https://kun.uz/en/15712668"),
 ("DEİK","Türkiye–Özbekistan İş Konseyi: Türk tarafı başkanı Özgür Onur Özgüven; karşı kanat başkanı Davron Vahabov (Özbekistan Ticaret ve Sanayi Odası Başkanı).","https://www.deik.org.tr/turkiye-avrasya-is-konseyleri-turkiye-ozbekistan-is-konseyi?pm=28&sm=diplomatik_misyon_temsilcilikleri"),
]
TATIL = [
 ("01.01.2027","Cuma","Yılbaşı"),("02.01.2027","Cumartesi","Yılbaşı ertesi"),("08.03.2027","Pazartesi","Kadınlar Günü"),
 ("09.03.2027","Salı","Ramazan Bayramı (Ramazon hayiti) · ay takvimine göre, kesin tarih kararnameyle belli olur"),
 ("21.03.2027","Pazar","Nevruz"),("22.03.2027","Pazartesi","Nevruz tatili"),
 ("09.05.2027","Pazar","Anma ve Kadirşinaslık Günü"),("10.05.2027","Pazartesi","Anma Günü yerine tatil"),
 ("16.05.2027","Pazar","Kurban Bayramı (Qurbon hayiti) · ay takvimine göre, kesin tarih kararnameyle belli olur"),
 ("01.06.2027","Salı","Çocuk Günü"),("01.09.2027","Çarşamba","Bağımsızlık Günü"),("01.10.2027","Cuma","Öğretmenler Günü"),("08.12.2027","Çarşamba","Anayasa Günü"),
]
SRC_TATIL="https://www.officeholidays.com/countries/uzbekistan/2027"
FUAR = [
 # ad, tarih, şehir, konu, kaynak
 ("CAEx Horeca & UzFPT 2027","04-06.02.2027","Toshkent","Gıda ürünleri, ambalaj, işleme teknolojileri, HoReCa"),
 ("UzBuild 2027 (28.)","16-18.03.2027","Toshkent","İnşaat"),
 ("BuildTech 2027","16-18.03.2027","Toshkent","İnşaat makine ve teknolojileri"),
 ("AgroWorld Uzbekistan 2027 (22.)","24-26.03.2027","Toshkent","Tarım"),
 ("UzFood 2027 (26.)","13-15.04.2027","Toshkent","Gıda, katkı maddeleri, gıda teknolojisi"),
 ("O'ZuPACK 2027 (27.)","13-15.04.2027","Toshkent","Ambalaj makine ve malzemeleri"),
 ("TIHE 2027 (31.)","20-22.04.2027","Toshkent","Sağlık"),
 ("Beauty Uzbekistan 2027","20-22.04.2027","Toshkent","Güzellik, kozmetik, parfümeri"),
 ("WoodTech & MebelExpo Uzbekistan 2027 (23.)","27-29.04.2027","Toshkent","Ağaç işleme, mobilya ve bileşenleri"),
 ("Power Uzbekistan 2027 (20.)","12-14.05.2027","Toshkent","Enerji, enerji tasarrufu, alternatif enerji"),
 ("OGU 2027 (29.)","12-14.05.2027","Toshkent","Petrol ve gaz"),
 ("GETCA 2027","12-14.05.2027","Toshkent","Yeşil enerji teknolojileri"),
 ("TextileExpo Uzbekistan Spring 2027 (27.)","18-20.05.2027","Toshkent","Tekstil ve konfeksiyon"),
 ("CAEx Mebel & Decor 2027","20-22.05.2027","Toshkent","Mobilya ve dekorasyon"),
]
SRC_FUAR="https://www.advantour.com/us/uzbekistan/tashkent/exhibitions.htm"
