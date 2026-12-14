# Lojistik oyunu

Telefonda yatay oynanan, three.js ile yapılmış lojistik ve üretim strateji oyunu. Oyuncu Türkçe yazar, cevaplar Türkçe olur.

## Nerede yayında
- GitHub Pages (asıl oyun, ana ekrana eklenen uygulama): https://ertugrul0113-cmd.github.io/lojistik-oyunu/ (repo kökündeki index.html, tesis.html, world.json, manifest, simgeler).
- Claude artifact (eski yol, artık ikincil): slug 023d40b8-ed50-4cd5-ae98-5e021759d34e.
- Tasarım notları artifact'ı (tek doğru kaynak, her sürümde güncellenir): slug 912d1335-e3a6-4a31-a0e8-5f870459824d. Yeni bölümü "<strong>Sonraki adımlar:</strong>" satırının önüne ekle.

## Kökteki dosyaları elle düzenleme
Kökteki index.html ve tesis.html üretilir. Değişiklikler kaynak/ içinde yapılır, sonra derlenir:

    cd kaynak
    python3 game_patch.py && python3 game_patch2.py && python3 game_patch3.py && python3 game_patch4.py
    python3 tesis_patch.py && python3 tesis_patch2.py && python3 tesis_patch3.py && python3 tesis_patch4.py
    python3 gh_build.py      # kaynak/oyun/* -> repo köküne kopyalar, manifest ve simgeleri ekler

- kaynak/oyun/v01.html: harita sahnesi (taban). core2.html: oyun çekirdeği (CORE: kasa, saat, üretim, seferler, istatistik). panel.html: kontrol paneli.
- game_patch.py taban + core'u birleştirip kaynak/oyun/index.html yazar; 2, 3, 4 onu yerinde yamalar.
- tesis_patch.py kaynak/tesis/index.html'den kaynak/oyun/tesis.html yazar; 2, 3, 4 onu yamalar.
- Yeni değişiklik: yeni bir game_patch5.py / tesis_patch5.py yaz (R(a,b) her eski metnin tam bir kez geçtiğini doğrular) ya da kaynak dosyayı düzenle.
- core_patch4.py core2.html'e zaten uygulandı; tekrar çalıştırma.

## Test
kaynak/test/ içinde Playwright betikleri (t_v10.js, t_v11.js). three@0.128 gerekir: `cd kaynak/test && npm i three@0.128.0`, betiklerdeki t3/node_modules yolunu ona göre düzelt. Oyunu `python3 -m http.server 8765` ile kaynak/oyun klasöründen sun. Kayıt localStorage'da (anahtar lojistik_kayit); sürümler arasında eski kayıt yüklenebilmeli.

## Sıradaki işler
Oyuncunun notları; tasarruf yatırımları (güneş paneli, su kuyusu, mazot deposu) kontrol panelinde önce/sonra görünecek; nakliye firmaları ekranı; rakip isimleri; başka fabrikaların yükü; Yönetim/Banka ekranları hâlâ demo.
