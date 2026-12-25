# event360 UZ · Devir notu

## Güncel durum (UZ-v40 · 25.12.2026)
- UZ-v40 (`cember/cember-v40.py`): Organizasyon çemberi sadeleşti: üst şerit, mekân ve adı üstünde yazan tek halka, sağda kutucuklar ve adımlar. Kullanıcı sade, kompakt, fonksiyonel ekran istiyor; koyu tema ve dar pencere (Claude paneli, yaklaşık 970×594) ile bakıyor. Güncel dosya `event360-uz-v40.html`, önceki kaynak `kaynak/uz.src.UZ-v39.html`.
- v39 ve v40 Claude'daki platformda; GitHub `main` (Vercel) için kullanıcı onayı bekliyor. Vercel'de UZ-v38 var.

## Önceki durum (UZ-v39 · 25.12.2026)
- UZ-v39 (`cember/cember-v39.py`): Organizasyon çemberi sade ve kompakt düzene geçti; ortadaki mekân etkinliğin simülasyonunu oynatır (başlat, duraklat, hız; kayıt değişmez). Sol menü yerinde durur. Üst çubukta dil tek düğme, ? düğmesinde "Rehber" yazısı. Koyu temada pencerelerdeki okunmayan yazılar düzeldi. Ayrıntı `cember/BENIOKU.md`. Güncel dosya `event360-uz-v39.html`, önceki kaynak `kaynak/uz.src.UZ-v38.html`.

## Önceki durum (UZ-v38 · 25.12.2026)
- UZ-v38 (`cember/`): yeni ekran Organizasyon çemberi (`#uz-cember`). Ortada etkinlik mekânı, çevresinde dönen altı iş başlığı; solda etkinlik kartı, sağda kutucuklar ve adımlar. Menüde Ana sayfa'nın altında, ayrı ekran (32 ekran). Adım durumu örnektir (etkinlik aşamasından hesaplanır); gerçek kayıtlara bağlamak açık iştir. Ayrıntı `cember/BENIOKU.md`. Güncel dosya `event360-uz-v38.html`, önceki kaynak `kaynak/uz.src.UZ-v37.html`.
- v38 25.12.2026'da kullanıcının "vercele koy" sözüyle, PR açılmadan GitHub `main` dalına gönderildi.
- Vercel adresi: kullanıcı adın org360 olmasını istedi; `org360.vercel.app` başka bir Vercel ekibinde olduğu için alınamadı, yerine hangi adın ekleneceği kullanıcıya soruldu (cevap bekliyor). Site `event360uz.vercel.app` adresinde.

## Önceki durum (UZ-v37 · 25.12.2026)
- UZ-v37 (`giris-kaldir/`): giriş ekranı ve ekip parolası kaldırıldı (kullanıcı 25.12.2026'da kartta "Canlı platformdan da kaldır" seçti). Platform doğrudan açılır; `localStorage['e360uz-g']` kullanılmaz. Geri eklemek için `giris/` parçaları yerinde durur. Güncel dosya `event360-uz-v37.html`, önceki kaynak `kaynak/uz.src.UZ-v36.html`.
- v37 25.12.2026'da kullanıcı onayıyla, PR açılmadan GitHub `main` dalına gönderildi. Depo ve Vercel adresi herkese açık olduğu için platform artık linki bilen herkese açılır.

## Önceki durum (UZ-v36 · 22.12.2026)
- UZ-v36 (`veri/`): örnek otel, restoran, salon, tren saati, giriş ücreti ve acil numaraların yerine açık kaynaklardan toplanan gerçek kayıtlar; 5 ekranda salt okunur rehber listeleri (80 firma, kuruluşlar, 2027 fuarları, 29 otel, 38 restoran, 32 salon, tren ve uçuş tarifesi, acil ve temsilcilikler). Fiyat, kapasite, blok oda, ekip ve katılımcı adları örnek kalır; kişi verisi yoktur. Ayrıntı `veri/BENIOKU.md`. Güncel dosya `event360-uz-v36.html`, önceki kaynak `kaynak/uz.src.UZ-v35.html`. Rehber kartına derin link: `#uz-evren~rehber-firma` (otel, rest, salon, tren, ucus, acil, kurum, fuar).
- v36 22.12.2026'da kullanıcı onayıyla, PR açılmadan GitHub `main` dalına gönderildi.

## Önceki durum (UZ-v35 · 07.12.2026)
- Yayın (sürümler aynı adreste): https://claude.ai/artifact/U8g2RTYZf2k4CmZxa5LgjS (ekran için `#uz-ana`, `#uz-kiosk` gibi rota eklenir; 31 ekran, liste kaynakta `ROUTES`).
- Güncel dosya: `event360-uz-v35.html`. Kaynak: `kaynak/uz.src.html` + `kaynak/ikonlar.json`; `python3 -I kaynak/build.py` → `event360-uz-<sürüm>.html`. Önceki kaynaklar `kaynak/uz.src.UZ-vN.html`.
- Giriş (UZ-v34 ile UZ-v36 arası; UZ-v37'de kaldırıldı): ekran içi ekip parolası. Parola kullanıcıdadır; kodda yalnız SHA-256 özeti durur (`giris/`). Test ve ekran resmi için `localStorage['e360uz-g']` anahtarına o özet yazılır (`tarama/test/probe.js` bunu yapar).
- Her konu kendi klasöründe yama olarak durur (`tutarlilik/`, `eslestirme/`, `simulasyon/`, `giris/`, `tarama/` …); her klasörde BENIOKU.md var.
- UZ-v35 (`tarama/`): tüm ekranların taranıp düzeltilmesi. Çizim hatasında hata kartı, etkinlik silmede bağlı kayıtların temizliği ve geri alma, sayı sınırları, HTML temizliği, kiosk/mekân sonrası çökme, ana sayfa düzeni, boş alanlar, telefon taşmaları, dil boşlukları. Test betikleri `tarama/test/`.
- Bekleyen: `sade/` yaması (sol menü 9 satır) kullanıcı onayı bekliyor. Hukuki görüş açık; yalnız örnek veri.
- GitHub: depo herkese açık, Vercel `main` dalını yayınlar. PR açılmaz; `main`'e gönderim her seferinde kullanıcı onayı ister.
- Yeni ekran yazarken: sayılar kayıtlardan hesaplanır (bkz. `tutarlilik/BENIOKU.md`); seçimler `<select>` (aramalı kutuya döner); silme işlemlerinde `toast(mesaj, geriAlFn)`; kayıt kimliğiyle tutulan tablolarda (RZ, DUTY) eksik satıra karşı `rzFix()` örneği.

---
Aşağısı ilk devir notudur (UZ-v1 · 17.11.2026); kararlar ve çalışma kuralları geçerlidir, paket içeriği ve menü eskidir.

event360.ai iki ürüne ayrıldı:
- **AI versiyonu:** ticaret müşavirlikleri için. Eski projede kalır, bu pakete dahil değildir.
- **UZ versiyonu:** Fabriq'in Özbekistan özel sektöründe kullandığı iç B2B organizasyon sistemi. Bu paket onun devridir.

## Paket içeriği
- `event360-uz-v1.html`: çalışan prototip (tek dosya, 8 ekran, 4 dil)
- `kaynak/uz.src.html`: düzenlenecek kaynak dosya (ikonlar `/*IK*/` yer tutucusu ile)
- `kaynak/ikonlar.json`: event360 ikon setinden kullanılan 19 ikon
- `kaynak/build.py`: `python3 kaynak/build.py` komutu kaynağı ve ikonları birleştirip `event360-uz-v1.html` dosyasını yeniden üretir
- `kaynak/ekran-cek.js`: Playwright ile ekran resmi alır (`node ekran-cek.js ../event360-uz-v1.html uz-teklif ...`)
- `ekranlar/`: 8 ekranın 1440×900 resmi
- Yayın: https://claude.ai/artifact/AWFeEFjEh3TAEykgeri5D1 (açılış ekranı için `#uz-teklif` gibi bir rota ekleyin)

## Onaylı kararlar (grill-me, 17.11.2026)
1. **Ne:** UZ versiyonu Fabriq'in iç aracıdır. Fabriq B2B organizasyon firması olarak çalışır; gerektiğinde müşavirlikten gelen etkinlikleri de alır.
2. **Kim kullanır:** yalnız Fabriq ekibi. Türk firmalar, işbirliği kuruluşları ve Özbek alıcılar sisteme girmez, platformu görmez ("bizim iç gücümüz"). Güçlü yan: B2B ve eşleştirme.
3. **Modüller:**
   - Kalır: Firma evreni (TR firmalar + Özbek alıcılar), Özbek firma kaydı, eşleştirme motoru, 15 dk B2B programı, B2B turu, kiosk, sonuç + 3/6/12 ay takip, Firma ajanı.
   - Yeni: Etkinlik teklifi hazırlama (maliyet + kâr = fiyat), kuruluşa veya müşavirliğe sunulur.
   - Çıkar: Takvim/Plan 2027, başvuru görüşü, destek denetimleri, Bakanlık etki ve raporu, kamu sitesi, roller ve portallar.
   - Dışarıya giden her şey dosyadır: program PDF, teklif, sonuç raporu (PDF/Excel).
4. **Dil:** TR, UZ (Latin), RU, EN her yerde var. Ekip ekranı varsayılan Türkçe; Özbek veri girildiği dilde saklanır, yanında Türkçesi görünür; dosyalar seçilen dilde üretilir; kiosk dilini ziyaretçi seçer.
5. **Veri yerelleştirme:** firma verisi (unvan, sektör, ürün, şehir) her yerde tutulabilir. Kişi verisi (ad, telefon, e-posta, pasaport) Özbekistan'daki sunucuda (ör. Uztelecom bulut). Fabriq Özbekistan'da kişisel veri işleyicisi olarak kayıt yaptırır. Hukuki görüş gelene kadar yalnız örnek veri.
6. **Para:** Türk katılımcı firma B2B görüşme paketini öder; işbirliği kuruluşu veya müşavirlik organizasyon bedelini öder. Fatura platform dışında kesilir. Teklif ekranı maliyet + kâr hesaplar; etkinlik kartında gelir, gider, kâr ve tahsilat (bekliyor/ödendi); panoda yıllık etkinlik, görüşme, gelir, kâr ve en çok kazandıran sektör.
7. **AI versiyonuyla paylaşım:** şimdilik yok. İki versiyon bitip iş modeli netleşince yeniden düşünülecek.

## Açık konu
- Özbek alıcıların kişi verisi için hukuki görüş (yerelleştirme ve işleyici kaydı).

## Sol menü (UZ-v1)
Profil (Fabriq ekibi · B2B organizasyon firması) → Ana sayfa → **Hazırlık:** Firma evreni, Etkinlikler, Teklif → **Etkinlik:** Eşleştirme ve program, Etkinlik günü → **Sonuç:** Sonuç ve takip, Pano.

Rotalar (derin link): `#uz-ana`, `#uz-evren`, `#uz-etkinlik`, `#uz-teklif`, `#uz-program`, `#uz-gun`, `#uz-sonuc`, `#uz-pano`.

Etkinlik aşamaları: Fikir → Teklif → Kazanıldı → Katılımcılar → Program → Etkinlik günü → Sonuç → Takip → Kapandı. Kaynak: Kendi etkinliğimiz / İşbirliği kuruluşu / Müşavirlikten.

## Çalışma kuralları
- **Link kuralı:** her iş bitince yalnız o işin kendi önizleme linkini ver. Link doğrudan değişen ekranı açsın (ana sayfa veya giriş değil). Linki göndermeden önce açılış ekranını aç, resmini çek, resmi linkle aynı mesajda gönder. Açılış ekranı yanlışsa önce düzelt.
- Her değişikliğe sürüm numarası: UZ-v1, UZ-v2… (`VER` ve `CHANGES` kaynakta; logo yanındaki rozet sürüm notlarını açar).
- Cevaplar Türkçe, kısa ve doğrudan. Gereksiz soru yok. Soru gerekirse tek soru, numaralı "Rol: ne yapar" maddeleri ve bir öneri.
- Tasarım: event360 dili (Plus Jakarta Sans, beyaz→buz mavisi, mürekkep #0b2545, organizasyon rengi #2b8fb8), her menüde ikon, sade ve kompakt.

## Yeni projeye yapıştırılacak proje talimatı
```
Kısa ve doğrudan cevap ver, Türkçe yaz. Gereksiz giriş, tekrar ve soru yok. Kod ve teknik bilgi eksiksiz kalsın.
Bu proje event360 UZ: Fabriq'in Özbekistan özel sektöründe kullandığı iç B2B organizasyon sistemi. Yalnız Fabriq ekibi kullanır; firmalar, kurumlar ve alıcılar sisteme girmez, onlara dosya gider.
LİNK KURALI: Her iş bitince yalnız o işin kendi önizleme linkini ver; link doğrudan değişen ekranı açsın. Göndermeden önce açılış ekranının resmini çek ve resmi linkle aynı mesajda gönder. Açılış ekranı yanlışsa önce düzelt.
Her değişikliğe sürüm numarası ver (UZ-v1, UZ-v2…).
```

## Yeni projenin hafızasına yapıştırılacak metin
```
event360 UZ (2026-11-17'de event360.ai'den ayrıldı; AI versiyonu müşavirlikler için ayrı projede kalır).
- Ürün: Fabriq'in Özbekistan özel sektöründe kendi iç B2B organizasyon aracı. Fabriq = B2B organizasyon firması; gerektiğinde müşavirlikten gelen etkinlikleri de alır.
- Kullanıcı: yalnız Fabriq ekibi. Firmalar, kuruluşlar, Özbek alıcılar sisteme girmez; onlara dosya gider (program PDF, teklif, sonuç raporu PDF/Excel).
- Modüller: Firma evreni (TR + UZ alıcılar), Özbek firma kaydı, eşleştirme, 15 dk program, B2B turu, kiosk, sonuç + 3/6/12 ay takip, Firma ajanı, Teklif (maliyet + kâr). Müşavirlik/Bakanlık ekranları, takvim, plan, denetim, kamu sitesi, roller yok.
- Dil: TR, UZ (Latin), RU, EN her yerde. Ekip ekranı Türkçe; Özbek veri orijinal + Türkçe; dosya seçilen dilde; kiosk dili ziyaretçi seçer.
- Veri: kişi verisi Özbekistan sunucusunda (ör. Uztelecom), Fabriq UZ'de kişisel veri işleyicisi kaydı yaptırır; hukuki görüş AÇIK; o zamana kadar yalnız örnek veri.
- Para: TR katılımcı firma B2B paketini, kuruluş/müşavirlik organizasyon bedelini öder; fatura platform dışı. Kartta gelir/gider/kâr + tahsilat; panoda yıllık gelir/kâr ve en kârlı sektör.
- AI versiyonuyla veri paylaşımı: şimdilik yok; iki versiyon bitip iş modeli netleşince bakılacak.
- Prototip: UZ-v1 https://claude.ai/artifact/AWFeEFjEh3TAEykgeri5D1 ; kaynak devir paketinde (kaynak/uz.src.html + build.py). Rotalar #uz-ana, #uz-evren, #uz-etkinlik, #uz-teklif, #uz-program, #uz-gun, #uz-sonuc, #uz-pano.
- Çalışma tercihi: tek soru, numaralı "Rol: ne yapar" maddeleri + öneri; kullanıcı "tamam" ya da numarayla düzeltir.
```
