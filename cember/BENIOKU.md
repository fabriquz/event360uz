# Organizasyon çemberi (#uz-cember) · UZ-v38 ile ana kaynakta, UZ-v39 ile kompakt düzen ve simülasyon (25.12.2026)

Kullanıcının isteği: mevcut tasarım görsel olsun; menü bir organizasyonun etrafında dönsün. Ortada organizasyon mekânı, solda etkinlik kartı, sağda kutucuklar; gerekenler seçilir, adımlar sırayla bitirilir.

- Önizleme: `python3 -I build.py` → `onizleme-cember.html` (kaynağa dokunmaz; bağ rotasızsa doğrudan çemberi açar).
- Kaynağa uygulama: `python3 -I cember-yamasi.py KAYNAK CIKTI`, sonra `python3 -I ../kaynak/build.py`. VER ve CHANGES'e dokunmaz (sürüm ana başlıkta verilir). İki kez uygulanmaz.
- Durum: kullanıcı 25.12.2026'da beğendi ve "vercele koy" dedi. UZ-v38 olarak ana kaynağa işlendi: `python3 -I cember-v38.py KAYNAK CIKTI` (yamayı uygular, VER, CHANGES ve arama açıklamasını yazar). Ayrı ekran olarak durur, menüde Ana sayfa'nın altında; Ana sayfa'nın yerine geçmedi.
- Aynı gün kullanıcı mekânın üstündeki gezi çizimini (kubbe ve iki kule) "cami gibi olmuş, yanlış anlaşılmasın" diye işaret etti; çizim katlanmış harita ve konum iğnesine çevrildi. Mekân çiziminde dinî yapı çağrışımı yapan şekil kullanılmamalı.

## Ekran
- **Sol:** etkinlik kartı (etkinlik seçimi, tür, şehir ve tarih, aşama çubuğu, katılımcı / alıcı / görüşme, role göre gelir / gider / kâr, Kartı aç, Yeni etkinlik), büyük hazır yüzdesi, başlık başlık ilerleme çubuğu, şimdiki adım.
- **Orta:** mekân krokisi (sahne, oturma düzeni, salonlar, B2B masaları, kiosk, stantlar; dışarıda otel, otobüs, yemek masaları, tren ve gezi haritası). Her bölge bir kutucuğa bağlıdır: seçilmeyen soluk ve kesik çizgili, başlayan renkli, biten onay rozetli. Çevresinde adım çentikleri ve altı başlık durağı. Bir başlık seçilince halka döner, seçili başlık sağa (panelin yanına) gelir.
- **Sağ:** seçili başlığın kutucukları (seçili olmayan kutucuğa tıklamak onu etkinliğe ekler), kutucuğun adımları (tıkla, bitti olur), Ekranı aç, Etkinlikten çıkar, Geri / İleri.
- Bu ekranda sol menü çekmeceye girer; üstteki Menü düğmesiyle açılır. Diğer ekranlar aynı kalır.

## Teknik
- Başlıklar ve kutucuklar `ROUTES` gruplarından okunur (`cmPhases`); menü değişirse çember de değişir. Adım metinleri `CMS_` içinde (26 kutucuk, 75+ adım, 4 dil). Listede olmayan ekran çembere girmez (ör. Fiyat ve tarifeler).
- Seçim: `MODS` içindeki kutucuklar etkinliğin `mods` alanını değiştirir (Etkinlikler ekranındaki modül seçimiyle aynı kayıt). Rıza, Mekân, Alan planı, Acil durum, Bülten için ek seçim `CMXS` içinde tutulur. Geri kalanlar her etkinlikte gereklidir. Seçimi yalnız yönetici ve Satış değiştirir.
- **Adım durumu örnektir:** etkinliğin aşamasından (`e.st`) hesaplanır, kullanıcı işaretledikçe `CMOV` ile değişir. Gerçek kayıtlara (teklif onayı, kioska aktarım, eşleştirme sayısı gibi) bağlamak açık iştir.
- `render` sarılır (`cmAfter`): `body.cm-on` sınıfı ve halkanın dönüşü. Veri öznitelikleri `data-cm…`; `data-cmr` kaynakta başka iş için kullanılıyor, kullanılmamalı. Sınıf adlarında `.c`, `.tb` gibi genel adlar kaynakla çakışır; hepsi `cm-` önekli.
- Denendi: 32 ekran × 4 dil × 8 rol hatasız; çemberde 360–1920 px arası 7 genişlik × 4 dilde yana taşma yok; koyu tema; tıklama, klavye (Enter), geri al, etkinlik değiştirme.

## UZ-v39 (25.12.2026): kompakt düzen, simülasyon, üst çubuk
Kullanıcının sözleri: "ortadaki menü bir etkinliğin simülasyonu olmalı", "dil bölümü tek butonla halledilir", "en üstteki soru işareti ne", "menü neden orada açılıyor", "yazılar okunmuyor ekran kötü" (koyu temada Yeni etkinlik penceresi), "her tarafı sade kompakt fonksiyonel bir ekrana dönüştür".
- Uygulama: `python3 -I cember-v39.py KAYNAK(UZ-v38) CIKTI`. `eski-v38/` içindeki eski `cember.css` ve `cember.js` kaynakta tam eşleşmeyle bulunur, yenileriyle değişir; `ust-cubuk.css` ve `ust-cubuk.js` eklenir. `build.py` ve `cember-yamasi.py` artık yalnız UZ-v37 kaynağı için geçerlidir.
- **Simülasyon:** başlıktaki "Simülasyonu başlat" etkinliği ilk adımdan son adıma oynatır: halka döner, mekân bölgeleri dolar, yüzde ve aşama ilerler. Duraklat, baştan başlat, çubuğa tıklayıp ileri geri git (klavyede ok tuşları), hız 1×, 2×, 4×, Bitir. Durum `cmSimI` sayısından hesaplanır (`cmDone` içinde); kayıtlar, `CMOV` ve etkinliğin aşaması değişmez. Simülasyonda adım işaretleme ve kutucuk ekleme kapalıdır. Başka ekrana geçince ya da etkinlik değişince biter. Açık pencere, dil menüsü ya da seçim kutusu varken bekler.
- **Kompakt düzen:** sol 240 px, sağ 336 px; açıklama paragrafları ve renk açıklaması kalktı (ipucu olarak duruyor); 1440×700 ekrana kaydırmadan sığar. Düzen ekran genişliğine değil boş alana bakar (`@container`).
- **Sol menü:** 1360 px ve üstünde her ekrandaki yerinde durur; Menü düğmesi gizler ya da gösterir (`localStorage['e360uz-cmsb']`). Daha dar ekranda çekmece olarak açılır.
- **Üst çubuk (her ekranda):** dil tek düğme (TR ▾, dört dil açılır listede); ? düğmesinde "Rehber" yazısı; çember ekranında ? beş adımlık kısa kullanımı gösterir.
- **Pencereler (.doc):** her temada beyaz kâğıttır; içindeki alanlar artık açık renk değişkenlerini kullanır (koyu temada koyu zemine koyu yazı hatası giderildi). Yeni etkinlik penceresinde alanlar üstten hizalı, tarih gün, ay, yıl, süre sırasında.
- Denendi: 32 ekran × 4 dil × 8 rol hatasız; 360–1920 px arası 7 genişlik × 4 dilde taşma ve kesilme yok; simülasyon (başlat, hız, duraklat, çubuk, klavye, son, bitir, ekran değişimi); dil menüsü (tıkla, Esc); menü gizle ve göster; koyu tema; telefon.

## UZ-v40 (25.12.2026): sade düzen
Kullanıcı v39'u Claude panelinde (dar pencere, koyu tema) görüp "bu derece karmaşık bir tasarım için çok çalıştın mı?" dedi; kartta "Mekân + tek halka + adımlar" seçti.
- Uygulama: `python3 -I cember-v40.py KAYNAK(UZ-v39) CIKTI` (`eski-v39/` içindeki dosyalar kaynakta tam eşleşmeyle bulunur, yenileriyle değişir).
- Ekran üç parça: **üst şerit** (etkinlik seçimi, şehir ve tarih, aşama, hazır yüzdesi, Simülasyon, Kartı aç, +), **mekân ve tek halka** (altı dilim, adı ve sayısı üstünde yazar; seçili dilim üste döner), **sağ panel** (kutucuklar, adımlar, Geri, Şimdiki adım, İleri).
- Kalkanlar: sol sütundaki etkinlik kartı (katılımcı, alıcı, görüşme, gelir, gider, kâr artık yalnız Etkinlikler ekranında), adım çentikleri halkası, başlık durakları ve etiket kutuları, mekân altındaki yazı hapı, üç noktalı durum ışıkları, sayfa başlığı ve açıklama satırı.
- Halka yazısı `textPath` ile çizilir; alt yarıdaki dilimin yolu ters yönde verilir ki yazı düz okunsun (`low`). Çizim alanı 540×540, mekân alanın %79'u.
- Dar pencerede Menü çekmecesi açılınca arka plan kararır, Esc ya da dışarı tıklama kapatır.
- Denendi: 32 ekran × 4 dil × 8 rol hatasız; 360–1920 px × 4 dilde taşma yok; 970×594 koyu (Claude paneli), 1440×700, 1440×900, telefon; simülasyon, dil menüsü, menü, koyu pencere.
