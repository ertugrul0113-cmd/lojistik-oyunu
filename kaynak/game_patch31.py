# v2.8 müşteri büyümesi (2026-12-15, oyuncu isteği: "mal teslim ettikçe sipariş miktarı büyüsün"):
# - Her şehrin müşterisi ayrı büyür: o şehre siparişle teslim edilen palet S.musteri[k]'da birikir.
#   Eşikler 30 / 80 / 160 / 300 / 500 palet → sipariş ×1,25 / ×1,5 / ×2 / ×2,5 / ×3 (AYAR.musteri).
# - ZOR OYUN: büyük müşteri pazarlık yapar, seviye başına fiyat %1 düşer; süre büyüklükle tam artmaz (×3 siparişe 2 gün);
#   rakip o şehirde siparişi kaparsa müşterinin birikimi %15 erir (seviye düşebilir). Büyük sipariş, ihracat, acil ve sözleşme siparişi büyümez.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("  ayGun:30, hedefPalet:10,",
  "  ayGun:30, hedefPalet:10,\n  musteri:{esik:[0,30,80,160,300,500],carpan:[1,1.25,1.5,2,2.5,3],indirim:.01,sureEk:.5,rakipKayip:.15}, // v2.8: şehre teslim edilen palet → sipariş büyür\n")

R(" function hedefListe(H){", """ const musP=k=>((S.musteri||{})[k]||0);
 function musSv(k){const E=AYAR.musteri.esik,p=musP(k);let n=0;for(let i=1;i<E.length;i++)if(p>=E[i])n=i;return n}
 const musC=k=>AYAR.musteri.carpan[musSv(k)];
 function musEkle(o,n){if(!o||o.navlun||!n)return;S.musteri=S.musteri||{};const s0=musSv(o.k);S.musteri[o.k]=musP(o.k)+n;const s1=musSv(o.k);
  if(s1>s0)msg(`${o.n} müşterisi büyüdü: siparişler ×${String(AYAR.musteri.carpan[s1]).replace('.',',')} (seviye ${s1}), palet fiyatı %${Math.round(AYAR.musteri.indirim*s1*100)} pazarlıklı`)}
 function musYazi(k){const M=AYAR.musteri,sv=musSv(k),p=Math.floor(musP(k)),son=sv>=M.esik.length-1;
  return`Müşteri seviyesi ${sv}/${M.esik.length-1} · sipariş ×${String(M.carpan[sv]).replace('.',',')}${sv?` · fiyat −%${Math.round(M.indirim*sv*100)}`:''} · ${son?'en üst seviye':`sonraki seviye ${p}/${M.esik[sv+1]} palet`}`}
 function hedefListe(H){""")

# yeni siparişte büyüme (yalnız normal, mobilya ve sunta siparişleri)
R("  if(mg&&c.k===mg.p.k&&!buyuk){o.adet=o.top=Math.round(o.adet*1.2)}S.siparisler.push(o);",
  "  if(!k&&!buyuk&&!ihr){const sv=musSv(c.k);if(sv){const g=AYAR.musteri.carpan[sv];o.adet=o.top=Math.round(o.adet*g);o.fiyat=Math.round(o.fiyat*(1-AYAR.musteri.indirim*sv)/10)*10;o.son=T()+Math.round(AYAR.siparisSure*(1+(g-1)*AYAR.musteri.sureEk));o.mus=sv}}\n  if(mg&&c.k===mg.p.k&&!buyuk){o.adet=o.top=Math.round(o.adet*1.2)}S.siparisler.push(o);")

# teslimde birikim: kendi aracı / firma
R("     if(so){so.birikim=(so.birikim||0)+y.gelir;",
  "     if(so){musEkle(so,y.adet);so.birikim=(so.birikim||0)+y.gelir;")
# tren / uçak
R("   S.teslimSayisi++;paletInit();S.paletTeslim+=x.adet;o.birikim=(o.birikim||0)+gel;",
  "   S.teslimSayisi++;paletInit();S.paletTeslim+=x.adet;musEkle(o,x.adet);o.birikim=(o.birikim||0)+gel;")
# rakip kaparsa müşteri erir
R("msg(`${o.rakip.ad} ${o.n} siparişini kaptı (${o.adet} palet): zamanında sefere başlamadık`);",
  "if(musP(o.k)>0){S.musteri[o.k]=Math.round(musP(o.k)*(1-AYAR.musteri.rakipKayip))}msg(`${o.rakip.ad} ${o.n} siparişini kaptı (${o.adet} palet): zamanında sefere başlamadık${musP(o.k)>0?` · müşteri %${Math.round(AYAR.musteri.rakipKayip*100)} soğudu`:''}`);")

R("  siparisUret:()=>yeniSiparis(),", "  siparisUret:()=>yeniSiparis(),musYazi,musSv,")

# şehir kartı: sipariş kutusunda müşteri seviyesi
R("<span>${ordSpan(o)}</span>",
  "<span>${ordSpan(o)}</span>${o.navlun||o.buyuk||o.ihr?'':`<span style=\"display:block;margin-top:4px;font-size:11px;color:var(--mut)\">${CORE.musYazi(c.k)}</span>`}")

open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch31 tamam')
