# v2.7 oyuncu notları (2026-12-15):
# - Bant 1 dört kat hızlı: vardiyada 40 / 56 / 72 palet (eski 10 / 14 / 18). Tomruk tırı 24 ton, fiyat aynı (₺30.000 → ton ₺1.250).
#   ZOR OYUN notu: bu oyunu belirgin kolaylaştırır; oyuncu istedi ("sonra indiririz"). Ayar tek yerde: AYAR.bantSv ve AYAR.tomrukTir/tomrukTon.
# - Araç rampada dolmasını bekler: depoda yük eksikse araç rampada kalır, kapasite (ya da siparişin kalanı) dolunca kendiliğinden çıkar.
#   Şehir kartında "Hemen gönder" ile eldekiyle çıkarılabilir. Bekleyen araç başka işe seçilmez (sipariş serisinde ikinci gönderme hatası).
# - Kabul edilmemiş (hiç araç gönderilmemiş) siparişin süresi dolunca itibar düşmez.
# - Hedeflerde teslimat sayısı yerine teslim edilen palet (hedef × 10): S.paletTeslim.
# - Hedefler ekranı (menüde Hedefler, Dönem penceresinden de): dönemler, araçlar, firmalar, üretim, depo, ofisler, yatırımlar, işler.
# - Haritada siparişsiz şehir "sipariş yok · pazar ₺X" yazar (eskiden haftalık talep "130 palet istiyor" sipariş sanılıyordu).
# - Navlun: yük Süleymanpaşa'daki fabrikadan alınır, bizim rampamızı kullanmaz; kartta nasıl çalıştığı yazar.
# - Sefer önizlemesinde dolu yükle gelir, tomruk maliyeti dahil kâr. Firma teklifinde zarar kırmızı.
# - Üst çubuk kutuları büyük (telefonda basmak kolay); ana ekrana eklenmiş uygulamada "Tam ekran" gizli.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# --- sayılar: bant ve tomruk ---
R("  bantPaletVardiya:10, vardiya:[8,16],      // bant 1: 08:00-16:00 arası 10 palet",
  "  bantPaletVardiya:40, vardiya:[8,16],      // bant 1: 08:00-16:00 arası 40 palet (v2.7: 4 kat)")
R("  tomrukTir:12, tomrukTon:2500, tomrukSure:240,   // 12 ton, ₺/ton, varış (oyun dakikası)",
  "  tomrukTir:24, tomrukTon:1250, tomrukSure:240,   // v2.7: 24 ton, tır yine ₺30.000; ₺/ton, varış (oyun dakikası)")
R("bantSv:[{palet:10},{palet:14,fiyat:1200000,maas:30000,kw:14,hedef:{teslim:30}},{palet:18,",
  "bantSv:[{palet:40},{palet:56,fiyat:1200000,maas:30000,kw:14,hedef:{teslim:30}},{palet:72,")
R("ithal:{ton:24,usdTon:55,", "ithal:{ton:48,usdTon:27.5,")
R("vardiyada 10 palet kereste üretir.", "vardiyada 40 palet kereste üretir.")
# otomatik tedarik eşiği: tır 24 ton olunca 24 ton eşik çok düşük kalır
R("otoTomruk:{esik:24","otoTomruk:{esik:48")
R("<button class=\"go sec\" data-a=\"tomruk\">Tomruk sipariş et · 12 ton · ₺30.000</button>",
  "<button class=\"go sec\" data-a=\"tomruk\">Tomruk sipariş et · ${CORE.AYAR.tomrukTir} ton · ₺${fmt(CORE.AYAR.tomrukTir*CORE.AYAR.tomrukTon)}</button>")

# --- palet hedefleri ---
R("  if(H.teslim)r.push({ad:`${H.teslim} teslimat yap`,v:S.teslimSayisi,h:H.teslim});",
  "  if(H.teslim){paletInit();const h=H.teslim*AYAR.hedefPalet;r.push({ad:`${f(h)} palet teslim et`,v:S.paletTeslim,h})}")
R(" function hedefListe(H){", """ function paletInit(){if(S.paletTeslim===undefined){const sv=Object.values(S.ist||{}).reduce((a,g)=>a+(g.sevk||0),0);S.paletTeslim=Math.max((S.teslimSayisi||0)*8,sv)}}
 function hedefListe(H){""")
R("  ayGun:30,", "  ayGun:30, hedefPalet:10,                   // v2.7: hedeflerde 'N teslimat' yerine N×10 palet")
# teslimde palet say: kendi aracı ve firma
R("if(so&&so.navlun)S.navlunSayisi=(S.navlunSayisi||0)+1;else S.teslimSayisi++;",
  "if(so&&so.navlun)S.navlunSayisi=(S.navlunSayisi||0)+1;else{S.teslimSayisi++;paletInit();S.paletTeslim+=y.adet}")
# tren/uçak
R("   S.teslimSayisi++;o.birikim=(o.birikim||0)+gel;o.teslim=(o.teslim||0)+x.adet;o.adet-=x.adet;",
  "   S.teslimSayisi++;paletInit();S.paletTeslim+=x.adet;o.birikim=(o.birikim||0)+gel;o.teslim=(o.teslim||0)+x.adet;o.adet-=x.adet;")
# gemi
R("S.doviz.eur+=x.eur;S.ciro=(S.ciro||0)+Math.round(x.eur*kur('eur'));",
  "S.doviz.eur+=x.eur;paletInit();S.paletTeslim+=x.adet||0;S.ciro=(S.ciro||0)+Math.round(x.eur*kur('eur'));")

# --- itibar: kabul edilmemiş sipariş ---
R("else{msg(`${o.n} siparişi zamanında karşılanmadı, iptal oldu`);itibarDeg(AYAR.itibar.iptal,'sipariş iptal')}",
  "else if(o.alindi){msg(`${o.n} siparişi zamanında karşılanmadı, iptal oldu`);itibarDeg(AYAR.itibar.iptal,'sipariş iptal')}else msg(`${o.n} siparişinin süresi doldu: kabul etmediğin için itibar etkilenmedi`);")
R("  stokDus(o,tk.adet);S.bugun.giden+=tk.adet;const gec=m==='gar'&&Math.random()<A.gecikme;",
  "  stokDus(o,tk.adet);o.alindi=1;S.bugun.giden+=tk.adet;const gec=m==='gar'&&Math.random()<A.gecikme;")

# --- rampada dolmayı bekleme ---
# seride/rampada bekleyen araç boşta sayılmaz
R(" function aracBos(km,tur){const L0=S.araclar.filter(a=>!S.yolda.some(y=>y.arac===a.id)),",
  " const bekliyor=id=>(S.seri||[]).some(x=>x.arac===id);\n function aracBos(km,tur){const L0=S.araclar.filter(a=>!S.yolda.some(y=>y.arac===a.id)&&!bekliyor(a.id)),")
R("function aracDonus(k,km){const o=donusIlan(k),L=S.araclar.filter(a=>!S.yolda.some(y=>y.arac===a.id));",
  "function aracDonus(k,km){const o=donusIlan(k),L=S.araclar.filter(a=>!S.yolda.some(y=>y.arac===a.id)&&!bekliyor(a.id));")
R("""function seriIsle(){if(!S.seri||!S.seri.length)return;for(const r of S.seri.slice()){const o=S.siparisler.find(x=>x.id===r.sip),a=S.araclar.find(x=>x.id===r.arac);
  if(!o||!a||S.yolda.some(y=>y.arac===a.id)||sipKalan(o)<=0||a.seriDur===o.id){S.seri=S.seri.filter(x=>x!==r);continue}
  if(stok(o)>=Math.min(a.kap,sipKalan(o))){S.seri=S.seri.filter(x=>x!==r);api.gonder(r.k,r.n,r.km,false,a.id)}}}""",
"""function seriIhtiyac(r,a,o){return Math.min(a.kap,o?sipKalan(o):a.kap)}
function seriIsle(){if(!S.seri||!S.seri.length)return;for(const r of S.seri.slice()){const o=r.sip?S.siparisler.find(x=>x.id===r.sip):null,a=S.araclar.find(x=>x.id===r.arac);
  if((r.sip&&!o)||!a||S.yolda.some(y=>y.arac===a.id)||(o&&(sipKalan(o)<=0||a.seriDur===o.id))){S.seri=S.seri.filter(x=>x!==r);continue}
  if(stok(o)>=Math.min(seriIhtiyac(r,a,o),AYAR.depoKap)){S.seri=S.seri.filter(x=>x!==r);api.gonder(r.k,r.n,r.km,!!r.donus,a.id,true)}}}""")
# gonder: eksik yükte araç rampada bekler (hemen=true ise eldekiyle çıkar)
R("""  gonder(k,n,km,donus,aid){const tk=api.teklif(k,km,donus,aid);
   if(!tk.a){msg('Bütün araçlar yolda. Biri dönünce gönderebilirsin.');return null}""",
"""  gonder(k,n,km,donus,aid,hemen){const tk=api.teklif(k,km,donus,aid);
   if(!tk.a){msg((S.seri||[]).length?'Boşta araç yok: biri yolda, biri rampada dolmayı bekliyor.':'Bütün araçlar yolda. Biri dönünce gönderebilirsin.');return null}
   if(!hemen&&!(tk.o&&tk.o.navlun)&&!(yukTur(tk.o)&&!dorseUygun(tk.a,yukTur(tk.o)))){const ih=Math.min(tk.a.kap,tk.o?sipKalan(tk.o):tk.a.kap);
    if(ih>0&&tk.adet<Math.min(ih,AYAR.depoKap)){S.seri=(S.seri||[]).filter(x=>x.arac!==tk.a.id);S.seri.push({arac:tk.a.id,sip:tk.o?tk.o.id:0,k,n,km,donus:!!donus,bekle:1});if(tk.o)tk.o.alindi=1;
     msg(`${tk.a.ad} rampada dolmayı bekliyor: ${tk.adet}/${ih} palet hazır. Bant üretince dolar ve kendiliğinden ${n} yoluna çıkar.`);kaydet();ciz();emit('filo');return{bekle:1,a:tk.a,adet:tk.adet,ih}}}""")
R("   stokDus(tk.o,tk.adet);S.bugun.giden+=tk.adet;\n   const yd=tk.adet*AYAR.yuklemePalet,tb=rampaBasla();",
  "   stokDus(tk.o,tk.adet);if(tk.o)tk.o.alindi=1;S.bugun.giden+=tk.adet;\n   const nav=tk.o&&tk.o.navlun,yd=nav?0:tk.adet*AYAR.yuklemePalet,tb=nav?T():rampaBasla();")
# navlun yükü başka fabrikadan alınır: rampaya girmez, yola alım süresi eklenir
R("tY:tb,t0:tb+yd,dur:tk.dur,teslim:false,arac:tk.a.id,sip:tk.o?tk.o.id:0};",
  "tY:tb,t0:tb+yd,dur:tk.dur+(nav?AYAR.navlun.alim:0),teslim:false,arac:tk.a.id,sip:tk.o?tk.o.id:0};if(nav)y.navlun=1;")
R("  navlun:{hedef:{teslim:10},", "  navlun:{alim:40,hedef:{teslim:10},")
R("   msg(tb>T()?`${tk.a.ad} rampa sırasında",
  "   if(nav){msg(`${tk.a.ad} navlun için ${tk.o.navlun.fab} fabrikasına gidiyor: ${tk.adet} palet ${tk.o.navlun.tur} yükleyip ${n} yoluna çıkacak`);return y}\n   msg(tb>T()?`${tk.a.ad} rampa sırasında")
R("  firmaGonder(k,n,km,id){const tk=api.firmaTeklif(k,km,id);",
  "  firmaGonder(k,n,km,id){const tk=api.firmaTeklif(k,km,id);if(tk.o&&tk.adet>0)tk.o.alindi=1;")
# bekleyen aracı hemen çıkar / bekleyişi bırak
R("  seriDurdur(aid){const r=(S.seri||[]).find(x=>x.arac===aid);",
  """  seriHemen(aid){const r=(S.seri||[]).find(x=>x.arac===aid);if(!r)return null;const o=r.sip?S.siparisler.find(x=>x.id===r.sip):null;if(stok(o)<1){msg('Depoda henüz yük yok');return null}S.seri=S.seri.filter(x=>x!==r);return api.gonder(r.k,r.n,r.km,!!r.donus,aid,true)},
  bekleyen:k=>{const r=(S.seri||[]).find(x=>x.k===k);if(!r)return null;const a=S.araclar.find(x=>x.id===r.arac),o=r.sip?S.siparisler.find(x=>x.id===r.sip):null;return a?{r,a,o,ih:seriIhtiyac(r,a,o),stok:stok(o)}:null},
  bosArac:()=>S.araclar.filter(a=>!S.yolda.some(y=>y.arac===a.id)&&!bekliyor(a.id)),
  seriDurdur(aid){const r=(S.seri||[]).find(x=>x.arac===aid);if(r&&!r.sip){S.seri=S.seri.filter(x=>x!==r);msg('Araç beklemeyi bıraktı, tesiste hazır');kaydet();ciz();emit('filo');return true}""")
R("if(r){const o=S.siparisler.find(x=>x.id===r.sip);if(o)return{t:`Sipariş serisi → ${r.n} · depoda ${Math.min(a.kap,sipKalan(o))} palet bekleniyor (${S.depo} var)`,c:'y'}}",
  "if(r){const o=r.sip?S.siparisler.find(x=>x.id===r.sip):null;if(o||!r.sip)return{t:`${o&&!r.bekle?'Sipariş serisi':'Rampada dolmayı bekliyor'} → ${r.n} · ${Math.min(stok(o),seriIhtiyac(r,a,o))}/${seriIhtiyac(r,a,o)} palet hazır`,c:'y'}}")
R("${api.seriMi(a.id)?`<p>Sipariş serisinde: ${api.seriMi(a.id).n} siparişi bitene kadar gidip gelir.</p><button class=\"btn sec\" data-f=\"seri:${a.id}\">Seriyi durdur</button>`:''}",
  "${api.seriMi(a.id)?(api.seriMi(a.id).sip?`<p>Sipariş serisinde: ${api.seriMi(a.id).n} siparişi bitene kadar gidip gelir. Her seferde dolmasını bekler.</p><button class=\"btn sec\" data-f=\"seri:${a.id}\">Seriyi durdur</button>`:`<p>Rampada dolmasını bekliyor, dolunca ${api.seriMi(a.id).n} yoluna çıkar.</p><button class=\"btn sec\" data-f=\"seri:${a.id}\">Beklemeyi bırak</button>`):''}")
# rampada bekleyen araç hızlıca aracBilgi (tesis kartı için)
R("  stokFor:k=>S?stok(api.siparis(k)):0,",
  """  stokFor:k=>S?stok(api.siparis(k)):0,
  aracBilgi(id){const a=S.araclar.find(x=>x.id===id);if(!a)return null;const y=S.yolda.find(x=>x.arac===id),r=(S.seri||[]).find(x=>x.arac===id),o=r&&r.sip?S.siparisler.find(x=>x.id===r.sip):null;
   return{a,tanim:aracTanim(a),mal:aracOz(a).d.mal,durum:api.aracDurum(a),yuk:y?{adet:y.adet,urun:y.navlun?(S.siparisler.find(x=>x.id===y.sip)||{navlun:{tur:y.urun}}).navlun.tur:y.urun,n:y.n,navlun:!!y.navlun,donus:y.donus?{adet:y.donus.adet,fab:y.donus.fab}:null,yid:y.id}:null,bekle:r?{n:r.n,ih:seriIhtiyac(r,a,o),stok:stok(o),urun:o&&o.urun||'kereste'}:null}},""")

# --- Hedefler ekranı ---
R("  donemHTML(){", r"""  hedeflerHTML(){paletInit();const ok=x=>x.r.every(z=>z.v>=z.h),tik=b=>`<b style="display:inline-block;width:18px;color:${b?'#22a06b':'#9aa3ab'}">${b?'✓':'○'}</b>`,
   sat=r=>`<li class="${r.v>=r.h?'ok':''}">${r.v>=r.h?'✓':'○'} ${r.ad} <small>(${r.h>=1e5?'%'+Math.floor(Math.min(1,r.v/r.h)*100):f(Math.min(Math.round(r.v),r.h))+'/'+f(r.h)})</small></li>`,
   satir=(ad,H,acik,ac,not)=>{const x=hedefListe(H||{}),t=acik!==undefined?acik:ok(x);return`<div style="padding:7px 0;border-bottom:1px solid var(--ln)"><div>${tik(t)}<b>${ad}</b>${ac?` <small style="color:var(--mut)">· ${ac}</small>`:''}</div>${not?`<p style="margin:2px 0 0 18px;color:var(--mut)">${not}</p>`:''}${t||!x.r.length?'':`<ul class="goal" style="margin:3px 0 0 18px">${x.r.map(sat).join('')}</ul>`}</div>`},
   kart=(b,ic)=>`<div class="tile"><h3>${b}</h3>${ic}</div>`,M=MK(),dn=S.donem||0,DA=AYAR.donemler;
   const acar=['Başlangıç: Bursa, İstanbul ve yakın şehirler, kamyon ve kiralık araç',
    'Sunta hattı, orta depo, ithal tomruk, gar (tren), sevkiyat ve satın alma ofisi, yeni şehirler',
    'Mobilya hattı, büyük depo, teknik servis ve hukuk ofisi, yeni şehirler',
    'İhracat siparişleri, havalimanı, liman, dağıtım merkezi, dış ticaret ofisi'];
   const donem=kart('Dönemler',DA.map((D,i)=>i===0?satir(`${D.ad}`,{},true,'başlangıç',acar[0]):satir(`${D.ad}`,D.hedef,dn>=i,dn>=i?'geçildi':dn+1===i?`sıradaki · geçiş ₺${f(D.fiyat)}, ayda ₺${f(D.gider[1])} ekip`:'kilitli',`Açar: ${acar[i]}`)).join('')+`<p style="margin-top:6px">Dönemi alttaki <b>Dönem</b> düğmesinden geçersin. Hedefler tamamlanınca geçiş açılır.</p>`);
   const arac=kart('Araçlar (Market)',[satir('Kamyon · 10 palet',M.kamyon.hedef,undefined,`₺${f(M.kamyon.fiyat)}`),...Object.entries(M.cekici).map(([k,C])=>satir(`${C.ad} çekici`,C.hedef,undefined,`₺${f(C.fiyat)} + dorse`)),...Object.entries(M.dorse).filter(([k,D])=>D.hedef).map(([k,D])=>satir(D.ad,D.hedef,undefined,`₺${f(D.fiyat)}`))].join(''));
   const firm=kart('Nakliye firmaları',AYAR.firmalar.map(F=>satir(F.ad,F.hedef||{},undefined,`${F.arac.tur} kiralar, günde ₺${f(F.arac.gunluk)}`)).join(''));
   const B=AYAR.bantSv,bs=(S.bantSv||1);
   const uret=kart('Üretim ve depo',B.slice(1).map((x,i)=>satir(`Bant seviye ${i+2} · vardiyada ${x.palet} palet`,x.hedef,bs>=i+2,bs>=i+2?'kuruldu':`₺${f(x.fiyat)}`)).join('')
    +satir('Sunta hattı (Bant 2)',AYAR.sunta.hedef,!!S.suntaHat||undefined,S.suntaHat?'kuruldu':`₺${f(AYAR.sunta.fiyat)}`)
    +satir('Mobilya hattı (Bant 3)',AYAR.mobilya.hedef,!!S.mobHat||undefined,S.mobHat?'kuruldu':`₺${f(AYAR.mobilya.fiyat)} · sunta hattı da gerekir`)
    +AYAR.depoSv.slice(1).map((x,i)=>satir(`${x.ad} · ${f(x.kap)} palet`,x.hedef,(S.depoSv||0)>=i+1||undefined,(S.depoSv||0)>=i+1?'kuruldu':`₺${f(x.fiyat)}`)).join(''));
   const ofs=kart('Yönetim ofisleri',Object.entries(AYAR.ofisler).map(([k,O])=>satir(O.ad,{donem:O.donem},ofis(k)||undefined,ofis(k)?'açık':`₺${f(O.kur)}, ayda ₺${f(O.maas)}`)).join(''));
   const yat=kart('Tasarruf yatırımları (Panel)',Object.entries(AYAR.yatirim).map(([k,Y])=>{const h=hedefDurum(k);return`<div style="padding:7px 0;border-bottom:1px solid var(--ln)"><div>${tik(h.tamam)}<b>${Y.ad}</b> <small style="color:var(--mut)">· ${S.yat[k]?'kuruldu':'₺'+f(Y.fiyat)}</small></div>${h.tamam?'':`<ul class="goal" style="margin:3px 0 0 18px">${h.r.map(sat).join('')}</ul>`}</div>`}).join(''));
   const TA_=AYAR.terminal,is=kart('İşler ve pazarlar',satir('Navlun işleri (başka fabrikaların yükü)',AYAR.navlun.hedef,undefined,'','Üretim gerekmez: uygun dorseli boş aracı gönderirsin.')
    +satir('Büyük siparişler (40-120 palet, primli)',{itibar:AYAR.itibar.buyukMin},undefined,'','Ayrıca 3 teslimat.')
    +satir('Frigorifik dorse ve gıda dönüş yükleri',{donus:5})
    +satir('Gar · tren',{donem:TA_.gar.donem})+satir('Havalimanı · kargo uçağı',{donem:TA_.hava.donem})+satir('Liman · konteyner ihracatı',{donem:TA_.liman.donem})
    +satir('İhracat siparişleri (€ öder)',{donem:3,itibar:AYAR.itibar.ihracatMin},undefined,'','Ayrıca 15 teslimat.'));
   return`<div class="tile" style="grid-column:1/-1"><h3>Nasıl ilerlerim?</h3><p>Her yeni şey bir hedefle açılır. ✓ tamam, ○ eksik; parantezde ilerleme. Teslim edilen palet: <b>${f(S.paletTeslim)}</b> · kereste satışı: <b>₺${f(S.ciro||0)}</b> · itibar: <b>${Math.round(itb())}</b> · dönem: <b>${DA[dn].ad}</b></p></div>`+donem+uret+arac+firm+ofs+yat+is},
  donemHTML(){""")
R("<dt>Geçiş bedeli</dt><dd>₺${f(D.fiyat)}</dd><dt>${D.gider[0]}</dt><dd class=\"dn\">₺${f(D.gider[1])} / ay</dd></dl>",
  "<dt>Geçiş bedeli</dt><dd>₺${f(D.fiyat)}</dd><dt>${D.gider[0]}</dt><dd class=\"dn\">₺${f(D.gider[1])} / ay</dd></dl><button class=\"btn sec\" onclick=\"closePop&&closePop();goScr('hedef')\">Bütün hedefler</button>")

# menü düğmesi ve ekran
R(""" <button data-s="banka"><svg""", """ <button data-s="hedef"><svg viewBox="0 0 24 24"><path d="M5 21V4"/><path d="M5 4h12l-2 4 2 4H5"/></svg>Hedefler</button>
 <button data-s="banka"><svg""")

# --- harita etiketi: siparişsiz şehir pazar fiyatını gösterir ---
R(":lvl>=1?`${c.n}<small><b>${d.q} palet</b> ${d.n.toLowerCase()} istiyor</small>`:c.n;",
  ":lvl>=1?`${c.n}<small class=\"pz\">sipariş yok · pazar ₺${fmt(d.price)}</small>`:c.n;")
R("<summary>Haftalık talep ve pazar payı</summary><h3>Bu şehir her hafta ne almak istiyor?</h3>",
  "<summary>Pazar bilgisi (sipariş değil)</summary><h3>Şehrin haftalık pazarı</h3>")
R("<p class=\"hint\">Talep: şehrin bir haftada almak istediği miktar. Ok, fiyatın son günlerde ne yöne gittiğini gösterir.</p>",
  "<p class=\"hint\">Bu tablo sipariş değildir: şehrin bir haftalık pazar büyüklüğünü gösterir. Siparişler kartın üstünde kırmızı kutuda, süresiyle birlikte çıkar. Ok, fiyatın son günlerde ne yöne gittiğini gösterir.</p>")
R("'<p class=\"hint\">Şu an sipariş yok. Kamyon gönderirsen pazar fiyatından satılır.</p>'",
  "`<div class=\"ord pzK\"><div><b>Sipariş yok · pazar satışı</b><span>Araç gönderirsen yük pazar fiyatından satılır (₺${fmt(CORE.teklif(c.k,1).fiyat)} / palet), para teslimde gelir.</span></div></div>`")
R("${o.navlun?`<span>Yük Süleymanpaşa'dan alınır, depodan kereste gitmez · ${o.navlun.tur==='gıda'?'frigorifik dorse':o.navlun.tur==='tekstil'?'kapalı kasa':'uygun dorse'} · teslimat sayısına yazılmaz</span>`:''}",
  "${o.navlun?`<span><b style=\"display:inline\">Navlun nedir?</b> Başka bir fabrikanın yükünü taşıma işi; sen üretmezsin. Boştaki uygun aracı gönder: araç Süleymanpaşa'daki ${o.navlun.fab} fabrikasından ${o.adet} palet ${o.navlun.tur} yükler (~${CORE.sure(CORE.AYAR.navlun.alim)}), ${o.n}'a götürür. Rampamızı ve depomuzu kullanmaz. Gerekli dorse: ${o.navlun.tur==='gıda'?'frigorifik':o.navlun.tur==='tekstil'?'kapalı kasa (ya da kamyon)':o.navlun.tur==='seramik'?'tenteli ya da açık kasa':'tenteli, kapalı kasa ya da kamyon'}. Ücret palet başı ₺${fmt(o.fiyat)}, iş bitince ödenir. Teslimat hedeflerine yazılmaz.</span>`:''}")

# --- şehir kartı gönder düğmeleri ---
R("""function gonderBtn(km){if(!CORE.hazir)return'<button class="go" data-a="send">Kamyon gönder</button>';const S=CORE.S(),bos=S.araclar.find(a=>!S.yolda.some(y=>y.arac===a.id));if(!bos){""",
  """function gonderBtn(km){if(!CORE.hazir)return'<button class="go" data-a="send">Kamyon gönder</button>';const S=CORE.S(),bk=sel&&CORE.bekleyen(sel.k);
 if(bk){const ek=CORE.bosArac().length;return`<div class="ord pzK"><div><b>${bk.a.ad} rampada dolmayı bekliyor · ${Math.min(bk.stok,bk.ih)}/${bk.ih} palet</b><div class="lvl"><i style="width:${Math.round(Math.min(1,bk.stok/bk.ih)*100)}%"></i></div><span>Bant ürettikçe dolar; dolunca kendiliğinden ${sel.n} yoluna çıkar.</span></div></div><button class="go sec" data-a="sendnow" ${bk.stok<1?'disabled':''}>Beklemeden gönder · ${Math.min(bk.stok,bk.ih)} palet</button><button class="go sec" data-a="sendcancel">Beklemeyi bırak</button>${ek?'<button class="go" data-a="send">Başka araç gönder</button>':''}`}
 const bos=CORE.bosArac()[0];if(!bos){""")
R("""const dt=sel&&CORE.donusTeklif(sel.k,km,CORE.teklif(sel.k,km,1).a);return'<button class="go" data-a="send">Kamyon gönder</button>'+(dt&&dt.ok?""",
  """const dt=sel&&CORE.donusTeklif(sel.k,km,CORE.teklif(sel.k,km,1).a),tk=CORE.teklif(sel.k,km),nv=tk.o&&tk.o.navlun,ih=tk.a?Math.min(tk.a.kap,tk.o?CORE.sipKalan(tk.o):tk.a.kap):0,eks=!nv&&tk.a&&tk.adet<Math.min(ih,CORE.AYAR.depoKap);
 if(nv)return`<button class="go" data-a="send">Navlunu taşı · ${tk.a?tk.a.ad:'araç'} ${tk.o.navlun.fab}'dan yükler</button>`;
 if(eks)return`<button class="go" data-a="send">Rampada doldur, dolunca gönder · ${tk.adet}/${ih} palet hazır</button><button class="go sec" data-a="sendnow">Beklemeden gönder · ${tk.adet} palet</button>${dt&&dt.ok?`<p class="hint">Dönüş yüküyle gönderilecekse önce araç dolmalı ya da beklemeden gönder.</p>`:''}`;
 return'<button class="go" data-a="send">Kamyon gönder</button>'+(dt&&dt.ok?""")
# stok yokken: araç rampada bekleyebilir
R("""if(CORE.stokFor(sel&&sel.k)<1)return`<button class="go" data-a="send" disabled>Kamyon gönder</button><p class="hint" style="color:var(--a)">Gönderemezsin: depoda ${su?so.urun:'kereste'} yok. ${su?(so.urun==='mobilya'?'Mobilya hattı':'Sunta hattı'):'Bant'} üretince gönderebilirsin.</p>`""",
  """if(CORE.stokFor(sel&&sel.k)<1)return`<button class="go" data-a="send">Rampaya çek, dolunca gönder</button><p class="hint" style="color:var(--a)">Depoda ${su?so.urun:'kereste'} yok. Araç rampada bekler; ${su?(so.urun==='mobilya'?'mobilya hattı':'sunta hattı'):'bant'} ürettikçe dolar, dolunca kendiliğinden çıkar.</p>`""")
R("""if(CORE.gonder(sel.k,sel.n,km,a==='sendd')){syncTrips();showCity(sel);notify({t:'Kamyon tesiste yükleniyor',s:sel.n+' seferi · yükleme bitince yola çıkar · Filo ekranından izle',go:()=>goScr('filo')})}}""",
  """const g=CORE.gonder(sel.k,sel.n,km,a==='sendd');if(g){syncTrips();showCity(sel);notify(g.bekle?{t:`${g.a.ad} rampada dolmayı bekliyor`,s:`${g.adet}/${g.ih} palet hazır · dolunca ${sel.n} yoluna kendiliğinden çıkar`,go:()=>goScr('filo')}:{t:'Kamyon tesiste yükleniyor',s:sel.n+' seferi · yükleme bitince yola çıkar · Filo ekranından izle',go:()=>goScr('filo')})}}
 if(a==='sendnow'&&sel){const bk=CORE.bekleyen(sel.k);const r=route(HOME.k,sel.k);const km=Math.round(r.L*11.1*1.22);if(bk?CORE.seriHemen(bk.a.id):CORE.gonder(sel.k,sel.n,km,false,undefined,true)){syncTrips();showCity(sel)}}
 if(a==='sendcancel'&&sel){const bk=CORE.bekleyen(sel.k);if(bk){if(bk.r.sip)CORE.seriDurdur(bk.a.id);else CORE.seriDurdur(bk.a.id);syncTrips();showCity(sel)}}""")

# --- sefer önizlemesi: dolu yük, tomruk dahil kâr ---
R("<dt>Yük</dt><dd>${tk.adet} palet${tk.a?` · ${tk.a.ad}`:' · araç yok'}</dd>",
  "${(()=>{const bk=CORE.bekleyen(c.k);if(bk)return`<dt>Yük</dt><dd>${bk.ih} palet · ${bk.a.ad}<small style=\"display:block;color:var(--mut);font-size:11px\">rampada doluyor: ${Math.min(bk.stok,bk.ih)}/${bk.ih} hazır</small></dd>`;const ih=tk.a?Math.min(tk.a.kap,tk.o?CORE.sipKalan(tk.o):tk.a.kap):0;return`<dt>Yük</dt><dd>${tk.o&&tk.o.navlun?tk.adet:ih} palet${tk.a?` · ${tk.a.ad}`:' · araç yok'}${tk.a&&!(tk.o&&tk.o.navlun)&&tk.adet<ih?`<small style=\"display:block;color:var(--mut);font-size:11px\">depoda ${tk.adet} hazır, kalanı rampada beklerken üretilir</small>`:''}</dd>`})()}")
R("`<dt>Fiyat</dt><dd>₺${fmt(tk.fiyat)} / palet · pazar</dd><dt>Teslimde gelir</dt><dd class=\"up\">+₺${fmt(tk.gelir)}</dd>`}",
  "(()=>{const ih=tk.a?tk.a.kap:10;tk.gelir=ih*tk.fiyat;return`<dt>Fiyat</dt><dd>₺${fmt(tk.fiyat)} / palet · pazar</dd><dt>Teslimde gelir</dt><dd class=\"up\">+₺${fmt(tk.gelir)}<small style=\"display:block;color:var(--mut);font-size:11px\">dolu araçla (${ih} palet)</small></dd>`})()}")
R("${tk.o?'':`<dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot)}</b></dd>`}`}${donusHTML(c,km,tk)}`}",
  "${tk.o?'':`<dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot)}</b><small style=\"display:block;color:var(--mut);font-size:11px\">tomruk maliyeti (₺${fmt(CORE.AYAR.tomrukPalet*CORE.AYAR.tomrukTon)}/palet) düşünce ₺${fmt(tk.gelir-tk.mazot-Math.round(tk.gelir/tk.fiyat*CORE.AYAR.tomrukPalet*CORE.AYAR.tomrukTon))}</small></dd>`}`}${donusHTML(c,km,tk)}`}")
# firma teklifi: zarar kırmızı, eksik yük yazılı
R("<small>${ne||`kâr ₺${fmt(tk.gelir-tk.ucret)} · %${Math.round(F.guven*100)} zamanında`}</small>",
  "<small>${ne||`${tk.gelir-tk.ucret<0?`<span style=\"color:#e3141b\">zarar −₺${fmt(tk.ucret-tk.gelir)}</span>`:`kâr ₺${fmt(tk.gelir-tk.ucret)}`} (₺${fmt(tk.gelir)} gelir − ₺${fmt(tk.ucret)} ücret)${tk.adet<F.yukKap?` · eksik yük: ${tk.adet}/${F.yukKap}, firma yine tam ücret alır`:''} · %${Math.round(F.guven*100)} zamanında`}</small>")

# --- CSS: üst çubuk kolay basılsın, pazar kutusu gri, Hedefler ---
R("</style></head><body>", """/* v2.7: üst çubuk telefonda kolay basılsın; siparişsiz şehir etiketi gri; pazar kutusu */
@media (max-height:430px){
 #top{top:max(10px,env(safe-area-inset-top))!important;gap:5px!important}
 #top>button,#top>div{min-height:40px;padding:5px 10px!important;border-radius:9px}
 #top span{font-size:9px!important}#top b{font-size:12px!important}
 #bell{width:40px;height:40px}
}
.lbl small.pz{color:#7b858e;font-weight:400}
.ord.pzK{background:#f3f5f7;border-color:#cfd5db!important}.ord.pzK span{font-size:11px}.ord.pzK b{color:var(--ink)}
@media (display-mode:standalone){#tamB{display:none}}
</style></head><body>""")
R(" terminal:['Terminal',", " hedef:['Hedefler','Açılan ve açılacak her şey, aşama aşama',()=>CORE.hazir?CORE.hedeflerHTML():''],\n terminal:['Terminal',")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch30 tamam')

# --- 10× düğmesinin yanına 20× ve 30× (test hızı, kaydedilmez) ---
s=open(d+'oyun/index.html',encoding='utf-8').read()
R("""  b.onclick=()=>{api.carpan=api.carpan>1?1:10;const a=api.carpan>1;b.setAttribute('aria-pressed',a);b.textContent=a?'10× açık':'10×';msg(a?'Test hızı açık: zaman ve araçlar 10 kat hızlı':'Normal hız')};""",
"""  const HB=[[b,10]];for(const k of[20,30]){const x=document.createElement('button');x.id='hiz'+k;x.className='hiz hizE';x.textContent=k+'×';x.setAttribute('aria-pressed','false');x.setAttribute('aria-label','Zamanı '+k+' kat hızlandır');document.body.appendChild(x);HB.push([x,k])}
  const hizYaz=()=>HB.forEach(([x,k])=>{const a=api.carpan===k;x.setAttribute('aria-pressed',a);x.textContent=k+'×'});
  HB.forEach(([x,k])=>x.onclick=()=>{api.carpan=api.carpan===k?1:k;hizYaz();msg(api.carpan>1?`Test hızı açık: zaman ve araçlar ${k} kat hızlı`:'Normal hız')});""")
R("""   else if(n==='hiz'){api.carpan=api.carpan>1?1:10;""", """   else if(n==='hiz'){api.carpan=api.carpan>1?1:10;document.querySelectorAll('#notBtn,.hizE').forEach(x=>x.setAttribute('aria-pressed',x.textContent===api.carpan+'×'));""")
R("</style></head><body>", """#hiz20,#hiz30{position:fixed;z-index:60;color:#fff;border:0;border-radius:999px;padding:9px 0;font:600 14px/1 inherit;box-shadow:0 4px 14px #0003;cursor:pointer;min-width:54px;background:#16191d;bottom:calc(max(32px,calc(env(safe-area-inset-bottom) + 26px)) + 62px);right:calc(max(10px,env(safe-area-inset-right)) + 62px)}
#hiz30{right:calc(max(10px,env(safe-area-inset-right)) + 124px)}.hizE[aria-pressed=true]{background:#e3141b}
@media (max-height:430px){#hiz20,#hiz30{bottom:calc(max(18px,calc(env(safe-area-inset-bottom) + 14px)) + 34px);min-width:40px;padding:7px 0;font-size:12px;right:calc(max(10px,env(safe-area-inset-right)) + 46px)}#hiz30{right:calc(max(10px,env(safe-area-inset-right)) + 92px)}}
</style></head><body>""")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('hız düğmeleri tamam')
