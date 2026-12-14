# v0.7 Banka (devam ediyor)

Limit dolarsa buradan devam et. Bitince bu dosyayı sil, tasarım notlarına v0.7 bölümünü ekle.

## Kurallar (zor oyun)
- Kredi notu 0-100, başlangıç 60. A>=80, B 60-79, C 40-59, D<40 (D: kredi verilmez).
- Merkez Bankası politika faizi yıllık %40 (sınır 25-55). Her ayın 15. günü karar; 7 gün önce (8. gün) kesin değişiklik duyurulur.
- Kredi faizi (sabit, imzada kilitlenir) = politika + not farkı (A +4, B +8, C +14). Vade 3/6/12 ay, eşit taksit, ay sonu kalemlerinde faiz ve anapara ayrı satır. Dosya masrafı %1 peşin.
- İlk ay kredi yok (faaliyet geçmişi). Limit = son 30 gün satış x 0,25 x not çarpanı (A 1, B .8, C .5) - açık kredi.
- Erken kapama: kalan anapara + %2 ceza.
- Eksi bakiye (KMH): günlük faiz |kasa| x (politika+20)/365, kredi notu her gün -1. Ay sonu ödemesi kasayı eksiye düşürürse not -8. Ay sonu tam ödenip kasa >=0 kalırsa +3.
- Mevduat: faiz = ay içindeki en düşük bakiye x (politika-6)/12, %15 stopaj. Ay sonunda kasaya.
- P/L: kategori 'faiz' (gel: mevduat faizi, gid: kredi+KMH faizi, dosya masrafı). Kredi kullanımı/anapara/mevduat PLDIS.

## Adımlar
1. [x] core2.html: S.banka, AYAR.banka, fonksiyonlar, yeniGun, ayKalemler (3. eleman kat), bankaHTML
2. [ ] game_patch7.py: banka ekranı CORE.bankaHTML, data-f handler'ları, itibar popup gerçek not
3. [ ] test/t_v15.js
4. [ ] derle, t_v11-t_v15, commit, push
5. [ ] tasarım notları v0.7, CLAUDE.md, oyuncuya sor: main'e yayınlayayım mı
