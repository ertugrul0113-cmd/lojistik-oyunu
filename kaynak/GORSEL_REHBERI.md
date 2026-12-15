# Oyun görselleri: Higgsfield ile resim üretme rehberi

> v3.6: ürün görselleri şimdilik kodla üretiliyor (kaynak/gorsel_uret, `node uret.js`). Higgsfield resmi gelirse aynı dosya adıyla üzerine yazılır.

## Higgsfield işe yarar mı?
Evet, ama her yerde değil.

- **İşe yarar:** 2D resimler. Ürün kartları (kereste, mobilya, metal...), genel müdür portresi, olay kartları (kar, fuar, grev), market tır kartları, yükleme ekranı.
- **İşe yaramaz:** 3D harita ve tesis. Oyun three.js ile kodla çiziliyor; Higgsfield 3D model (glTF) vermez. Tesisteki binalar, tırlar, forkliftler kodda kalır.
- **Dikkat:** resimler aynı tarzda olmalı (aynı ışık, aynı açı, aynı arka plan), yoksa oyun yamalı bohça gibi görünür. Aşağıdaki istemlerin hepsi aynı "stil cümlesi" ile biter, onu değiştirme.
- **Boyut:** telefon için küçük tut. Ürün görseli 256×256 px, webp, 30 KB altı.

Ben (Claude) bu ortamdan Higgsfield'a bağlanamıyorum: senin hesabın ve kredinle sitede üretilir. Sen üret, dosyayı bana gönder ya da repoya koy; gerisini ben bağlarım.

## Oyuna nasıl girer (kod hazır)
1. Resmi `kaynak/oyun/gorsel/urun-<ad>.webp` olarak kaydet. Adlar: `kereste, tomruk, mobilya, kagit, tekstil, ambalaj, seramik, gida, sunta, kimya, yapi, metal`.
2. `kaynak/oyun/gorsel/liste.json` dosyasına adını ekle: `["urun-kereste","urun-metal"]`.
3. `python3 gh_build.py` → GitHub Pages'e çıkar. Listede olan resim SVG çizimin yerine geçer; resim açılmazsa eski çizim kalır.

## Stil cümlesi (her istemin sonuna aynen ekle)
`isometric 3/4 view, single object centered on a wooden euro pallet, soft studio lighting, clean flat pastel background #eef1f3, slight soft shadow, stylized low-poly game asset, crisp edges, no text, no logo, square 1:1`

## Ürün istemleri
| Dosya | İstem (başına) |
|---|---|
| urun-kereste | stacked pine timber planks strapped with blue bands |
| urun-tomruk | three stacked pine logs with visible tree rings |
| urun-sunta | stack of beige particle board sheets, edges showing wood chips |
| urun-mobilya | wrapped flat-pack furniture boxes and a small wooden cabinet |
| urun-kagit | large white paper rolls wrapped in plastic |
| urun-tekstil | folded clothing bales wrapped in clear film, purple accents |
| urun-ambalaj | stacked brown corrugated cardboard boxes |
| urun-seramik | stacked ceramic floor tile boxes |
| urun-gida | white dairy crates with milk bottles and yogurt cups, cold mist |
| urun-kimya | white IBC tank and two blue chemical drums with orange hazard diamond |
| urun-yapi | grey concrete blocks and gypsum board sheets, orange strap |
| urun-metal | steel shelving uprights in blue and orange beams, bundle of grey steel profiles |

## Sonra yapılabilecekler (yuvası henüz yok, istersen eklerim)
- **Genel müdür portresi:** `friendly Turkish logistics general manager in red company polo, half body portrait, stylized 3D game character, soft studio light, plain #eef1f3 background, no text`.
- **Olay kartları** (16:9, 640×360): kar fırtınası, mazot zammı, fuar, bayram trafiği, forklift arızası.
- **Market tır kartları:** çekici ve dorse çeşitleri, yandan görünüş, kırmızı-beyaz Kırmızı Lojistik renkleri.

## Bu oyunu kolaylaştırıyor mu?
Hayır. Görseller yalnız görünüş; sayılar ve kararlar aynı kalır.
