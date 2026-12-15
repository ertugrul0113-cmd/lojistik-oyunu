# v2.9 (2026-12-15, oyuncu isteği):
# - Bant %30 yavaş: vardiyada 28 / 39 / 50 palet (v2.7'de 40 / 56 / 72). ZOR OYUN: oyunu zorlaştırır, v2.7'deki kolaylığın bir kısmını geri alır.
# - Rakipler oyunda açıkça anlatılır:
#   * Rakip teklifli siparişin kartında kırmızı kutu: kim, neden fiyat indirimli, ne kadar süre kaldı (geri sayım çubuğu),
#     kaybedersen / kazanırsan ne olur, rampada beklemenin sayılmadığı.
#   * Haritadaki şehir etiketinde rakibin adı ve kalan süre.
#   * İlk rakip teklifinde genel müdür açıklar (bir kez, S.rakipAnlat).
#   * Rakipler penceresinde (üst çubuk, tesis) ve Yönetim > Rakipler kartında "Rakipler nasıl çalışır?" bölümü (CORE.rakipNasil, AYAR sayılarından).
#   * Rakip siparişi kapınca mesajda neden ve sonuç (araç çıkmadı, rakip büyüdü, müşteri soğudu).
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# --- bant %30 yavaş ---
R("bantSv:[{palet:40},{palet:56,", "bantSv:[{palet:28},{palet:39,")
R("hedef:{teslim:30}},{palet:72,", "hedef:{teslim:30}},{palet:50,")
R("  bantPaletVardiya:40, vardiya:[8,16],      // bant 1: 08:00-16:00 arası 40 palet (v2.7: 4 kat)",
  "  bantPaletVardiya:28, vardiya:[8,16],      // bant 1: 08:00-16:00 arası 28 palet (v2.9: v2.7'nin %30 altı)")
R("vardiyada 40 palet kereste üretir.", "vardiyada 28 palet kereste üretir.")

# --- rakip teklifinin başladığı an (geri sayım çubuğu için) ---
R("o.rakip={id:r.id,ad:r.ad,t:T()+Math.round(Math.max(120,w))}", "o.rakip={id:r.id,ad:r.ad,t0:T(),t:T()+Math.round(Math.max(120,w))}")

# --- CORE: rakip bekliyor mu, nasıl çalışır metni ---
R("  siparisUret:()=>yeniSiparis(),musYazi,musSv,", """  siparisUret:()=>yeniSiparis(),musYazi,musSv,
  rakipBekliyor:o=>!!(o&&o.rakip&&!(o.teslim||0)&&!sipYolda(o)&&T()<o.rakip.t),
  rakipNasil(){const B=AYAR.rakipBuyu,sn=k=>(SEHIR.find(c=>c.k===k)||{n:k}).n,p=x=>'%'+Math.round(x*100),L=AYAR.rakipler.map(r=>`<b>${r.ad}</b> (${sn(B.ev[r.id])})`).join(' ve ');
   return`<details class="rkN"><summary>Rakipler nasıl çalışır?</summary><ol>
<li><b>Kimler?</b> ${L}. Bizim gibi kereste satarlar ve bizim müşterilerimize de teklif verirler.</li>
<li><b>Teklif:</b> Yeni siparişlerin yaklaşık ${p(AYAR.rakipOlasilik)}'ine bir rakip de teklif verir. Müşteri bu yüzden bizden ${p(AYAR.rakipKir)} indirim ister; kartta yazan fiyat zaten indirimlidir.</li>
<li><b>Süre:</b> Kartta kırmızı kutuda yazan süre içinde o siparişe bir aracı <b>yola çıkarman</b> gerekir (nakliye firması, tren ve uçak da sayılır). Rampada dolmayı bekleyen araç sayılmaz. Süre dolarsa sipariş rakibe gider ve haritada rakibin tırı o şehre gider.</li>
<li><b>Kaybedersen:</b> Sipariş gider, rakip büyür, o şehirdeki müşterimiz ${p(AYAR.musteri.rakipKayip)} soğur (sipariş büyüklüğü seviyesi düşebilir).</li>
<li><b>Kazanırsan:</b> Rakibin teklif verdiği siparişi biz bitirirsek rakip küçülür.</li>
<li><b>Büyüme:</b> Rakipler her gün biraz büyür. Büyüdükçe dönem atlarlar (Bölge, Ulusal, İhracatçı), yeni şehirlere şube açarlar (10 gün önce duyurulur). Şube şehrinde daha sık teklif verir, daha hızlı başlarlar ve her dönemde fiyatı biraz daha kırarlar.</li>
<li><b>Fiyat savaşı:</b> Bölge firması olunca ara sıra bir rakip fiyat savaşı başlatır: ${B.savas.once} gün önce duyurulur, ${B.savas.sure} gün boyunca fiyatlar ${p(B.savas.oran[0])} düşer.</li>
<li><b>Nasıl korunurum?</b> Siparişlere hızlı araç çıkar ve siparişleri bitir. Yönetim > Rakipler'den bir şubeye satış temsilcisi tutabilirsin: ayda ₺${f(B.temsilci.aylik)}, o şehirde rakip teklifi ${p(B.temsilci.azalt)} azalır, sana ${String(B.temsilci.sure).replace('.',',')} kat süre kalır.</li></ol></details>`},""")

# Rakipler penceresi (üst çubuk ve tesis) ve Yönetim kartı
R("   return`<b class=\"t\">Rakipler</b>${sv?`<div class=\"rpR dn\">", "   return`<b class=\"t\">Rakipler</b>${api.rakipNasil()}${sv?`<div class=\"rpR dn\">")
i=s.find("  rakipHTML(){const D_=RD()");assert i>0
j=s.find("return`",i);assert 0<j-i<1200,(j-i)
s=s[:j]+"return`${api.rakipNasil()}"+s[j+len("return`"):]

# CSS
R("#rakipBtn.uy b{color:var(--a,#e3141b)}", """#rakipBtn.uy b{color:var(--a,#e3141b)}
.rkN{margin:6px 0 8px;font-size:12px;line-height:1.45;text-align:left}.rkN summary{cursor:pointer;font-weight:700;color:var(--a,#e3141b)}.rkN ol{margin:6px 0 0;padding-left:18px}.rkN li{margin:3px 0}
.rkU{display:block;margin-top:8px;padding:7px 8px;border:1px solid #e3141b;border-radius:8px;background:#fff5f5;color:#16191d;font-size:12px;line-height:1.4;text-align:left}.rkU b{display:inline!important;color:#b20d13}.rkU .rkBar{height:5px;border-radius:3px;background:#0001;margin:5px 0}.rkU .rkBar i{display:block;height:100%;border-radius:3px;background:#e3141b}.rkU small{display:block;color:#5b636b;font-size:11px;margin-top:3px}""")

# --- şehir kartı: rakip kutusu ---
R("${CORE.musYazi(c.k)}</span>`}", "${CORE.musYazi(c.k)}</span>`}${rakipKutu(o,c)}")
R("function ordSpan(o){", """function rakipKutu(o,c){if(!CORE.hazir||!CORE.rakipBekliyor(o))return'';const t=CORE.T(),kal=o.rakip.t-t,top=o.rakip.t0?o.rakip.t-o.rakip.t0:0,A=CORE.AYAR,p=x=>'%'+Math.round(x*100);
 return`<span class="rkU">⚔ <b>Rakip teklifi · ${o.rakip.ad}</b><br>Müşteri bu iş için ${o.rakip.ad}'den de teklif aldı, bu yüzden fiyatımız ${p(A.rakipKir)} indirimli. <b>${CORE.sure(kal)}</b> içinde bu siparişe bir aracı <b>yola çıkar</b>, yoksa sipariş rakibe gider.${top>0?`<span class="rkBar"><i style="width:${Math.max(2,Math.round(kal/top*100))}%"></i></span>`:'<br>'}<small>Kaybedersen: sipariş gider, ${o.rakip.ad} büyür, ${c.n} müşterisi ${p(A.musteri.rakipKayip)} soğur. Siparişi bitirirsen ${o.rakip.ad} küçülür. Rampada dolmayı beklemek sayılmaz.</small></span>`}
function ordSpan(o){""")

# --- haritadaki şehir etiketi ---
R(" palet${o.navlun?' navlun':o.urun&&o.urun!=='kereste'?' '+o.urun:''} · ${ordKisa(o)}</small>`",
  " palet${o.navlun?' navlun':o.urun&&o.urun!=='kereste'?' '+o.urun:''} · ${ordKisa(o)}${CORE.hazir&&CORE.rakipBekliyor(o)?` · ⚔ ${o.rakip.ad.split(' ')[0]} ${CORE.sure(o.rakip.t-CORE.T())}`:''}</small>`")

# --- ilk rakip teklifinde genel müdür anlatır; rakip kapınca bildirim ---
R("CORE.on.siparis=o=>{kartYenile();",
  "CORE.on.siparis=o=>{kartYenile();if(o&&o.rakip&&CORE.hazir&&!CORE.S().rakipAnlat){CORE.S().rakipAnlat=1;extra={t:`Dikkat, ilk rakip teklifi! <b>${o.rakip.ad}</b> ${o.n} siparişine teklif verdi. ${CORE.sure(o.rakip.t-CORE.T())} içinde bu siparişe bir aracı yola çıkarmazsak iş onlara gider, onlar büyür, müşterimiz soğur. Şehir kartındaki kırmızı kutuda geri sayım var. Ayrıntı: üstteki <b>Rakipler</b> düğmesi.`,ok:'Anladım'};gmMin=false;gmShow()}")
R("siparişini kaptı (${o.adet} palet): zamanında sefere başlamadık${musP(o.k)>0?",
  "siparişini kaptı (${o.adet} palet): süresi içinde araç yola çıkmadı · ${o.rakip.ad} büyüdü${musP(o.k)>0?")

open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch32 tamam')
