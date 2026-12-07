# Tarama ve düzeltme yaması (UZ-v34 üstüne, 07.12.2026) → UZ-v35

- Uygula: `python3 -I tarama-yamasi.py KAYNAK.html CIKTI.html` (tarama.css ve tarama.js aynı klasörde durur), sonra `python3 -I ../kaynak/build.py`. Her değişiklik tam eşleşme arar; bulunamazsa durur. VER ve CHANGES'i yama kendisi yazar (UZ-v35).
- Durum: ana kaynağa uygulandı (`kaynak/uz.src.html` = UZ-v35, önceki `kaynak/uz.src.UZ-v34.html`), `event360-uz-v35.html` üretildi ve aynı yayına gönderildi.
- Açılış: `#uz-ana` (resim: acilis-ekrani.png).

## Önlenen hatalar
1. Bir ekran çizilirken hata olursa sayfa boş kalmaz: "Yeniden dene" ve Ana sayfa düğmeli kart çıkar, menü çalışmaya devam eder (`vErr`, render içinde try/catch).
2. Etkinlik silme: silinen etkinliğin tahsilat (AR) ve takip (TKP) satırları da gider, başka ekranlarda seçili kalmışsa seçim sıfırlanır; "Geri al" ile her şey geri gelir (`evRemove`). Makine ve Tekstil örnek etkinlikleri silinemez (`EVLOCK`). Kayıtta olmayan etkinlik kimliği artık çökertmez (`ev()` boş kart döndürür, `evHas`).
3. Gün akışında oturum ve Gezi planında durak silince 7 saniyelik "Geri al".
4. Sayı alanları: alt ve üst sınır dışı değer en yakın sınıra çekilir, kısa bir uyarı çıkar (genel `change` dinleyicisi). Tarife ve teklif tutarlarında üst sınır.
5. Metin alanlarına yazılan `<` ve `>` temizlenir (ad alanına yazılan HTML ekranda çalışmaz).
6. Kiosk imza listesinden elle eklenen kişi ve Mekân'da masaya atanan yedek tercüman: rıza satırı ve görev satırı olmadığı için Acil durum, Rıza ve belgeler ve Kiosk görev panosu çöküyordu; iki tercüman aynı kimliği alabiliyordu. `rzFix()` her çizimde eksik satırı tamamlar, yeni tercüman benzersiz kimlik alır (`ix0`, `ix1`…); masası değişen tercümanın görev yeri de değişir.

## Tasarım ve akış
- Ana sayfa (patron): solda sıradaki etkinlik + bu ay takip, sağda onay bekleyenler + yapılacaklar; kartlar açık gelir.
- Boş görünen alanlar: Acil durumda sigorta satırı, Bülten'de taslak etiketi, Raporlar'da "Henüz rapor gönderilmedi", Etkinlikler'de tutarı olmayan kartta "Tutarlar teklif kabul edilince görünür" (önceden "—").
- Numune durum noktası, Sponsor logo yeri düğmesi (işaretli/boş), Gün akışında kısa oturum blokları (taşan metin kesilir), Yardım'da ok ikonu.
- Kart başlığı ve satırlar dar genişlikte alt satıra iner; telefonda üst çubuk ve yayın bandı taşmaz; Simülasyon 390 px'te yana taşmaz (.pzf).
- Bildirim (toast) üst üste binmez, ekran okuyucuya duyurulur; açılan pencere odağı alır ve kapanınca geri verir; sekme başlığı ekran adını gösterir.
- Dil: erişilebilirlik etiketleri (`alb`), profil satırı, menü ve yardım düğmesi etiketleri, küçük harfe çevirme (`lcN`, Türkçe İ/I) ve birkaç sabit metin dört dilde.

## Test (tarama/test/, Playwright; `node tara1.js ../../event360-uz-v35.html`)
- `tara1.js`: 31 ekran × 4 dil × 8 rol çizim + 390 px taşma. Sonuç 0 bulgu.
- `tara2.js`: tıklama taraması (1965 adım, ikinci seviye tıklamalar). Sonuç 0 hata; 200 "etkisiz" tıklama dosya indirme/yazdırma gibi ekranda iz bırakmayan düğmeler.
- `lay.js`: üst üste binme ve taşma (1440/1100/390). 0 bulgu.
- `fuzz.js`: tüm alanlara uç değer ve HTML. 0 hata, 0 çalışan kod.
- `p2.js` etkinlik ekleme/silme baskı testi, `p10.js` silme-geri alma, sınır, hata kartı, pencere odağı, `p17.js` ve `p18.js` kiosk imza + yedek tercüman sonrası tüm ekranlar.
- `probe.js` giriş anahtarını localStorage'a yazar; betikler dosya yolunu ilk argüman olarak alır.

## Bilerek dokunulmayan
- Firma, kişi ve etkinlik adları ile Kullanım rehberi adımları Türkçe kalır.
- `sade/` yaması (sol menü 9 satır) bu işin parçası değil; kullanıcı onayı bekliyor. v35 üstüne uygulanacaksa yeniden denenmeli.
