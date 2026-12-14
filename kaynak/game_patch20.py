# v1.8 navlun işleri: Süleymanpaşa'daki fabrikaların yükünü şehirlere taşıma.
# Depodan kereste gitmez; araç, mazot ve süre harcanır. Ücret mazotun ~2,1 katı: boş duran aracın kirasını çıkarır, zengin etmez.
# Navlun teslimat sayısına ve kereste satış hedeflerine yazılmaz; alınmayan ilan cezasız düşer, alınan iş geç kalırsa itibar gider.
# Yük dorseye uymalı (gıda frigo, tekstil kapalı kasa...). 10 teslimattan sonra açılır, aynı anda 1 ilan.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("  sunta:{fiyat:3500000,", "  navlun:{hedef:{teslim:10},aralik:2,sans:.6,carpan:2.1,Lkm:.28,adetler:[8,10,12,16,20],turler:['ambalaj','kâğıt','tekstil','gıda','seramik'],\n   fab:{ambalaj:'Ergene Ambalaj',kâğıt:'Trakya Kâğıt',tekstil:'Çorlu Tekstil',gıda:'Marmara Gıda',seramik:'Kumbağ Seramik'}},\n  sunta:{fiyat:3500000,")
# stok: navlun depodan yük almaz
R(" const stok=o=>o&&o.urun==='sunta'?", " const stok=o=>o&&o.navlun?1e9:o&&o.urun==='sunta'?")
R("stokDus=(o,n)=>{if(o&&o.urun==='sunta')", "stokDus=(o,n)=>{if(o&&o.navlun)return;if(o&&o.urun==='sunta')")
# teklif: dorse uymazsa yüklenemez
R("const adet=Math.min(kap,o?sipKalan(o):kap,stok(o));", "const adet=o&&o.navlun&&a&&!dorseUygun(a,o.navlun.tur)?0:Math.min(kap,o?sipKalan(o):kap,stok(o));")
R("   if(tk.adet<1){msg(`Depoda ${", "   if(tk.adet<1&&tk.o&&tk.o.navlun){msg(`${tk.o.navlun.fab} yükü (${tk.o.navlun.tur}) bu araca uymuyor: ${tk.o.navlun.tur==='gıda'?'frigorifik':'kapalı kasa ya da uygun'} dorse gerekir`);return null}\n   if(tk.adet<1){msg(`Depoda ${")
R("const adet=Math.min(F.yukKap,o?sipKalan(o):F.yukKap,stok(o));", "const adet=o&&o.navlun?0:Math.min(F.yukKap,o?sipKalan(o):F.yukKap,stok(o));")
# teslim sayısı ve ciro
R("const so=y.sip&&S.siparisler.find(x=>x.id===y.sip);S.teslimSayisi++;", "const so=y.sip&&S.siparisler.find(x=>x.id===y.sip);if(so&&so.navlun)S.navlunSayisi=(S.navlunSayisi||0)+1;else S.teslimSayisi++;")
R("function odemeAl(o,oran,baslik){const tl=Math.round(o.birikim*oran);if(tl<=0)return;S.ciro=(S.ciro||0)+tl;", "function odemeAl(o,oran,baslik){const tl=Math.round(o.birikim*oran);if(tl<=0)return;if(!o.navlun)S.ciro=(S.ciro||0)+tl;")
R("  hareket(baslik,tl,'satis')}\n function rakipIsle", "  hareket(baslik,tl,o.navlun?'navlun':'satis')}\n function rakipIsle")
R("S.siparisler.length<AYAR.siparisEnFazla", "S.siparisler.filter(o=>!o.navlun).length<AYAR.siparisEnFazla")
# alınmayan navlun ilanı cezasız düşer
R("   for(const o of S.siparisler.slice())if(t>o.son&&!S.yolda.some(y=>y.sip===o.id)){", "   {const n0=S.siparisler.length;S.siparisler=S.siparisler.filter(o=>!(o.navlun&&!o.teslim&&t>o.son&&!S.yolda.some(y=>y.sip===o.id)));if(S.siparisler.length<n0)emit('siparis',null)}\n   for(const o of S.siparisler.slice())if(t>o.son&&!S.yolda.some(y=>y.sip===o.id)){")
# günlük ilan
R(" function sehirFiyat(k){", r""" function navlunGun(){const N=AYAR.navlun;if(!hedefListe(N.hedef).tamam||S.siparisler.some(o=>o.navlun))return;if(ZG().d-(S.navlunGun||0)<N.aralik||Math.random()>N.sans)return;S.navlunGun=ZG().d;
  const pool=SEHIR.filter(x=>x.acik&&x.k!=='tek'&&!S.siparisler.some(o=>o.k===x.k));if(!pool.length)return;const c=pool[Math.floor(Math.random()*pool.length)],tur=N.turler[Math.floor(Math.random()*N.turler.length)];
  const adet=N.adetler[Math.floor(Math.random()*N.adetler.length)],ucret=Math.max(200,Math.round(c.km*2*N.Lkm*AYAR.mazotFiyat*N.carpan/20/10)*10);
  const o={id:S.sid++,k:c.k,n:c.n,adet,top:adet,fiyat:ucret,son:T()+Math.round(api.seferSure(c.km)*1.3+1440),birikim:0,teslim:0,urun:tur,navlun:{tur,fab:N.fab[tur]}};S.siparisler.push(o);
  msg(`Navlun ilanı: ${o.navlun.fab} → ${c.n} · ${adet} palet ${tur} · palet başı ₺${f(ucret)} · ${tur==='gıda'?'frigorifik dorse':['tekstil'].includes(tur)?'kapalı kasa':'uygun dorse'} gerekir`);emit('siparis',o)}
 function sehirFiyat(k){""")
R("olayGun(dayN);", "olayGun(dayN);navlunGun();")
R("KAT:{satis:'Kereste ve sunta satışı',", "KAT:{satis:'Kereste ve sunta satışı',navlun:'Navlun (taşıma işi)',")
R("  siparisUret:()=>yeniSiparis(),", "  siparisUret:()=>yeniSiparis(),navlunUret:()=>{S.navlunGun=-99;const x=AYAR.navlun.sans;AYAR.navlun.sans=1;navlunGun();AYAR.navlun.sans=x;return S.siparisler.find(o=>o.navlun)},")
# arayüz
R("${urunSvg('kereste',18)}${o.n}", "${urunSvg(o.urun||'kereste',18)}${o.navlun?'Navlun · ':''}${o.n}")
R("<b>${o.buyuk?'Büyük sipariş':'Sipariş'} · ${o.teslim?`kalan ${o.adet} / ", "<b>${o.navlun?'Navlun · '+o.navlun.fab:o.buyuk?'Büyük sipariş':'Sipariş'} · ${o.teslim?`kalan ${o.adet} / ")
R("<span>${ordSpan(o)}</span></div></div>`:'<p class=\"hint\">", "<span>${ordSpan(o)}</span>${o.navlun?`<span>Yük Süleymanpaşa'dan alınır, depodan kereste gitmez · ${o.navlun.tur==='gıda'?'frigorifik dorse':o.navlun.tur==='tekstil'?'kapalı kasa':'uygun dorse'} · teslimat sayısına yazılmaz</span>`:''}</div></div>`:'<p class=\"hint\">")
R("palet${o.urun==='sunta'?' sunta':''} · ", "palet${o.navlun?' navlun':o.urun==='sunta'?' sunta':''} · ")
R("CORE.on.siparis=o=>{kartYenile();if(o)notify({t:'Yeni sipariş: '+o.n,", "CORE.on.siparis=o=>{kartYenile();if(o)notify({t:(o.navlun?'Navlun ilanı: ':'Yeni sipariş: ')+o.n,")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch20 tamam')
