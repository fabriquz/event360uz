# Giriş ekranını kaldırma (UZ-v37 · 25.12.2026)

Kullanıcı 25.12.2026'da "parolayı kaldır" dedi ve kartta "Canlı platformdan da kaldır" seçeneğini seçti.

- `python3 -I giris-kaldir-yamasi.py KAYNAK CIKTI`: `../giris/giris-ust.html` ve `../giris/giris.js` parçalarını kaynaktan tam eşleşmeyle çıkarır, VER'i UZ-v37 yapar, CHANGES'e satır ekler.
- Durum: ana kaynağa uygulandı (`kaynak/uz.src.html` = UZ-v37, önceki `kaynak/uz.src.UZ-v36.html`), `event360-uz-v37.html` üretildi.
- Platform artık doğrudan açılır; `localStorage['e360uz-g']` anahtarı kullanılmaz. Eski test betikleri (`tarama/test/probe.js`) anahtarı yine yazar, zararı yoktur.
- Geri eklemek için: `../giris/` klasöründeki parçalar ve `giris-yamasi.py` yerinde durur.
- Denendi: 31 ekran × 4 dil × 8 rol, kayıtlı giriş olmayan temiz tarayıcıda, 1440 ve 390 px; hata yok.
