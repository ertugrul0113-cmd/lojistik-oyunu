# Lojistik oyunu

Telefonda yatay oynanan, three.js ile yapılmış lojistik ve üretim strateji oyunu. Oyuncu Türkçe yazar, cevaplar Türkçe olur.

## Temel ilke: ZOR OYUN
Oyuncu zor bir oyun istiyor. Her adım, her aşama ve eklenen her özellik bu temelle tasarlanır:
- Hiçbir şey düşünmeden alınacak kadar iyi olmamalı. Her yatırım ve kolaylık bir karardır: nakdi sıkıştırır, riski vardır ya da fırsat maliyeti taşır.
- Yatırımlar kendini uzun sürede öder (şimdilik 6-12 oyun ayı) ve çoğu baştan açık değildir, hedefle açılır.
- Para kolay gelmez: giderler sürekli akar, ay sonu ödemesi gerçek bir baskıdır. Yeni gelir kaynağı eklerken giderini ve sınırını da ekle.
- Ama haksız değil: olaylar önceden duyurulur, sayılar kartlarda açıkça görünür; zorluk oyuncunun kararlarından gelir, şanstan değil.
- Yeni bir özellik önerirken ya da sayı seçerken "bu oyunu kolaylaştırıyor mu?" diye sor ve cevabını oyuncuya söyle.

## Nerede yayında
- GitHub Pages (asıl oyun, ana ekrana eklenen uygulama): https://ertugrul0113-cmd.github.io/lojistik-oyunu/ (repo kökündeki index.html, tesis.html, world.json, manifest, simgeler).
- Claude artifact (eski yol, artık ikincil): slug 023d40b8-ed50-4cd5-ae98-5e021759d34e.
- Tasarım notları artifact'ı (tek doğru kaynak, her sürümde güncellenir): slug 912d1335-e3a6-4a31-a0e8-5f870459824d. Yeni bölümü "<strong>Sonraki adımlar:</strong>" satırının önüne ekle.

## Kökteki dosyaları elle düzenleme
Kökteki index.html ve tesis.html üretilir. Değişiklikler kaynak/ içinde yapılır, sonra derlenir:

    cd kaynak
    python3 game_patch.py && python3 game_patch2.py && python3 game_patch3.py && python3 game_patch4.py && python3 game_patch5.py && python3 game_patch6.py && python3 game_patch7.py && python3 game_patch8.py && python3 game_patch9.py && python3 game_patch10.py && python3 game_patch11.py
    python3 tesis_patch.py && python3 tesis_patch2.py && python3 tesis_patch3.py && python3 tesis_patch4.py && python3 tesis_patch5.py && python3 tesis_patch6.py && python3 tesis_patch7.py && python3 tesis_patch8.py
    python3 gh_build.py      # kaynak/oyun/* -> repo köküne kopyalar, manifest ve simgeleri ekler

- kaynak/oyun/v01.html: harita sahnesi (taban). core2.html: oyun çekirdeği (CORE: kasa, saat, üretim, seferler, istatistik). panel.html: kontrol paneli.
- game_patch.py taban + core'u birleştirip kaynak/oyun/index.html yazar; 2, 3, 4, 5 onu yerinde yamalar (5: Filo ekranı, nakliye firmaları, şehir kartında "Taşımayı firmaya ver"; 6: rampa sırası durumu; 7: Banka ekranı; 8: Yönetim ekranı, fazla mesai; 9: elektrikli tır şehir kartı; 10: dönüş yükü; 11: boş dönen araç %15 hızlı, ilerleme CORE.ilerle(y,t) ile hesaplanır).
- tesis_patch.py kaynak/tesis/index.html'den kaynak/oyun/tesis.html yazar; 2, 3, 4, 5 onu yamalar (5: tasarruf yatırımlarının tesiste görünmesi, 6: Rampa 2'nin kayda geçmesi ve rampa sırası; 7: depo içi gerçek stok, raf kodu, son konan palet; 8: dönen tırın tesise girişi CORE.asama ile).
- Yeni değişiklik: yeni bir game_patch12.py / tesis_patch9.py yaz (R(a,b) her eski metnin tam bir kez geçtiğini doğrular) ya da kaynak dosyayı düzenle.
- core_patch4.py core2.html'e zaten uygulandı; tekrar çalıştırma.

## Test
kaynak/test/ içinde Playwright betikleri (t_v10.js, t_v11.js, t_v12.js: tasarruf yatırımları, t_v13.js: nakliye firmaları, t_v14.js: rampa sırası, t_v15.js: banka, t_v16.js: depo içi, t_v17.js: yönetim ve fazla mesai, t_v18.js: elektrikli tır enerjisi, t_v19.js: dönüş yükü, t_v20.js: boş dönüş hızı). three@0.128 gerekir: `mkdir -p kaynak/test/t3 && cd kaynak/test/t3 && npm i three@0.128.0` (betikler t3/node_modules yolunu kullanır, kaynak/test içinden çalıştır). Oyunu `python3 -m http.server 8765` ile kaynak/oyun klasöründen sun. Kayıt localStorage'da (anahtar lojistik_kayit); sürümler arasında eski kayıt yüklenebilmeli.

## Durum (son oturum)
v0.7–v1.2 main'de ve GitHub Pages'te yayında (2026-12-14; v1.2: boş dönen araç %15 hızlı, AYAR.bosDonus=.85). Yeni işler için yeni bir çalışma dalı aç; main'e göndermeden önce oyuncuya sor.

### Sıradaki iş: Tır ve dorse marketi (taslak, kod yazılmadı)
Oyuncunun isteği: satın alma ve kiralama tek bir "market" çatısı altında; her aracın özellikleri (beygir gücü, dorse türü: frigo, tenteli, kapalı, açık, elektrikli, çift dorse) ve görseli.
- Çekiciler: Ekonomik 420 bg (ucuz, az yakar, ağır yükte/dağda yavaş), Standart 480 bg, Güçlü 540 bg (hızlı, çok yakar, çift dorse için şart), Elektrikli (mevcut v1.0 batarya/şarj kuralları).
- Dorseler: Tenteli 24 palet (kereste, kuru gıda, en ucuz), Kapalı kasa 24 (mobilya, tekstil), Frigorifik 20 (soğuk zincir, soğutma yakıt yer, gıda sektörüyle açılır), Açık kasa/platform (tomruk, mermer, ağır yük), Çift dorse 48 (güçlü çekici ister, sadece otoyol, yavaş). Kamyon (10 palet) ayrıca satılır.
- Her araç kartında "Satın al" ve "Kirala" yan yana; kiralık araçlar nakliye firmalarından (Trakya, Ergene, Marmara). Filo ekranındaki alma/kiralama markete taşınır, Filo sadece sahip olunanları gösterir.
- Zor oyun: dorse malla eşleşmeli (yanlış dorse = sipariş alınamaz), güçlü çekici çok yakar; sayılar henüz seçilmedi.
- Oyuncuya sorulan, CEVAP BEKLEYEN iki karar: (1) çekici ve dorse ayrı mı (bir çekiciye birden çok dorse, dorse rampada yüklenirken çekici başka işte) yoksa tek parça tır, dorse türü alırken seçilir mi? Claude'un önerisi: önce tek parça, dorse değiştirme sonra. (2) Görsel.
- Görsel: oyuncu evdeki bilgisayarı oturuma bağlayıp Higgsfield sayfasına bağlayacak, görselleri oradan çizdirmek istiyor (bu bulut oturumunda Higgsfield bağlayıcısı yoktu, ağ da izin vermiyordu). Not: tasarım notlarında "her şey three.js ile kodla, köşeli oyuncak tarzı" kararı var; Higgsfield görselleri bu tarza (beyaz-gri zemin, kırmızı vurgu, köşeli oyuncak) uygun istenmeli. Alternatif: kodla yapılmış dönen 3D vitrin.

## Sıradaki işler
Oyuncunun notları; rakip isimleri; İtibar kartı hâlâ demo; döviz ve çekler henüz yok.
