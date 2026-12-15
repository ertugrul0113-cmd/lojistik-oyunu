# v3.1 denge (2026-12-15), 60 günlük otomatik oyun ölçümüne göre (bant 28 palet, tomruk ₺48.000, tek kiralık kamyon):
# - İtibar 16-21. günde 100'e çıkıyordu (her teslimde +1, sipariş bitince +2). Artık günde en çok +1,5 artar; 70 üstünde +0,75, 85 üstünde +0,4.
#   50'den 70'e en az 14 gün, 85'e ~34 gün, 100'e ~72 gün. Kayıplar sınırsız (geç −3, yarım −5, iptal −6).
# - Rakip, bizden kaptığı her siparişle .08 büyüyordu: tek araçla oynarken Akın 56 günde Ulusal firma oluyordu. Artık .04 (yaklaşık Bölge firması).
#   Kayıplar aynı. Yüksek itibar (fiyat +%10) emekle tutulur.
# - Bant seviyesi kendini ~1 ayda ödüyordu (v2.7'de bant hızlanınca fiyatı aynı kaldı): Seviye 2 ₺1,2M → ₺3M, seviye 3 ₺2M → ₺5M.
#   Sipariş ve araç sınırıyla 6-12 ayda öder. İkisi de oyunu zorlaştırır.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("function itibarDeg(n,neden){const e=itb();S.itibar=Math.max(0,Math.min(100,e+n));",
  "function itibarDeg(n,neden){const e=itb();if(n>0){const g=ZG().d;if(S.itGunD!==g){S.itGunD=g;S.itGunT=0}n=Math.max(0,Math.min(n,(e>=85?.4:e>=70?.75:1.5)-(S.itGunT||0)));S.itGunT=(S.itGunT||0)+n;if(!n)return}S.itibar=Math.max(0,Math.min(100,+(e+n).toFixed(2)));")
R("if(Math.abs(n)>=3)msg(`İtibar ${n>0?'+':''}${n} (${neden}) · ${S.itibar}`)}", "if(Math.abs(n)>=3)msg(`İtibar ${n>0?'+':''}${n} (${neden}) · ${Math.round(S.itibar)}`)}")
R("{palet:39,fiyat:1200000,", "{palet:39,fiyat:3000000,")
R("{palet:50,fiyat:2000000,", "{palet:50,fiyat:5000000,")
R("rakipBuyu:{gunluk:.012,kapti:.08,", "rakipBuyu:{gunluk:.012,kapti:.04,")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch36 tamam')
