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
    python3 game_patch.py && python3 game_patch2.py && python3 game_patch3.py && python3 game_patch4.py && python3 game_patch5.py && python3 game_patch6.py && python3 game_patch7.py && python3 game_patch8.py && python3 game_patch9.py && python3 game_patch10.py && python3 game_patch11.py && python3 game_patch12.py && python3 game_patch13.py && python3 game_patch14.py && python3 game_patch15.py && python3 game_patch16.py && python3 game_patch17.py && python3 game_patch18.py && python3 game_patch19.py && python3 game_patch20.py && python3 game_patch21.py && python3 game_patch22.py && python3 game_patch23.py && python3 game_patch24.py && python3 game_patch25.py && python3 game_patch26.py && python3 game_patch27.py && python3 game_patch28.py && python3 game_patch29.py && python3 game_patch30.py && python3 game_patch31.py && python3 game_patch32.py && python3 game_patch33.py && python3 game_patch34.py && python3 game_patch35.py && python3 game_patch36.py && python3 game_patch37.py && python3 game_patch38.py && python3 game_patch39.py && python3 game_patch40.py && python3 game_patch41.py && python3 game_patch42.py && python3 game_patch43.py && python3 game_patch44.py && python3 game_patch45.py && python3 game_patch46.py && python3 game_patch47.py && python3 game_patch48.py && python3 game_patch49.py && python3 game_patch50.py && python3 game_patch51.py && python3 game_patch52.py && python3 game_patch53.py && python3 game_patch54.py
    python3 tesis_patch.py && python3 tesis_patch2.py && python3 tesis_patch3.py && python3 tesis_patch4.py && python3 tesis_patch5.py && python3 tesis_patch6.py && python3 tesis_patch7.py && python3 tesis_patch8.py && python3 tesis_patch9.py && python3 tesis_patch10.py && python3 tesis_patch11.py && python3 tesis_patch12.py && python3 tesis_patch13.py && python3 tesis_patch14.py && python3 tesis_patch15.py && python3 tesis_patch16.py && python3 tesis_patch17.py && python3 tesis_patch18.py && python3 tesis_patch19.py && python3 tesis_patch20.py && python3 tesis_patch21.py && python3 tesis_patch22.py && python3 tesis_patch23.py && python3 tesis_patch24.py && python3 tesis_patch25.py && python3 tesis_patch26.py && python3 tesis_patch27.py && python3 tesis_patch28.py
    python3 gh_build.py      # kaynak/oyun/* -> repo köküne kopyalar, manifest ve simgeleri ekler

- kaynak/oyun/v01.html: harita sahnesi (taban). core2.html: oyun çekirdeği (CORE: kasa, saat, üretim, seferler, istatistik). panel.html: kontrol paneli.
- game_patch.py taban + core'u birleştirip kaynak/oyun/index.html yazar; 2, 3, 4, 5 onu yerinde yamalar (5: Filo ekranı, nakliye firmaları, şehir kartında "Taşımayı firmaya ver"; 6: rampa sırası durumu; 7: Banka ekranı; 8: Yönetim ekranı, fazla mesai; 9: elektrikli tır şehir kartı; 10: dönüş yükü; 11: boş dönen araç %15 hızlı, ilerleme CORE.ilerle(y,t) ile hesaplanır; 12: tır ve dorse marketi, Market ekranı ve 3D vitrin; 13: sipariş serisi, büyük sipariş, bant seviyesi, otomatik tedarik, başlangıç kasası ₺125.000, firma tırı turuncu; 14: alma-kiralama dengesi, itibar, rakipler, döviz ve çekler; 15: gerçek dönemler, tomruk ithali, rakip tırı haritada, panel grafikleri; 16: v1.7 vardiya düzeni, kalan sipariş, tesiste başlangıç, 10× düğmesi, Süleymanpaşa tır kiralama, muhasebe tablosu; 17: ürün görselleri, urunSvg/urunCip, CORE.urunSvg; 18: v1.8 duyurulan olaylar; 19: sunta hattı; 20: navlun işleri; 21: Terminal ekranı, gar/havalimanı/liman; 22: v1.9 mobilya hattı; 23: v2.0 rakiplerin büyümesi, yatırım kredisi; 24: v2.1 denge, rakip özeti, limandan ürün seçerek ihracat; 25: v2.2 kapalıyken nakliye, tren/uçak/gemi kapasiteleri; 26: v2.3 40'lık konteyner palet sayıları ve navlunlar; 27: v2.4 depo büyütme; 28: v2.5 yönetim ofisleri; 29: v2.6 işçi morali ve tecrübe; 30: v2.7 oyuncu notları; 31: v2.8 müşteri büyümesi; 32: v2.9 bant %30 yavaş, rakiplerin anlatımı; 33: v3.0 tomruk fiyatı; 34: v3.1 gıda hattı, CORE.sehirListe; 35: rakip tırları şubelerden; 36: denge: itibar günlük tavanı, bant fiyatları, rakip kapma büyümesi; 37: v3.2 tekstil hattı ve tomruk kilidi uyarısı; 38: v3.3 kimya hattı; 39: v3.4 yapı hattı; 40: metal hattı; 41: görsel yuvaları (gorsel/liste.json); 42: dönem ve hat hedefleri denge; 43: v3.5 depo dolma uyarısı; 44: v3.7 haritadaki tırlara tekerlek; 45: v4.0 sürükleyicilik, arayüz kodu kaynak/v40_surukle.js'te; 46: v4.1 genel müdür tanıtımı kalktı, çekler görünür, çek vadesi kısaldı; 47: v4.2 Terminal takibi, arayüz kodu kaynak/v42_terminal.js; 48: v4.3 döviz ve Merkez Bankası, kaynak/v43_doviz.js; 49: v4.4 dolar alma, ithal tomruk kalktı; 50: v4.5 mazot tankı, enerji, haftalık ödeme, ihale, arayüz kaynak/v50_notlar.js; 51: v4.6 kurumlar vergisi; 52: v4.7 Ayarlar'da Sesi dene; 53: v4.8 oyun saati gerçek geçen süreyi sayar; 54: v4.9 ikinci kereste bandı Bant 1B).
- tesis_patch.py kaynak/tesis/index.html'den kaynak/oyun/tesis.html yazar; 2, 3, 4, 5 onu yamalar (5: tasarruf yatırımlarının tesiste görünmesi, 6: Rampa 2'nin kayda geçmesi ve rampa sırası; 7: depo içi gerçek stok, raf kodu, son konan palet; 8: dönen tırın tesise girişi CORE.asama ile; 9: firma tırı turuncu ve rampada yüklenir, depo içi rampa kapıları, dış arazi çim/bordür/ağaç; 10: v1.7 renkli ve geniş kampüs, gece/gündüz görüşü, üretim makinesine yaklaşma, depo yükleme rampaları görünümü, hızlı forkliftler, bant seviyesi kartta; 11: kart başlığında ürün görseli; 12: v1.8 kampüs dönemle büyür, yürüyen çalışanlar, window.tesisKamera; 13: Bant 3 mobilya binası; 14: tesis üst satırında Rakipler kutusu; 15: üretim binaları sektör renginde, SEKTOR_RENK; 16: kampüs yolları, çit geçitleri; 17: v2.7 gece derinlik düzeltmesi, sade sağ panel, araç kartı, hammadde kartında otomatik tedarik; 18: v3.0 depo binası S.depoSv ile büyür; 19: v3.1 gıda binası; 20: v3.2 tekstil binası; 21: v3.3 kimya binası; 22: v3.4 yapı ve metal binaları; 23: v3.7 tır modeli detayları, tirDetay; 24: v3.8 yol çizgileri; 25: v3.9 bina detayları, binaDetay; 26: v4.5 Enerji ve Su kartları gerçek veriyle, mazot tankı kartı; 27: v4.7 bant seviyesi düğmesi ve dokunulur bant etiketi; 28: v4.9 Bant 1B fabrika içinde, BANT 2 yerinde).
- Yeni değişiklik: yeni bir game_patch12.py / tesis_patch9.py yaz (R(a,b) her eski metnin tam bir kez geçtiğini doğrular) ya da kaynak dosyayı düzenle.
- core_patch4.py core2.html'e zaten uygulandı; tekrar çalıştırma.

## Test
kaynak/test/ içinde Playwright betikleri (t_v10.js, t_v11.js, t_v12.js: tasarruf yatırımları, t_v13.js: nakliye firmaları, t_v14.js: rampa sırası, t_v15.js: banka, t_v16.js: depo içi, t_v17.js: yönetim ve fazla mesai, t_v18.js: elektrikli tır enerjisi, t_v19.js: dönüş yükü, t_v20.js: boş dönüş hızı, t_v21.js: market, t_v22.js: v1.4 notlar paketi, t_v23.js: v1.5 denge, itibar, rakip, döviz, çek, t_v24.js: v1.6 dönem, ithal tomruk, rakip tırı, panel, t_v25.js: v1.8 olaylar, t_v26.js: sunta, t_v27.js: navlun, t_v28.js: terminal, t_v29.js: mobilya, t_v30.js: rakip büyümesi ve yatırım kredisi, t_v31.js: v2.1 Bursa dengesi, rakip kartı, ürünlü liman, t_v32.js: v2.2 kapalıyken nakliye ve kapasiteler, t_kayit.js: kayıt ve yeniden açılış, t_v33.js: depo büyütme, t_v34.js: ofisler, t_v35.js: işçi morali, t_v36.js: v2.7 rampada dolma, seri, itibar, navlun, hedefler, t_v37.js: v2.8 müşteri büyümesi, t_v38.js: v2.9 bant ve rakip anlatımı, t_v39.js: v3.1 gıda hattı ve rakip şubeleri, t_v40.js: v3.2 tekstil ve kilit uyarısı, t_v41.js: v3.3 kimya hattı, t_v42.js: v3.4 yapı ve metal; t_v43.js: v3.5 depo uyarısı; t_v44.js: v4.0 hız, görev, yol kararı, miras borcu; t_v45.js: v4.1 çek bildirimi ve vadesi; t_v46.js: v4.2 terminal panosu, plan, takip; t_v47.js: v4.3 döviz ve Merkez Bankası; t_v48.js: v4.4 dolar alma ve ithal tomruğun kalkması; t_v49.js: v4.5 haftalık ödeme, tank, enerji, ihale, muhasebe, v4.6 vergi; t_v50.js: v4.7 ihale kartı, çipler, bant düğmesi, sesi dene; t_v51.js: v4.9 ikinci kereste bandı; sim_bot.js: 1 yıllık denge botu, `node sim_bot.js 365`). three@0.128 gerekir: `mkdir -p kaynak/test/t3 && cd kaynak/test/t3 && npm i three@0.128.0` (betikler t3/node_modules yolunu kullanır, kaynak/test içinden çalıştır). Oyunu `python3 -m http.server 8765` ile kaynak/oyun klasöründen sun. Kayıt localStorage'da (anahtar lojistik_kayit); sürümler arasında eski kayıt yüklenebilmeli.

## Durum (son oturum)
v0.7–v1.2 main'de ve GitHub Pages'te yayında (2026-12-14; v1.2: boş dönen araç %15 hızlı, AYAR.bosDonus=.85). Yeni işler için yeni bir çalışma dalı aç; main'e göndermeden önce oyuncuya sor.

### v1.3 Tır ve dorse marketi (main'de, yayında)
- Araç tek parça: çekici (Ekonomik 420 bg, Standart 480, Güçlü 540, Elektrikli) + dorse (Tenteli 20, Kapalı kasa 20, Frigorifik 18, Açık kasa 20, Çift dorse 40) alırken seçilir; Kamyon 10 palet ayrı. Sayılar AYAR.market'te.
- Dorse yükle eşleşir: dönüş yükünde gıda frigo, mobilya/tekstil kapalı kasa ister. Kendi aracına aylık bakım+sigorta (kategori bakim). Tır yakıtı .28 L/km x çarpanlar (kamyon .22).
- Kilitler: kamyon 10 teslimat; frigo 5 dönüş yükü (S.donusSayisi); güçlü çekici 1 tır + ₺2,5M; çift dorse 2 tır + ₺3M ve güçlü çekici.
- Market ekranı (menüde Market): seçici, three.js dönen vitrin (vtArac), satın al/kirala, firma kartları. Filo sadece elimizdekiler.
- v1.5'te dengelendi: kiralar 2000/1700/3600 ₺/gün, kamyon ₺130k, std+tenteli ₺380k (fiyatlar ~3,2 kat) → 6-8 ayda öder.
- Higgsfield görselleri yapılmadı; vitrin kodla.

### v1.4 Oyuncu notları paketi (main'de, yayında)
- Sipariş serisi: siparişli şehre giden araç sipariş bitene kadar gidip gelir (S.seri, seriIsle, Filo'da "Seriyi durdur"); sefer gelirleri birikir, sipariş bitince tek seferde ödenir; süre dolarsa teslim edilen kısım %15 kesintiyle ödenir. Kartta sipariş toplamı görünür, sefer kârı görünmez.
- Büyük sipariş (AYAR.buyukSiparis): 40-120 palet, %20-30 prim, süre adet/8+2 gün, 3 teslimattan sonra çıkar.
- Üretim bandı seviyesi (AYAR.bantSv, Yönetim ekranı): 10→14→18 palet/vardiya, ₺1,2M/₺2M (v3.1: 28→39→50, ₺3M/₺5M), +₺30k maaş, +14 kW.
- Otomatik tomruk tedariki (S.otoTomruk, tesis kartı): 24 ton altına düşünce sipariş, %4 fark. Otomatik besleme yeni oyunda açık; dozer 10 dk.
- Yol haberleri dakika cinsinden. Market firma kartlarında yazı küçük.

### v1.5 Denge, itibar, rakipler, döviz ve çekler (main'de, yayında)
- İtibar (S.itibar, başlangıç 50, AYAR.itibar): zamanında +1, sipariş biter +2 (büyük +4), geç −3, yarım −5, iptal −6. Fiyat ±%10, sipariş sıklığı, büyük sipariş 55+, ihracat 65+ ve 15 teslimat. Üst çubukta itibar · kredi notu · karbon.
- Rakipler (Akın Kereste, Boğaz Orman Ürünleri): siparişlerin %35'ine teklif, fiyat %4 düşer, duyurulan sürede sefere başlanmazsa siparişi alır (rakipIsle). Yönetim'de Rakipler kartı.
- Döviz (AYAR.doviz): ihracat siparişi İstanbul'dan, %25 primli, € öder → S.doviz.eur; kur her gün değişir; Banka'da bozdurma, %1 makas.
- Çek (AYAR.cek): siparişlerin %30'u 30 gün vadeli çek (%8 fazla, risk kartta); kırdırma ayda %3,5, karşılıksızda rücu; avukat %50 ihtimalle 20 günde %10 payla tahsil.

### v1.6 Dönemler, tomruk ithali, rakip tırları, panel grafikleri
- Dönem artık gerçek (S.donem, AYAR.donemler): Esnaf → Bölge firması (40 teslimat, ₺4M ciro, itibar 55; ₺250k, +₺90k/ay ofis) → Ulusal firma (120, ₺15M, 65, 3 tır; ₺900k, +₺220k/ay) → İhracatçı (250, ₺40M, 75; ₺2M, +₺350k/ay). Alttaki Dönem düğmesi hedef penceresini açar, "geç" düğmesi orada. Ekip gideri kategori 'ofis', ay sonu kalemlerinde. İhracat İhracatçı döneminde açılır. Ücretsiz dönem önizlemesi kaldırıldı.
- Yerli tomruk aynı anda en fazla 2 tır (AYAR.yerliMax). İthal tomruk (AYAR.ithal, Bölge firması dönemi): 24 ton, $55/ton dolar kuruyla + ₺8.000 gümrük, 3 günde gelir; bugünkü kurla yerliden ~%5 pahalı, tesis kartında düğme.
- Rakip siparişi kapınca CORE 'rakip' olayı yayar; haritada rakibin tırı (Akın Bursa'dan, Boğaz İstanbul'dan) o şehre gider, Rakipler düğmesine bağlı.
- Panel Genel bakış: itibar ve € kuru 30 günlük çizgi (S.itGec, S.kurGec, S.usdGec), açık çekler kartı. ln(vals,labels,lo) alt sınır alır.

### v1.7 Oyuncu notları (main'de, yayında 2026-12-14)
- Vardiya düzeni (AYAR.vardiyaDuzen, S.vardiyaN, Yönetim > İnsan kaynakları): 1 vardiya 08–16, 2 vardiya 08–24 (+₺150k/ay), 3 vardiya 7/24 (+₺340k/ay). Bant her 8 saatte 10 palet (seviyeye göre). Çok vardiyada fazla mesai yok. vUygula() AYAR.vardiya'yı ayarlar.
- Toplu siparişte şehir kartı ve harita etiketi "kalan X / Y" gösterir, kartta ilerleme çubuğu.
- Oyun tesiste başlar (tesisteBasla). "Not al" kalktı; sağ altta 10× test hızı düğmesi (#notBtn.hiz, kaydedilmez). Kayıt silme Ayarlar > Kayıt.
- Süleymanpaşa Tır Kiralama: baştan açık, tek tır, ₺4.200/gün, en az 10 gün peşin. Filo'daki market kartı kalktı.
- Otomatik besleme besleme alanını dolu tutar (kapasite−4 altında taşır), açıkken tesis kartında elle aktar düğmesi yok.
- Bant seviyesi tesis kartında (P.bantSonraki, P.bantDugme, #tBant). Hedef aynı: 30 teslimat + ₺1,2M.
- Muhasebe: bugün / dün / 7 gün / 30 gün tablosu.
- Tesis: tesis_patch10 M() sRGB→doğrusal renk, 300 m arazi, komşu kampüs binaları (KOMSU), yollar, tepeler, 420 ağaç, tarlalar; Görüş düğmesi (saate göre/gündüz/gece, localStorage tesis_gorus); Üretim makinesi, Depo içine gir, Yükleme rampaları (rampaBak) görünümleri; içeride sadece Depo/Rampa ve Dışarı çık; forkliftler ~2 kat hızlı.
- Ürün görselleri (game_patch17, madde 17): kereste, tomruk, mobilya, kâğıt, tekstil, ambalaj, seramik, gıda için SVG çizimler (URUN_CIZ, window.urunSvg(tur,px)); sipariş kartı, dönüş yükü, Yönetim, market/filo Taşır satırı, tesis kart başlığı.

### v1.8 Olaylar, sunta, navlun, Terminal, kampüs (main'de, yayında 2026-12-14)
- OLAYLAR (yol, fabrika, depo, müşteri, piyasa) ve OLAY_PLAN: takvim (bayram, kar, asgari ücret) ve rastgele (mazot zam/indirim, sis, fuar, usta, sayım...). Her olay önceden duyurulur (Yönetim > Olaylar ve duyurular, takvim "Yaklaşan olaylar", haber şeridi .olH).
- Etkiler OB taban değerlerinden olayUygula() ile yeniden kurulur (kayıtta S.maasC, S.mazotC, S.sigortaEk...). yolC(k) sefer süresi, uretimC bant hızı, fiyatC satış fiyatı.
- Kararlı olaylar (secenek/sec) ve hazırlık alımları (al: kış lastiği, frigo bakımı, vantilatör, yangın tüpü) para ister; almazsan etki gelir.
- Bir yılda: mazot ~+%13, maaş ~+%21, kereste fiyatı ~+%17 (enflasyon gibi).
- Sunta hattı (game_patch19, AYAR.sunta, Yönetim kartı): Bölge firması + ₺6M satış, kurulum ₺3,5M, ekip ₺85k/ay, +45 kW. Kereste paleti 0,6 t talaş bırakır (silo 60 t, S.talas), sunta paleti 1,2 t talaş + ₺900 tutkal (kategori tutkal), vardiyada 8 palet. Depo ortak (stok(o), stokDus, depoTop). Siparişlerin %35'i sunta (o.urun), fiyat %20 düşük; sunta pazara satılmaz.
- Navlun (game_patch20, AYAR.navlun): 10 teslimattan sonra, 2 günde bir %60 ihtimalle Süleymanpaşa fabrikasının yükü (o.navlun, o.urun). Depodan yük gitmez, dorse uymalı (dorseUygun). Ücret mazotun ~2,1 katı. Teslimat sayısına ve ciroya yazılmaz (S.navlunSayisi), alınmayan ilan cezasız düşer.
- Terminal ekranı (game_patch21, AYAR.terminal, menüde Terminal, S.term): gar (Bölge firması; demiryolu şehirleri, 06/18 kalkış, 40 palet, en az 20 palet ücreti, palet-km ₺0,75 + ₺6.000, %10 gecikme), havalimanı (İhracatçı; 4 palet, ₺4.500/palet + ₺15.000), liman (İhracatçı; 20 paletlik konteyner, 3 günde bir gemi, navlun $, THC, varışta € döviz hesabına, haftalık ülke kotası, %15 gecikme). sipKalan/sipYolda yoldaki yükü sayar.
- Tesis kampüsü (tesis_patch12): Bölge firması satış ofisi + otopark, sunta hattı Bant 2 salonu + talaş silosu, Ulusal firma lojistik deposu, İhracatçı genel merkez kulesi; doğu/batı şeritte (|x| 76–96).

### v1.9 Mobilya hattı (game_patch22, tesis_patch13; main'de, yayında 2026-12-14)
- AYAR.mobilya, Yönetim kartı: Ulusal firma + sunta hattı + ₺15M satış; kurulum ₺6M, kalifiye ekip ₺160k/ay, +30 kW. Palet başına 2 palet sunta + ₺2.500 aksesuar (kategori mobilya), vardiyada 6 palet (S.mob, S.mobB, S.progM). Depo ortak.
- Siparişlerin %25'i mobilya (4-8 palet), fiyat kerestenin 2,6 katı; yalnız kapalı kasa dorse ya da kamyon (yukTur, dorseUygun; aracBos(km,tur) uygun aracı önce seçer). Nakliye firmasına verilmez, pazara satılmaz.
- Tesiste kuzeyde Bant 3 binası (x −60…−30, z −62).

### v2.0 Rakiplerin büyümesi ve yatırım kredisi (game_patch23; main'de, yayında 2026-12-14)
- AYAR.rakipBuyu, S.rakipD {guc,donem,sube}: günde +0,012 güç, bizden kaptığı sipariş +0,08, teklif verip bizim bitirdiğimiz −0,04. Güç 2/3/4 → Bölge/Ulusal/İhracatçı; her dönemde yeni şehre şube (10 gün önce duyurulur, S.rakipPlan). Şube şehrinde teklif ihtimali +0,15 ve başlama süresi ×0,75; dönem başına fiyat kırma +%1.
- Fiyat savaşı (S.fiyatSavas): Bölge firması+ rakip, günde %0,5 ihtimal, 5 gün önce duyurulur, 14 gün fiyatC ×0,92 (İhracatçı ×0,90).
- Satış temsilcisi (S.temsilci, Rakipler kartında şube başına Tut/Bırak): ayda ₺45k (ofis), o şehirde rakip teklifi %60 azalır, başlama süresi ×1,5.
- Yatırım kredisi (AYAR.yatKredi, YATIRIM, yatKredi/yatButon): sunta, mobilya, bant seviyesi kartlarında "Krediyle kur": %30 peşin, %70 kredi 36 ay, faiz politika+not farkı−2. Limit son 30 gün satış ×1,2 × not çarpanı. Banka kredi listesine k.yat ile girer. Kasa 10 gün üst üste eksi → muaccel, kredi notu −20.
- Rakipler kartı yeniden yazıldı (rakipHTML), eski teklif listesi "Rakip teklifleri" (rakipHTML0).

### v2.1 Denge, rakip özeti, bütün ürünlerin ihracatı (game_patch24, tesis_patch14; main'de, yayında)
- Denge: rakibin kendi şehri (AYAR.rakipBuyu.ev) şube bonusunu ancak rakip Bölge firması olunca verir (subeEtkin). Bursa'da erken rakip teklifi ~%45 → ~%32. Gar palet-km .75 → .9.
- Rakip özeti: üst çubukta "Rakipler" (#rakipBtn, CORE.rakipKisa/rakipPop), tesiste üst satırda #rkC kutusu ve #rkP kartı; kartta dönem, büyüme, şubeler, açılacak şube, fiyat savaşı, siparişlerimize teklifler (sefere başlama süresi). "Yönetim'de aç" tesisten oyunEkran('yonetim') ile gider.
- Liman ürün seçer: AYAR.terminal.liman.urun {kereste 20, sunta 20 ×0,8, mobilya 12 ×2,6} ve talep[ülke][ürün] çarpanı. termGonder('liman',ülke,ürün), S.limanUrun seçimi, S.term kaydında urun. Yeni ürün (gıda, tekstil...) eklenince urun ve talep listesine satır eklemek yeter; stok(o)/stokDus o ürünü tanımalı. Kota ülke başına, ürünler paylaşır.

### v2.2 Kapalıyken nakliye, kapasiteler, kampüs renkleri (game_patch25, tesis_patch15; main'de, yayında)
- Kapalıyken (6. parça kararı): takvim, üretim, maaş, sipariş süreleri durur; sadece yola çıkmış araçlar (S.yolda t>=t0), tomruk tırları ve kalkmış tren/uçak/gemi (S.term t>=kalk) gerçek süre kadar ilerler (kapaliYakala: zaman alanları −dk kaydırılır; HIZ ile 1 sa = 1 gün, en çok 60 gün). S.kapanis kaydet'te (sayfa görünürken) ve visibilitychange'de yazılır; yüklemede KAPALI0, ilk tick'te uygulanır. Arka plandan dönüşte de çalışır (iPhone ana ekran uygulaması).
- Tren: vagon 40, trende en çok 3 vagon (AYAR.terminal.gar.vagonMax); ücret vagon başına (vagonUcret: en az 20 palet + aktarma her vagonda). Dolu tren/uçuşta yük sonraki kalkışa yazılır (termYer).
- Uçak: uçuş başına 12 palet (A321 kargoda kiralanan alan), palet ₺9.000 + ₺15.000.
- Gemi: sefer başına 5 konteyner yeri (gemiKont, gemiBos); aynı ülkeye haftada gönderilen her konteyner fiyatı %8 kırar (doyma, en çok %40); kotalar IT 3, DE 3, GB 2, RU 4, AE 2, US 2.
- Bütün sektörler Tekirdağ kampüsünde kurulacak (oyuncu kararı); her üretim binası kendi renginde: SEKTOR_RENK (tesis): kereste kırmızı (ana bina), sunta yeşil, mobilya kahverengi, gıda sarı, tekstil mor, kimya mavi, yapı turuncu, metal koyu gri.

### v2.3 Konteyner ölçüleri ve kampüs yolları (game_patch26, tesis_patch16; main'de, yayında)
- 40'lık konteyner: kereste 24 palet (hacim), sunta 20 (ağırlık, ~26 t), mobilya 12 (hacimli); gemide 5 konteyner = 120 / 100 / 60 palet. Navlunlar 40'lık fiyatlara çekildi: IT $1.200, DE $1.800, GB $2.000, RU $1.400, AE $1.600, US $3.400.
- Kampüs yolları: iç halkanın kuzey yolu (z=-26,5) çit geçitlerinden doğuda sunta salonuna, batıda satış ofisine; batı kolu (x=-46,5) kuzey geçitten mobilya binasına; çevre yolu x=±74 ve z=-50, güneyde ana yola (z=48) bağlanır; lojistik deposu ve genel merkeze kısa bağlantılar. Ağaçlar bu yollara konmaz. Yeni üretim binaları bu yolların yanına kurulmalı.

### v2.4 Depo büyütme (game_patch27; main'de, yayında)
- AYAR.depoSv: kiralık küçük 60 (+30 ek raf ₺60k, ayda ₺6k) → Orta 400 (Bölge firması + ₺6M ciro; ₺1,8M, ayda ₺45k) → Büyük 1.000 (Ulusal + ₺20M; ₺4,5M, ₺110k) → Dağıtım merkezi 2.000 (İhracatçı + ₺50M; ₺9M, ₺220k). S.depoSv, S.depoRaf. depoTaban() olayUygula'da AYAR.depoKap'a yazılır (komşu depo +40 ile). Gider kategori 'kira', ay sonu kalemlerinde. Yönetim'de Depo kartı (depoHTML), YATIRIM.depo ile krediyle büyütme.
- Tesiste depo binası v3.0'da (tesis_patch18) görünür oldu.

### v2.5 Yönetim ofisleri (game_patch28; main'de, yayında)
- AYAR.ofisler, S.ofis, ofis(k). Etkiler olayUygula'da kurulur: sevkiyat (Bölge, ₺40k, ₺17k/ay) yükleme ×0,85; satın alma (Bölge, ₺30k, ₺16k) tomruk ×0,98; teknik (Ulusal, ₺50k, ₺20k) uretimC ×1,03 ve forklift arızası etkisiz; hukuk (Ulusal, ₺35k, ₺22k) cek.takipOran .8, sigorta ek primi yarı; dış ticaret (İhracatçı, ₺60k, ₺25k) beyan 0, makas .005, liman doyma .05. Maaşlar AYAR.ayGiderleri'ne 'ofis' olarak eklenir. Yönetim'de Ofisler kartı (ofisHTML), Kapat ile maaş durur.
- Muhasebe, İK, satış ofisleri baştan var sayılıyor (maaşlar genel 'Maaş ve SGK' içinde).

### v2.6 İşçiler: moral ve tecrübe (game_patch29; main'de, yayında)
- AYAR.ekip, S.moral (0-100), S.tecrube (gün), S.zam, S.zamGun, S.ikramiyeGun, S.dusukMoral, S.istifaBit. ekipGun() yeniGun'da; ekipC(t) uretimC'ye çarpan.
- Moral hedefi 65 + zam×150 − vardiya (2: −10, 3: −28) − fazla mesai 10 − zamsız her ay 4 (en çok 24; zam artırınca sıfırlanır). Moral günde 3 puan hedefe gider.
- Bant hızı: moral <25 ×0,8, <40 ×0,9, >80 ×1,03; tecrübe 120 günde +%5. Moral 5 gün 25 altında → istifa: o gün yarı hız, tecrübe −30 gün.
- Zam %5/%10/%15 maaş (ayGiderleri 'maas') ×(1+zam), kalıcı. İkramiye kişi başı ₺5.000, moral +15, 30 günde bir. Eski kayıtta zamsız sayacı yüklendiği günden başlar.
- İK kartında moral çubuğu, zam düğmeleri (data-y zam0-3), ikramiye düğmesi.

### v2.7 Oyuncu notları (game_patch30, tesis_patch17; main'de, yayında 2026-12-15)
Oyuncu oynayıp diğer seviyelerdeki hataları not edecek; bant 4 kat ve 24 tonluk tomruk tırı sonra dengelenecek.
- Bant 1 dört kat: AYAR.bantSv 40/56/72 palet/vardiya (eski 10/14/18). Tomruk tırı 24 ton, tır yine ₺30.000 (tomrukTon 1250); ithal 48 ton $27,5; oto tedarik eşiği 48 ton. Oyuncu istedi, "sonra indiririz": oyunu belirgin kolaylaştırıyor, denge sonra.
- Rampada dolma: gonder(k,n,km,donus,aid,hemen) depoda yük eksikse aracı S.seri'ye {bekle:1, sip:0 (pazar) ya da sipariş} koyar; seriIsle dolunca hemen=true ile gönderir. Bekleyen araç aracBos/aracDonus'a girmez (seride ikinci gönderme hatası buydu). Şehir kartı: "Rampada doldur, dolunca gönder", "Beklemeden gönder" (seriHemen), "Beklemeyi bırak". CORE.bekleyen(k), bosArac(), aracBilgi(id).
- İtibar: o.alindi (gonder, firmaGonder, termGonder, rampada bekleme) yoksa süresi dolan sipariş itibar düşürmez.
- Hedefler palet: hedefListe H.teslim → H.teslim×AYAR.hedefPalet(10) palet, S.paletTeslim (eski kayıtta teslimSayisi×8 ya da 35 günlük sevk). Diğer teslimSayisi kullanımları (büyük sipariş 3, ihracat 15, toplu 10) aynı.
- Hedefler ekranı: menüde Hedefler (SCR.hedef, CORE.hedeflerHTML), Dönem penceresinde "Bütün hedefler". Ana ekran uygulamasında Tam ekran düğmesi gizli.
- Harita: siparişsiz şehir etiketi "sipariş yok · pazar ₺X" (eskiden haftalık talep "130 palet istiyor" sipariş sanılıyordu); pazar tablosu "Pazar bilgisi (sipariş değil)". Sefer önizlemesi dolu yükle gelir ve tomruk dahil kâr; firma teklifinde zarar kırmızı.
- Navlun: yük Süleymanpaşa'dan alınır, rampa ve depo kullanılmaz (y.navlun, t0=T(), dur + AYAR.navlun.alim 40 dk); kartta "Navlun nedir?" açıklaması.
- Tesis: uzaklaştıkça camera.near büyür (gece zeminde çizgi bozulması), ışık havuzlarına polygonOffset; sağ panelde dışarıda sadece "Fabrikaya gir", Görüş saate göre (GOR='oto'); bandın başındaki tomruklar (LRL) besleme alanına bağlı; hammadde kartında Otomatik tedarik; Araçlarım'da araca dokununca kart (ne taşıyor, nereye, taşıyabildiği mallar, Haritada izle). Üst kutular telefonda 40 px. Test hızı 10× yanında 20× ve 30× (#hiz20, #hiz30, kaydedilmez; açık olana yeniden dokununca normal hız). Tesiste sim() hız kadar ara adımla çalışır, araçlar ve bant da hızlanır.

### v2.8 Müşteri büyümesi (game_patch31; main'de, yayında)
- Oyuncu sordu: teslim ettikçe sipariş büyüyor mu? Büyümüyordu (normal 5–12 palet sabit). Şimdi her şehrin müşterisi ayrı büyür.
- AYAR.musteri, S.musteri[k]: o şehre siparişle teslim edilen palet (kendi aracı, firma, tren, uçak; navlun sayılmaz). Eşikler 30/80/160/300/500 → sipariş ×1,25/1,5/2/2,5/3. musSv, musC, musEkle, musYazi (CORE.musYazi, CORE.musSv).
- ZOR OYUN: seviye başına fiyat %1 pazarlık, süre büyüklüğün yarısı kadar uzar (×3 sipariş 2 gün), rakip o şehirde siparişi kaparsa birikim %15 erir. Büyük sipariş, ihracat, acil, sözleşme ve ilk sipariş büyümez.
- Şehir kartında sipariş kutusunun altında "Müşteri seviyesi 2/5 · sipariş ×1,5 · fiyat −%2 · sonraki seviye 100/160 palet". Seviye atlayınca mesaj.

### v2.9 Bant %30 yavaş, rakipler açıkça anlatılır (game_patch32; main'de, yayında)
- AYAR.bantSv 28/39/50 palet/vardiya (v2.7'nin 40/56/72'sinin %30 altı). Genel müdür metni 28 palet. Oyuncu "seviye sistemi"ni sordu, sonra vazgeçti.
- Rakip teklifli siparişte şehir kartında kırmızı kutu (rakipKutu: kim, %4 indirim neden, geri sayım çubuğu o.rakip.t0→t, kaybedince/kazanınca ne olur, rampada beklemek sayılmaz). Harita etiketinde "⚔ Akın 2 sa". CORE.rakipBekliyor(o).
- CORE.rakipNasil(): "Rakipler nasıl çalışır?" açılır bölümü (AYAR sayılarından) rakipPop (üst çubuk, tesis) ve rakipHTML (Yönetim) başında.
- İlk rakip teklifinde genel müdür anlatır (S.rakipAnlat, GM extra). Rakip kapınca mesaj: araç yola çıkmadı · rakip büyüdü · müşteri soğudu.

### v3.0 Depo binası ve tomruk fiyatı (game_patch33, tesis_patch18; main'de, yayında)
- Tomruk: yerli tır 24 ton ₺48.000 (tomrukTon 2000; v2.7'de ₺30.000 kalmıştı). İthal 48 ton $46 + ₺8.000: yerliden ~%4 pahalı. Oyunu zorlaştırır.
- Tesis: Depo Orta/Büyük/Dağıtım merkezi olunca kuzeyde, çevre yolunun (z=-50) arkasında beyaz depo binası (ön yüz z=-58, x −4'ten doğuya 24/40/56 m; 3/5/7 mavi kapı, yanaşmış dorseler, asfalt). Alan x −10…60, z −80…−49 ağaçsız; gıda binası buraya konmaz. GROW.key depoSv içerir.

### v3.1 Gıda hattı, rakip şubeleri, denge (game_patch34-36, tesis_patch19; main'de, yayında)
- Gıda hattı (Bant 4, AYAR.gida, S.gidaHat, S.gida, S.gidaB, S.progG, S.gidaDur): Trakya süt ürünleri. Ulusal firma + ₺12M kereste satışı + frigorifik dorseli araç (hedef H.frigo). Kurulum ₺8M (krediyle de, YATIRIM.gida), ekip ₺180k/ay, +40 kW (stok varken hep). Vardiyada 10 palet, palet başına ₺4.500 süt ve ambalaj (kategori gida). Siparişlerin %25'i gıda (6–12 palet, keresteden 2,2 kat, süre ×0,75), yalnız frigo dorse; firma ve kamyon taşımaz, pazara satılmaz, rakipler teklif vermez. Depodaki gıdanın günde %8'i bozulur (gidaGun, S.gidaBozK/gidaBoz). Yönetim kartında "Bandı durdur". Liman: 'gıda' 20 palet frigo konteyner ×2,2, talep RU 1,15, AE 1,25. Ürün anahtarı 'gıda' (ı ile), AYAR anahtarı gida.
- Tesis: gıda binası ana yolun güneyinde (x −32…−4, z 56,5…68,5; sarı SEKTOR_RENK.gida), kapılar yola bakar, çatıda soğutma, önünde süt tankeri. Alan x −38…2, z 50…72 ağaçsız.
- Rakip tırları: sabit süs tırları kalktı; rakipFilo() her rakibin merkezi↔şubeleri ve merkezi↔Tekirdağ hatlarında dönem+1 tır (en çok 3) yürütür, 3 sn'de bir şube değişimini kontrol eder. Kapma tırı en yakın şubeden çıkar (rakipCikis). Siparişsiz şehir etiketinde "Akın şubesi / merkezi" (SUBE).
- Denge (60 günlük otomatik oyunla ölçüldü, tek kiralık kamyon): itibar günde en çok +1,5 (70 üstü +0,75, 85 üstü +0,4; S.itGunD/itGunT), eskiden 16. günde 100 oluyordu. Bant seviyesi ₺3M/₺5M (~1 ayda ödüyordu). Rakip kapma büyümesi .08 → .04 (Akın 56 günde Ulusal oluyordu; şimdi ~46. günde Bölge). Ölçüm: 56. günde kasa ~₺2,7M, ay sonunda ₺150 bine kadar iniyor.
- Ölçüm betiği: CORE.sehirListe() ile km; bot boştaki araçla en yakın siparişe ya da pazara gönderir (gonder(...,hemen=true)).

### v3.2 Tekstil hattı, tomruk kilidi uyarısı (game_patch37, tesis_patch20; main'de, yayında)
- Tekstil (Bant 5, AYAR.tekstil, S.tekHat, S.tekstil, S.tekB, S.progX, S.tekDur): hazır giyim. Ulusal firma + ₺18M kereste satışı. Kurulum ₺7M (krediyle de, YATIRIM.tekstil), ekip ₺200k/ay, +35 kW. Vardiyada 8 palet, palet başına ₺5.500 iplik ve kumaş (kategori tekstil). Sipariş 5–12 palet, keresteden 2,8 kat; kapalı kasa dorse ya da kamyon, firma taşımaz, rakip teklif vermez.
- Koleksiyon sezonu (tekSezon): Şubat–Nisan ve Ağustos–Ekim (takvimAy 1-tabanlı). Sezonda siparişlerin %30'u tekstil, fiyat ×1,15; sezon dışında %7, fiyat ×0,85. Sezon biterken depodaki tekstilin %30'u outlet'e palet ₺3.000'e gider (S.tekAy). Bitişten 7 gün önce uyarı. Yönetim kartında sezon yazısı ve "Bandı durdur".
- Liman: 'tekstil' 16 palet konteyner ×2,8, talep IT 1,05, DE 1,15, GB 1,1.
- Tesis: mor tekstil binası ana yolun güneyinde gıdanın doğusunda (x0=27, z 56,5…68,5, 30×12 m, testere dişi çatı, 3 kapı, dorse). Alan x 8…46, z 50…72 ağaçsız.
- Kilit uyarısı (kilitUyari, günlük): kasa bir tır tomruğa yetmez, tomruk yarına yetmez ve yolda tomruk yoksa acil bildirim "Bant duracak: tomruk parası yok" (CORE.on.kilit, Banka'ya gider), çıkış yollarını yazar.

### v3.3 Kimya hattı (game_patch38, tesis_patch21; main'de, yayında)
- Kimya (Bant 6, AYAR.kimya, S.kimHat, S.kimya, S.kimB, S.progK, S.kimDur): Ergene OSB boya, vernik, tutkal. Ulusal firma + sunta hattı kurulu (hedef H.sunta) + ₺20M kereste satışı. Kurulum ₺9M (krediyle de, YATIRIM.kimya), ekip ₺220k + çevre izni ₺30k/ay, +50 kW. Vardiyada 6 palet.
- Hammadde dolarla: palet $110 × S.kur.usd + ₺400 atık (kimMaliyet, kategori kimya). Sipariş %20, 4–10 palet, keresteden 3 kat, rakip teklif vermez.
- ZOR: tehlikeli madde, yalnız tenteli ya da kapalı kasa dorseli tır ('kimya' bu dorselerin mal listesinde; kamyon ve firma taşımaz, pazar yok). Depoda en çok 30 palet (depoMax), dolunca bant durur (kimB 'sinir').
- Bağlantı: bant açıkken (kimAcik) sunta tutkalı ×0,5, mobilya aksesuarı −₺600. Liman 18 palet ×3, talep RU 1,1, AE 1,2, US 1,1. Ürün görseli URUN_CIZ.kimya (IBC tank, varil).
- Tesis: mavi bina gıdanın batısında (x0=−58, z 56,5…68,5, 24×12), doğusunda üç tank ve boru köprüsü, önünde dorse. Alan x −74…−34, z 50…72 ağaçsız.

### Bot testi (2026-12-15, sim3.js: sipariş taşır, pazara satar, tır alır, dönem atlar, hat kurar)
- Dikkatli bot (yalnız yükü tam olan siparişi alır): Bölge 36., Ulusal 87., İhracatçı 138. gün; 1 yılda ₺223M ciro, kasa ~₺10M. Dönemler hızlı: hedefler bant 28 palet/vardiya olmadan önce kondu.
- Aceleci bot (yükü eksik siparişe de gider): her gün "sipariş yarım kaldı −5", itibar 75. günden sonra 0–20; Ulusal'a geçemez. Günlük +1,5 tavanına karşı cezalar tavansız.
- Terminal: gar Bölge firmasıyla, havalimanı ve liman İhracatçı'yla açılır.

### v3.4 Yapı ve metal hatları, denge, görsel yuvaları (game_patch39-42, tesis_patch22; main'de, yayında 2026-12-15)
- Yapı (Bant 7, AYAR.yapi, S.yapiHat, S.yapi, S.yapiB, S.progY, S.yapiDur; ürün 'yapı', AYAR anahtarı yapi): briket, gazbeton, alçıpan. Ulusal + ₺80M satış; kurulum ₺10M (krediyle de), ekip ₺240k/ay, +60 kW. Vardiyada 14 palet, ₺3.400 hammadde, fiyat keresteden 1,5 kat. Sipariş 10–30 palet, süre ×1,6, %60'ı 60 gün vadeli müteahhit çeki (prim ×1,1, risk %8–25). Kış (Ara–Şub, yapiKis) sipariş ×0,3, fiyat ×0,9. Tenteli ya da açık kasa dorse, nakliye firması olur; kamyon ve kapalı kasa olmaz, pazar yok, rakip teklif vermez. Liman 18 palet ×1,5 (AE 1,3, RU 1,1).
- Metal (Bant 8, AYAR.metal, S.metHat, S.metal, S.metB, S.progT, S.metDur, S.sac ton, S.sacYol [{t,ton}]): raf ve profil. İhracatçı + ₺160M; kurulum ₺14M, ekip ₺260k/ay, +90 kW. Vardiyada 6 palet, palet 0,5 t sac, fiyat 3,6 kat. Sac bobini 24 t $640/t × kur + ₺12.000 (sacTeklif, CORE.sacAl), 3 günde gelir, saha 72 t (yolda dahil), otomatik tedarik yok; sac biterse bant 'sac' durur, metalGun() günlük kilit uyarısı; kapalıyken bobin yolda ilerler. Yalnız açık kasa dorse (firma, kamyon, diğer dorseler olmaz). Liman 20 palet ×3,6 (US 1,15, AE 1,1).
- Tesis: yapı turuncu bina x 54…78, z 56,5…68,5 (silolar, briket paletleri); metal koyu gri bina arka sırada x 57…83, z 78…90 (sac bobinleri, profil yüklü açık kasa); x=51'de ana yoldan inen yol. Alan x 46…90, z 50…96 ağaçsız. GROW.key yapiHat, metHat içerir.
- Görsel yuvaları (game_patch41): kaynak/oyun/gorsel/liste.json'daki 'urun-<ad>' için urunSvg SVG yerine gorsel/urun-<ad>.webp kullanır (GORSEL_AD: kagit, gida, yapi ASCII). gh_build gorsel klasörünü köke kopyalar. Higgsfield istemleri ve kurallar: kaynak/GORSEL_REHBERI.md. Higgsfield 3D vermez, yalnız 2D kart görselleri için.
- Denge (game_patch42, sim_bot.js ile ölçüldü): dönem hedefleri Bölge 100 teslim (1.000 palet) + ₺9M, Ulusal 300 + ₺35M, İhracatçı 700 + ₺120M. Hat hedefleri sırayla: sunta Bölge + ₺14M, mobilya Ulusal + ₺45M, gıda ₺50M, tekstil ₺60M, kimya ₺70M, yapı ₺80M, metal İhracatçı + ₺160M. Depo Orta ₺12M, Büyük ₺40M, Dağıtım ₺120M. Bant seviyesi 2: 60 teslim, 3: 150 teslim + ₺15M. Kusursuz bot: Bölge ~41–57., Ulusal ~111., İhracatçı ~197. gün (eskiden 21/64/112). Gerçek oyuncu daha yavaş.
- Bot notu: 240. günden sonra depo hatların satılmayan ürünleriyle dolunca kereste üretimi duruyor; oyuncu bandı durdurmalı (bilerek bırakıldı, ZOR OYUN).
- Bilerek değiştirilmeyen: yarım sipariş cezası (−5) tavansız kaldı, itibarın günlük artış tavanı aynı; aceleci oyuncunun cezası kendi kararı. Gıda ve tekstil sayıları oyuncu notlarını bekliyor.

### v3.5 Depo dolma uyarısı (game_patch43; main'de, yayında 2026-12-15)
- depoUyari(gunluk): ortak depo %80, %90, %100'e varınca acil bildirim (emit 'kilit' nesneyle {t,s,go:'yonetim'}): içindekiler (depoDagilim), en çok yer kaplayan ürün, çıkış yolları. Doluluk sürerse 3 günde bir yinelenir (S.depoUyK, S.depoUyGun), %75 altında sıfırlanır. Yalnız ikinci üretim hattı kuruluysa çalışır (keresteyle küçük depo hep dolar). tick ve yeniGun'dan çağrılır.
- on.kilit artık nesne de alır (string gelirse eski "tomruk parası yok" başlığı, Banka). Metal sac uyarısı kendi başlığıyla Yönetim'e gider.
- Yönetim > Depo kartında "İçinde: kereste 51 · yapı 20" satırı. Oyunu kolaylaştırmaz, yalnız görünür yapar.

### v3.6 Ürün görselleri (kaynak/gorsel_uret; main'de, yayında)
- 12 ürün görseli Higgsfield yerine kodla üretildi: kaynak/gorsel_uret/urunler.js her ürünü euro paletin üstünde three.js ile kurar (izometrik, yumuşak ışık, saydam arka plan); `cd kaynak/gorsel_uret && node uret.js` → kaynak/oyun/gorsel/urun-*.webp (256×256, içeriğe kırpılmış, 5–15 KB) ve liste.json. Sonra gh_build.py. Ürün eklenince URUN'a bir işlev ve game_patch41 GORSEL_AD'a ad eklenir.
- Görsel değişiklik, oyunu kolaylaştırmaz.

### v3.7 Tır modeli (tesis_patch23, game_patch44; main'de, yayında)
- Tesis makeTruck sonuna tirDetay(g,dorse): yan camlar, ızgara, güneşlik, aynalar, rüzgârlık, egzoz, yakıt depoları, çamurluk, jant göbeği, stop lambaları, kapı çizgisi, yan lambalar. Parçalar grubun sonunda: tirRenk'in ilk 7 çocuğu aynı.
- Haritadaki truck(): 6 tekerlek (TEKER) ve stop lambası. Görsel, oyunu kolaylaştırmaz.

### v3.8 Tesis yolları (tesis_patch24; main'de, yayında)
- ROAD (ana yol z=48, x=±100, z=-112) koyu asfalt 0x6c737b (eskiden beton gibi açık). Kenarlarda sürekli beyaz çizgi (çıkış ağızlarında boşluk), kampüs kapılarının önünde (x −46,5 ve 55,5) zebra, x ±74, −46,5, 55,5 çıkışlarında dur çizgisi (z 44,9), kapı ağızlarında ve iç halkada yön okları (okG, sağdan trafik). Sonraki görsel adaylar: bina detayları, harita şehir binaları.

### v3.9 Bina detayları (tesis_patch25; main'de, yayında 2026-12-15)
- buyumeKur içindeki bina() sonunda binaDetay(g,x,z,w,dd,h): koyu kaide, köşe pilastırları, ön/arka cephede saydam panel çizgileri, çatıda havalandırma kutusu ve fan (w/9 adet), cephede LHEAD duvar lambaları (gece yanar), dipte çiçeklik. Komşu binalara kaide ve panel çizgisi. Sonraki görsel aday: haritadaki şehir binaları.

### v4.0 Sürükleyicilik (game_patch45 + kaynak/v40_surukle.js; main'de, yayında 2026-12-16)
Oyuncu: "oyun güzel ama sürükleyici değil, tır gönderdikten sonra beklerken sıkılıyorum". Hepsi istendi.
- Hız: sağ altta 1× / 3× / ⏩ Atla (#hizK). Atla 30× sarar; teslim, dönüş, yeni sipariş, tomruk, kilit, duyuru, rakip, yol kararı, yeni gün ya da 1 gün dolunca durur. Seçilen hız SET.hiz'de. 10×/20×/30× test düğmeleri gizli: Ayarlar > "Test hızı düğmeleri" (SET.test, body.testHiz).
- Ses: WebAudio ile kodla (dosya yok): para, korna+motor (sefer), teslim, sipariş, fren (tomruk), uyarı, rakip, telsiz (yol kararı), kutlama, görev. Ayarlar > Ses efektleri (SET.ses). window.oyunSes(k).
- Ödül: kasa sayacı akar (window.kasaAnim, kasaYaz başında), uçan +₺/−₺ (hareket → duy('para')), kutlama penceresi (window.oyunKutla): ilk teslimat, dönem, müşteri seviyesi (duy('musteri')), çıraklık bitti, miras borcu bitti.
- Çekirdek: DINLE + duy(e,a) (emit'ten sonra çağrılır; tesis iframe'ine gitmez), CORE.dinle(f), CORE.yolOde, CORE.odul, CORE.itibarDeg, CORE.ilr. Arayüz bloğu {...} içindeki SET/saveSet window'a açıldı.
- Görevler (S.gorev {l,i,ok,c,sonT}, #gorK sol üstte, varsayılan tek satır, SET.gorAcik): önce 5 öğretici (sefer, teslim, tomruk, sipariş bitir, 40 palet), sonra hep 3 kısa görev: bugün N palet, şehre N palet, rakipten önce kap, 3 zamanında teslim, dönüş yükü, itibar +3 (ödül ₺10k×dönem), 7 günde satış +%15. Ödül itibar +1/+2 (günlük tavanı geçer, küçük). Süresi dolan görev cezasız düşer.
- Yol kararları: gidişte %35–60 arasında, sefer ≥40 oyun dk ise, sans min(.5, 1,5/araç sayısı), aralarında en az 60 oyun dk (S.yolKararT). Tır durur (y.bek={at,d}, ilr'de), kart (#yolK) iki seçenek: yol çalışması, yorgun şoför, kantar, kestirme, ucuz mazot, müşteri acele, otoyol kaza, sağanak. 60 oyun dk cevap yoksa ilk seçenek + beklenen süre. Masraf kategori 'yol'. Beklenen değer hafif eksi: oyunu zorlaştırır.
- Rakip patronları: Kenan Akın (Akın Kereste) ve Selim Boğazlı (Boğaz) mesaj balonu (#rkM): sipariş kapınca, biz kapınca, şube, dönem atlayınca, ay sonu kasa ₺60k altındaysa tesisi satın alma teklifi. Aynı patron 90 oyun dk'da bir.
- Miras borcu (yalnız yeni oyun, AYAR.miras {borc:480000, ay:12}): faizsiz banka kredisi k.miras, ilk ay ödeme yok, sonra ₺40k taksit (bankaKalem'de ayrı satır). Görev panelinde ilerleme çubuğu. Bot (150 gün): dikkatli oyuncuyu zorlamıyor (30. gün kasa ₺1,3M; Bölge 44., Ulusal 95.); insan oyuncuda ilk 2 ay baskı. Gerekirse borç büyütülür.

### v4.1 Oyuncu notları (game_patch46; main'de, yayında 2026-12-16)
- Genel müdürün 10 adımlık tanıtımı kalktı (gmBasla → gmStart(GM.length)); görevlerdeki öğretici adımlar yerine geçti. Tek seferlik açıklamalar (ilk rakip teklifi, dönem ipucu) kalır. Ayarlar'daki "İpuçlarını baştan başlat" kalktı.
- Çekler görünür: oyuncu "teslimattan sonra çek verildi mi belli olmuyor" dedi (teslim mesajı "ödendi" diyordu, kasa değişmiyordu). Artık teslim yazısı ve bildirimi "₺X çek alındı, N gün vadeli" der; kalıcı acil bildirim (Banka'ya gider, kırdırma tutarıyla), uçan "📄 ₺X çek"; vadede "Çek tahsil edildi", karşılıksızda acil bildirim. Çekirdek: duy('cek',c), duy('cekSon',{c,ok}), y.sipCek.
- Vade: oyuncu "bozdurma süreleri çok uzun" dedi (30 gün = 1× hızda 30 gerçek saat). AYAR.cek vadeGun 30 → 10, prim 1,08 → 1,04; yapı cekVade 60 → 20, cekPrim 1,1 → 1,06. Para erken gelir (kolaylaştırır), çekli siparişin primi yarıya indi (dengeler). Kırdırma zaten anında.

### v4.2 Terminal takibi (game_patch47 + kaynak/v42_terminal.js; main'de, yayında 2026-12-16)
Oyuncu: "tren, uçak, gemi teslimatı belli değil, sadece bir tuş ve süre çıkıyor; daha ayrıntılı, güzel, sıkıcı olmayan".
- Kalkış panosu (.tkPano, Terminal ekranının başında): sıradaki 2 tren, 2 uçuş, 1 gemi; saat (+1g), doluluk çubuğu, kalan, durum (ZAMANINDA / YÜKLENİYOR <2 sa / KAPI KAPANIYOR <30 dk / DOLU). 500 ms'de yenilenir.
- Gönderirken sevkiyat planı (#plK): document'ta capture ile [data-t] tıklaması yakalanır; rota durakları, kalkış/varış, sipariş süresi ve "Yetişir / Geç kalır −%X", ücret dökümü, gelir, kâr, gecikme riski, tırla karşılaştırma; liman için navlun, THC+beyan, € gelir ve kâr, kota, doyma, vergi. "Gönder" CORE.termGonder.
- Canlı takip (.tkK, eski "Yoldaki yükler" yerine): durak çizgisi (GAR, DENIZ rotaları), ilerleyen 🚆/✈️/🚢, şu anki yer, varış süresi ve saati, ücret/kâr ya da €, sipariş yetişir mi, vagon/uçak/gemi doluluğu, seyir defteri. Önceden kurulan gecikme (x.gec) yolun %45'inde ortaya çıkar (x.varis0 asıl varış).
- S.term kaydına varis0, gon, ucret, km (liman: gider); kapaliYakala bunları ve karar zamanlarını kaydırır. termIsle duy('termVaris',x). api: garKalk, havaKalk, limanKalk.
- Yolda kararlar (#tmK, şans .4, yolun %25–60'ı, S.yolKararT ortak 60 dk): tren hat bakımı (+6 sa ya da kamyona aktar ₺150/palet+4.000), vagon arızası; uçak X-ray (+3 sa ya da ₺4.000), sis; gemi fırtına (+1 gün ya da rota ₺~$450), gümrük (+2 gün ya da ₺15.000). Cevapsız 60 oyun dk → ilk seçenek. Kategori 'yol'.
- Haritada sağda 🚆 1 · 🚢 2 göstergesi (#tkChip) Terminal'i açar; kalkışta toast+ses, varışta bildirim (+ uçan € döviz), Atla durur.
- ZOR OYUN: plan yalnız var olan sayıları gösterir; kararlar süre ya da para ister (zorlaştırır).

### v4.3 Döviz ve Merkez Bankası (game_patch48 + kaynak/v43_doviz.js; main'de, yayında 2026-12-16)
Oyuncu: "hesabımdaki dolar euroyu, Merkez Bankası'nı, dolar euro kurunu göremiyorum".
- Banka ekranının başında .pyW (CORE.bankaHTML sarılır): Döviz hesabım (€ ve $, ₺ karşılığı, bozdur düğmeleri data-d boz:all/half), Kurlar (€ ve $, bugünkü değişim ▲▼, 30 günde %, S.kurGec/S.usdGec çizgisi), Merkez Bankası (politika faizi, açıklanan karar rozeti, sonraki karar, bugünkü kredi ve mevduat faizi), Döviz nereden gelir nereye gider (€: ihracat siparişi, liman; $: ithal tomruk, kimya, sac, navlun; kilitliler soluk). Eski Merkez Bankası ve Döviz hesabı kartları kalktı (Çekler kaldı).
- Üst çubuk döviz kutusu (#dovizB): €bakiye · $ (varsa) · N çek, küçük yazıyla €₺ ve $₺ kuru; eski 1,5 sn'lik yazıcı kaldırıldı. Dokununca CORE.dovizPop: euro, dolar, iki kur ve değişim, Merkez Bankası, çekler, "Banka'da aç". Pencere açıkken görev şeridi gizli.
- Miras borcu bankada "Miras borcu · faizsiz"; çek kırdırma oranı "%3,5". api: mevFaiz, ihracatAcik. $ hesabı hiçbir yerden dolmuyor (dolar yalnız gider); ileride döviz alma eklenebilir.
- Yalnız görünürlük, oyunu kolaylaştırmaz.

### v4.4 Dolar alma, ithal tomruk kalktı (game_patch49; main'de, yayında 2026-12-16)
Oyuncu: "ithal tomruk saçma, bir bedelle tomruğu istediğin kadar alabiliyorsun" ve döviz alma yeri istedi.
- İthal tomruk kalktı: tesis kartındaki düğme, dönem metni; CORE.ithalSiparis false döner (eski kayıtta yoldaki ithal tır yine gelir). Yerli tomruk sınırı (aynı anda 2 tır) tek yol.
- Dolar alma (CORE.dolarAl(m), dolarSat(m), %1 makas, kategori 'dovizAl', PLDIS'te): Banka'da $1.000/$5.000/$20.000 al ve hepsini sat (data-dv). dolarPlan(usd,makasli) → {usd,kul,tl}, dolarKullan(dp,kat,t). Dolar giderleri önce dolar hesabından: kimya hammaddesi (palet $110), sac bobini, gemi navlunu; yetmeyen kısmı o günkü kurla ₺.
- ZOR OYUN: dolar tutmak kur riskine karşı korur ama alırken ve satarken %1 makas, mevduat faizi kaybı; ithal tomruğun kalkması tomruğu sıkıştırır (zorlaştırır).

### v4.5 Oyuncu notları (game_patch50 + kaynak/v50_notlar.js, tesis_patch26; main'de, yayında 2026-12-17)
- Görev çubuğu (#gorK) çentikli iPhone'da sol menünün "Tesis" yazısına biniyordu: left'e env(safe-area-inset-left) eklendi.
- Mazot tankı: otomatik doldurma kasada ay sonu giderinin tamamı yoksa hiç almıyordu. Artık sıradaki ödemeyi ayırır, kalanla alabildiği kadar (en az 300 L) alır, her gün ve her seferden sonra bakar; dolmadıysa nedeni S.tankNot, kartta görünür. Tank seviyeleri AYAR.tankSv: 3.000 → 6.000 L (₺55k, 40 teslim, ayda ₺2k) → 12.000 L (₺120k, Bölge, ayda ₺4,5k); CORE.tankBilgi/tankBuyut.
- Enerji: tesisteki Enerji kartı ayrı bir deneme simülasyonu gösteriyordu ("üretilen fazla, satış sıfır" oradan). Artık CORE.enerjiAnlik (yukKW dökümü), güneş, şebekeye satış ve neden sıfır olduğu, bugünkü kWh, haftalık fatura, mazot tankı (doldur, otomatik, büyüt). Tesis dış menüsünde "Enerji ve mazot". Gerçek hesapta satış ancak güneş tüketimi geçince olur (30 kW tepe < bant 38 kW).
- Ödemeler haftalık (oyuncu istedi): maaş, SGK, kira, depo, ekipler, faturalar her 7 günde (gün 8, 15...) aylığın 7/30'u; elektrik/su o haftanın tüketimi. Banka (taksit, faiz, miras, mevduat) ay sonunda. api.haftaKalemler/haftaToplam/bankaKalemleri/odemeY; api.ayToplam = sıradaki ödeme. Bot: Bölge 43., Ulusal 89. gün (öncekiyle aynı); 30. gün kasa ₺0,8M (eskiden 1,3M, ödeme erken çıkıyor).
- Muhasebe kartı (muhKart): haftalık ödeme günü ve tutarı, personel yükü → net maaş %58, SGK %31, gelir+damga vergisi %11 (toplam aynı, yalnız döküm), kira/faturalar, banka ay sonu. Oyunda ayrı kurumlar vergisi yok.
- İhale masası (AYAR.ihale, S.ihale, CORE.ihale/ihaleTeklif/ihaleGec, duy 'ihale'/'ihaleSon'): 5 teslimden sonra gündüz 2,5–5,5 saatte bir, 15–40 palet kereste, fiyat %12 primli. 45 dk içinde Düşük (−%8, %62) / Piyasa (%42) / Yüksek (+%8, %20) teklif, dosya ₺3.000; şans itibar ±, rakip gücü −. Kazanınca %6 teminat (kategori ihale), sipariş o.ihale; bitince teminat geri, yarım/iptal yanar; teminat yatırılamazsa itibar −2. Kart #ihK, küçülünce #ihC. Beklerken yapılacak karar olarak eklendi.
- Büyüt paneli (#buyP, window.buyutAc, menüde "Büyüt"): sonraki dönem, 8 üretim hattı (kilitliler hedef çubuklarıyla), bant, depo, raf, tank, rampa 2, güneş, kuyu, ofisler; Kur düğmesi doğrudan, Göster Yönetim kartına kaydırır. Hedefi yeni tamamlanan varsa menüde yeşil sayı ve sağda "＋ N büyütme hazır" (raf ve rampa sayılmaz). Üstte "Şimdi yapabileceklerin" (aksakliklar).
- Terminal: üstte "Terminalden nasıl mal gönderilir?" (ilk gönderiden sonra kapalı açılır), demiryolu ve havalimanı şehirleri (siparişli olan mavi), göndermeye hazır tren/uçak düğmeleri (data-t, v4.2 planı açılır), kilitli olanların dönemi.
- Toast alta taşındı (kasa sayısının üstüne biniyordu), beyaz kart. Renkler: --a mavi, menüde her bölüm kendi rengi, hız teal, Atla mor, Dönem turuncu; kırmızı yalnız acil bildirim ve rakipler. Haritada konteynerler renkli. Tesiste --a mavi.
- Ses: iPhone'da oyun tesiste başladığı için dokunuşlar iframe'de kalıyor ve WebAudio açılmıyordu; artık iframe dokunuşları da açar (touchend/click), navigator.audioSession 'playback' ve sessiz <audio> ile sessiz düğmesi açıkken de çalmalı. Cihazda denenmedi.
- Çek kırdırma: ay başına %3,5 × vadeye kalan gün/30 (10 günlük çekte ~%1,2). Vade 10 gün (yapı 20).

### v4.6 Kurumlar vergisi (game_patch51; main'de, yayında 2026-12-17)
- Oyuncu istedi. Ay sonunda banka ödemesiyle birlikte ayın kârının %25'i (AYAR.vergi.oran, kategori 'vergi', ayKalemler'de 3 elemanlı kalem → bankaKalemleri'ne girer). Kâr = S.ist günlük gelir − gider (vergi hariç); yatırım, stok, anapara düşülmez (amortisman yok).
- Zararlı ay vergi yok, zarar S.vergiDevir'e eklenir, sonraki kârdan düşülür (vergiKapat). Ay içinde tahmin muhasebe ve kasa penceresinde.
- ZOR OYUN: zorlaştırır. Bot 150 gün: Bölge 44., Ulusal 96. (vergisiz 89.), sunta 115. (87.), 150. gün kasa ₺4,6M (₺10M).

### v4.7 Oyuncu notları (game_patch52, tesis_patch27, v50_notlar.js, v40_surukle.js; main'de, yayında 2026-12-17)
- "＋ N büyütme hazır" çipi sağdaki yazılara biniyordu: büyütme ve ihale çipleri artık hız düğmelerinin solunda (#hizK içinde, yerles()). v40 hız satırı tıklaması yalnız button[data-h] dinler (yoksa çipe dokunmak CORE.carpan'ı NaN yapıyordu).
- İhale teklif verildikten sonra çip ("📋 Sonuç N dk") dokununca kart açar: teklif, palet ve toplam, şans, sonuca kalan, teminat uyarısı (ihGor).
- Tesiste bant seviyesi: sağ panelde "⚙️ Bant N ＋" (hazırsa yeşil), ana binanın üstünde ve içeride dokunulur "3 Üretim bandı" etiketi (hazırsa ＋ yanıp söner); bant kartını açar (goStep(2)), yükselt düğmesi orada.
- Ses: navigator.audioSession 'playback' yüklemede, gerçek örnekli sessiz wav, her dokunuşta (touchstart dahil, iframe'de de) AC.resume + boş tampon; arka plandan dönünce yeniden. Ayarlar > "🔊 Sesi dene" motor durumunu yazar (running ise sorun telefonun sessiz düğmesi/ses seviyesi). Cihazda denenmedi.
- Oyunu kolaylaştırmaz: yalnız görünürlük ve hata düzeltmesi.

### v4.8 Hız düzeltmesi (game_patch53; main'de, yayında 2026-12-17)
- Oyuncu: "hızlandırıyorum ama zaman azalmıyor". Haritadaki frame() oyun saatine kare başına en çok 0,05 sn ekliyordu; 20 fps altında (tesis + harita birlikte çizilirken telefonda) saat ayarlanan hızdan yavaştı (11 fps'te 1× 0,21–0,27 oyun dk/sn, olması gereken 0,40). Artık saat gdt (gerçek süre, kare başına en çok 1 sn) ile ilerler; animasyonlar dt (0,05) ile. Ölçüm sonrası 1× 0,40, 3× 1,20, Atla 12 oyun dk/sn.
- Çek vadesi oyun günüyle işler (1× hızda 1 gün ≈ 1 gerçek saat), oyun kapalıyken durur; Atla her yeni günde durur.
- Oyunu kolaylaştırmaz: hız ayarlanan hız olur.

### v4.9 İkinci kereste bandı (game_patch54, tesis_patch28, v50_notlar.js; main'de, yayında 2026-12-17)
- Oyuncu "bir bant daha koy" dedi, seçeneklerden ikinci kereste bandını seçti. AYAR.bant2 {fiyat 14M, maas 190k, kw 38, palet 28, yerliEk 1, hedef {donem 2, bantSv 3, ciro 45M}}; S.bant2, S.bant2B, S.prog2, S.bant2Dur, S.bugun.uretilen2. Seviyesi yok.
- Bant 1 ile aynı besleme alanı, tomruk (1,6 t/palet), talaş, depo, vardiya; uretimC uygulanır. Kurulunca yerli tomruk aynı anda 3 tır (yerliMaxN(), eskiden AYAR.yerliMax doğrudan). Hedef satırı H.bantSv. Yönetim kartı bant2HTML (Bandı durdur), YATIRIM.bant2 krediyle, Hedefler satırı, Büyüt panelinde "Bant 1B", yukKW ve haftalık giderde ekip, durum() "1B çalışıyor · ...".
- Tesis (v4.9.1): fabrikanın içinde, zemindeki kesikli "BANT 2" yerinde (z 2,1) Bant 1'in aynısı (B2 grubu, b2Sim: S.bant2 ile görünür, S.bant2B 'calisiyor' iken bant, testere, kütük döner; "BANT 1B" yazısı, işçi, palet). İlk sürümdeki dış bina kaldırıldı (oyuncu "bu banttan iki tane yapacaktın" dedi); x −28…−8, z −76…−49 ağaçsız kaldı, GROW.key bant2 içerir.
- v4.9.2: deneme için oyun açılınca Bant 1B kendiliğinden ve ücretsiz kurulur (S.bant2Ver, bir kez). Oyuncu "hedef koyma, şimdi kullanmak istiyorum" dedi (telefonda büyük ihtimalle önbellekteki eski sürüm hedef gösteriyordu; Pages ~10 dk önbellek). Denge yapılırken bu satır kaldırılacak.
- v4.9.1 DENEME AYARI (oyuncu "şimdilik koy deneme yapacağım"): hedef yok, kurulum ₺400.000, ekip ₺120.000/ay. Oyunu belirgin kolaylaştırır; oyuncu denedikten sonra fiyat ve kilit yeniden konacak (ilk ayar: Ulusal + Bant 1 sv3 + ₺45M, ₺14M, ₺190k).
- ZOR OYUN: palet ~₺7.350, tomruk ₺3.200 → hepsi satılırsa ~7 ayda öder (₺9M'da 4 ay olurdu, artırıldı); tomruk ve depo iki kat hızlı tükenir, kereste talebi sınırı var. Oyunu kolaylaştırır ama pahalı ve geç açılır.

## Sıradaki işler
Son oturum (2026-12-15): v2.8–v3.3 main'de ve GitHub Pages'te yayında. Oyuncu oynayıp kaydı, kapalıyken nakliyeyi ve kampüs yollarını deneyecek; yeni sohbet o notlarla başlar.
Oyuncuya sorulan, notlarda beklenen denge konuları:
- Bursa'da rakip teklifi baştan ~%50-60 (Akın Bursa'yı şube sayıyor, AYAR.rakipBuyu.sube .15). Erken oyun fazla zorsa sube bonusu yalnız sonradan açılan şubelere verilebilir.
- Rakip büyüme hızı (gunluk .012, kapti .08), fiyat savaşı sıklığı (sans .005) ve etkisi, temsilci ₺45k/ay değer mi.
- Yatırım kredisi: taksit ağırlığı, 10 gün eksi kasa şartı.
- Gar fazla kolaysa palet-km ücreti (AYAR.terminal.gar.paletKm .75) artır. Sunta/mobilya talebi yetiyor mu, navlun değer mi, olay duyuruları yeterince erken mi.
Bilinen test durumu: t_v16 (tesis kartı boş okuyor) ve t_v19 (son adım çöküyor) main'de de böyle; eski testler, oyun hatası değil.
Ortam notu: yeni dal açınca `git config --add remote.origin.fetch +refs/heads/DAL:refs/remotes/origin/DAL` gerekiyor (origin yalnız main'i izliyor). Testten önce `cd kaynak/oyun && python3 -m http.server 8765` başlat.
Bekleyen: Gıda sayıları oyuncunun notlarıyla dengelenecek (bozulma %8, talep %25). Bot testinden: dönem hedefleri (palet ve ciro) yükseltilmeli mi, yarım sipariş cezası ile itibar tavanı oyuncuya soruldu. Sonraki sektör adayları: yapı (turuncu), metal (koyu gri).
Tekstil sayıları (sezon payı, outlet %30) oyuncu notlarıyla dengelenecek.
