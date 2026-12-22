# veri/ · gerçek veri (UZ-v36 · 22.12.2026)

Açık kaynaklardan toplanan kurumsal veri ve bunu prototipe işleyen yama. Kişi verisi yoktur (hukuki görüş açık).

## Dosyalar
- `event360-uz-veri.xlsx`: 13 sayfa, 308 kayıt; her satırda kaynak linki ve durum (Kaynakta var / Kısmi / Teyit gerekir). GitHub deposunda yoktur; `build.py` ile üretilir.
- `d1.py`, `d2.py`: verinin kendisi. `build.py`: Excel'i üretir (`python3 build.py cikti.xlsx`).
- `ceviri.py`: sektör, ürün, mutfak, fuar konusu, kuruluş adı gibi alanların UZ / RU / EN karşılıkları.
- `gen_veri.py`: d1 + d2 + ceviri → `veri-data.json` (prototipe gömülen sıkıştırılmış veri). `python3 gen_veri.py` (bu klasörde, `-I` olmadan).
- `veri.js`, `veri.css`: rehber kartları (firma, kuruluş, fuar, otel, restoran, salon, tren, uçuş, acil).
- `veri-yamasi.py KAYNAK CIKTI`: UZ-v35 kaynağına uygulanır, UZ-v36 üretir.
- `test/vr.js`: rehber kartlarını 5 ekran × 4 dil × 2 genişlikte dener (`tarama/test/probe.js` ile aynı klasöre kopyalanıp çalıştırılır).

## Yama ne yapar
- Örnek otel, restoran ve salon adları gerçek kayıtlarla değişir (kimlikler aynı: rp, sb, tc, at, lh, ih; ss, bx, as, tp, lr, xt). Ad, adres, telefon ve kaynak linki gerçektir; **fiyat, kapasite, blok oda, menü dili örnek kalır** ve ekranda böyle yazar.
- Salon: Silk Road Samarkand Congress Centre · Diamond (396 m²), Hilton Tashkent City · Grand Ballroom (724 m²).
- Tren saatleri acente tarifelerinden (tarihsiz; bilet öncesi teyit). Taşkent–Semerkant ve Buhara–Taşkent fiyatı 01.02.2026 tarifesinden (1 USD = 12.071 UZS). Gezi programı saatleri bu seferlere göre kaydırıldı.
- Giriş ücretleri: Registan, Gur-i Emir, Bibi Hanım, İçan Kale 2025 kaynaklarından.
- Acil durum: 112 eklendi (104 çıktı); hastane, başkonsolosluk, büyükelçilik adres ve telefonları. Semerkant Başkonsolosluğu telefonu doğrulanamadı, "teyit edilecek" yazar.
- Gerçek firmalar örnek etkinlik senaryosuna karıştırılmadı (gerçek firma hakkında uydurma arama notu olmasın diye). Ayrı salt okunur rehber kartları olarak ilgili ekranın altına eklenir: Firma evreni, Lojistik, Mekân, Gezi planı, Acil durum. Yeni menü satırı yok.
- Ulaşım firmaları (UL), ekip ve katılımcı adları örnek kalır.

## Veriyi yenilemek
d1.py / d2.py düzelt → `python3 gen_veri.py` → yamayı bir önceki sürüm kaynağına (`kaynak/uz.src.UZ-v35.html`) yeniden uygula → `python3 -I kaynak/build.py`.
