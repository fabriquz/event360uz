# Organizasyon çemberi (#uz-cember) · UZ-v38 (25.12.2026) ile ana kaynakta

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
