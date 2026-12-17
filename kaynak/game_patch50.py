# v4.5 Oyuncu notları: mazot tankı, gerçek enerji verisi, haftalık ödeme, muhasebe dökümü, ihale masası.
# - Mazot tankı: otomatik doldurma kasada ay sonu giderinin tamamı yoksa hiç almıyordu (bir kez uyarıp susuyordu).
#   Artık önümüzdeki haftalık ödeme kadar kasayı ayırır, kalanıyla alabildiği kadar alır (en az 300 L), her gün ve
#   her seferden sonra bakar; almadıysa nedeni S.tankNot'ta, tank kartında görünür.
#   Tank seviyeleri (AYAR.tankSv): 3.000 L → 6.000 L (₺55.000, 40 teslim, ayda ₺2.000) → 12.000 L (₺120.000,
#   Bölge firması, ayda ₺4.500). Büyük tank mazot zammından önce dolmayı sağlar ama para tankta yatar.
# - api.enerjiAnlik(): bant ve hatların anlık kW dökümü, güneş, şebekeye satış. Tesisteki enerji kartı bununla çalışır
#   (eskiden ayrı bir deneme simülasyonu gösteriyordu: "üretilen fazla ama satış sıfır" oradan geliyordu).
# - Ödemeler haftalık: maaş, SGK, kira, depo, ekipler, faturalar her 7 günde (gün 8, 15, 22...) aylığın 7/30'u;
#   elektrik ve su o haftanın gerçek tüketimi. Banka (kredi taksiti, faiz, miras, mevduat) ay sonunda kalır.
#   api.haftaKalemler, haftaToplam, bankaKalemleri, odemeY() {gun,top,hafta,banka,bankaGun}. api.ayToplam artık
#   sıradaki ödeme (hafta + o güne denk gelen banka).
# - Muhasebe kartı (muhKart): haftalık ödeme dökümü; personel yükü net maaş / SGK / gelir ve damga vergisi diye
#   ayrılır (toplam aynı, yalnız görünürlük). Banka ay sonu ayrı.
# - İhale masası (AYAR.ihale, S.ihale): 5 teslimattan sonra gündüz 2,5–5,5 saatte bir kamu/şirket ihalesi
#   (15–40 palet kereste, fiyat %12 primli). 45 dk içinde Düşük/Piyasa/Yüksek teklif ver; dosya bedeli ₺3.000.
#   Sonuç 20 dk sonra; şans teklif + itibar − rakip gücü. Kazanınca %6 kesin teminat yatırılır, sipariş gelir;
#   tamamlanınca teminat geri, yarım kalır ya da iptal olursa yanar. ZOR OYUN: ek gelir fırsatı ama nakit bağlar,
#   kapasiteni aşan ihale itibar ve teminat yakar.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# ---------- AYAR ----------
R("  ayGun:30, hedefPalet:10,",
  "  ayGun:30, hedefPalet:10, haftaGun:7,\n"
  "  tankSv:[{kap:3000},{kap:6000,fiyat:55000,aylik:2000,hedef:{teslim:40}},{kap:12000,fiyat:120000,aylik:4500,hedef:{donem:1}}], // v4.5 mazot tankı seviyeleri\n"
  "  ihale:{acilis:5,aralik:[150,330],saat:[8,20],karar:45,sonuc:20,adetler:[15,20,25,30,40],prim:1.12,dosya:3000,teminat:.06,gunPalet:8,ekGun:2,\n"
  "   secenek:[{ad:'Düşük',c:.92,sans:.62},{ad:'Piyasa',c:1,sans:.42},{ad:'Yüksek',c:1.08,sans:.2}],itibarC:.004,rakipC:.04}, // v4.5 ihale masası\n")

# ---------- mazot tankı ----------
R("function olayUygula(){if(!S)return;","function olayUygula(){if(!S)return;tankKur();")
R(" function hedefListe(H){",
  " function tankKur(){const Y=AYAR.yatirim.tank,L=AYAR.tankSv[S.tankSv||0]||AYAR.tankSv[0];Y.kap=L.kap;Y.esik=Math.round(L.kap*.2)}\n"
  " const tankAylik=()=>{let m=0;for(let i=1;i<=(S.tankSv||0);i++)m+=AYAR.tankSv[i].aylik;return S.yat&&S.yat.tank?m:0};\n"
  " function hedefListe(H){")
R("...(depoAylik()?[[",
  "...(tankAylik()?[[`Mazot tankı (${f(AYAR.yatirim.tank.kap)} L): bakım ve sigorta`,tankAylik()]]:[]),...(depoAylik()?[[")
R("const bk=S.araclar.filter(a=>!a.kiralik).reduce((s_,a)=>s_+aracBakim(a),0);if(bk)pl('bakim'",
  "{const ta=tankAylik();if(ta)pl('bakim',-ta*dm/(AYAR.ayGun*1440))}const bk=S.araclar.filter(a=>!a.kiralik).reduce((s_,a)=>s_+aracBakim(a),0);if(bk)pl('bakim'")
i=s.find("  tankDoldur(oto){");j=s.find("  gunesKW,hedefDurum,takvimAy,",i);assert i>0 and j>i
s=s[:i]+r"""  tankDoldur(oto){const Y=AYAR.yatirim.tank;if(!S.yat.tank)return false;const birim=AYAR.mazotFiyat*(1-Y.indirim);let L=Math.floor(Y.kap-S.tankL);
   if(L<50){if(!oto)msg('Mazot tankı zaten dolu');S.tankNot='';return false}
   if(oto){const ayir=api.ayToplam(),bos=S.kasa-ayir;L=Math.min(L,Math.floor(bos/birim));
    if(L<300){const n=`Kasa sıradaki ödemeye (₺${f(ayir)}) ayrıldı; ${f(Math.floor(Y.kap-S.tankL))} L için ₺${f(Math.round((Y.kap-S.tankL)*birim))} daha gerekiyor`;if(S.tankNot!==n){S.tankNot=n;if(S.tankUyGun!==S.gun){S.tankUyGun=S.gun;msg('Mazot tankı otomatik dolmadı: '+n)}}return false}}
   const m=Math.round(L*birim);if(S.kasa<m){msg(`Kasa yetmiyor: ₺${f(m)} gerekli`);return false}
   S.tankNot='';hareket(`Toptan mazot (${f(L)} L, %${Math.round(Y.indirim*100)} ucuz)${oto?' · otomatik':''}`,-m,'stok');S.tankL+=L;msg(`Mazot tankına ${f(L)} L girdi (${f(S.tankL)} / ${f(Y.kap)} L) · −₺${f(m)}`);kaydet();ciz();emit('tank');return true},
  otoMazot(v){S.otoMazot=!!v;S.tankNot='';msg(v?`Otomatik doldurma açık: tank ${f(AYAR.yatirim.tank.esik)} L altına inince toptan mazot alınır (sıradaki ödeme kasada ayrılır)`:'Otomatik doldurma kapalı');kaydet();if(v)api.tankKontrol();return S.otoMazot},
  tankKontrol(){if(S.yat.tank&&S.otoMazot&&S.tankL<AYAR.yatirim.tank.esik)api.tankDoldur(true);else if(S.tankNot&&S.tankL>=AYAR.yatirim.tank.esik)S.tankNot=''},
  tankBilgi(){const Y=AYAR.yatirim.tank,sv=S.tankSv||0,N=AYAR.tankSv[sv+1],h=N?hedefListe(N.hedef):null;return{var:!!S.yat.tank,L:S.tankL||0,kap:Y.kap,esik:Y.esik,oto:!!S.otoMazot,not:S.tankNot||'',birim:AYAR.mazotFiyat*(1-Y.indirim),pompa:AYAR.mazotFiyat,sv,aylik:tankAylik(),sonraki:N?{kap:N.kap,fiyat:N.fiyat,aylik:N.aylik,hedef:h}:null}},
  tankBuyut(){const sv=S.tankSv||0,N=AYAR.tankSv[sv+1];if(!S.yat.tank){msg('Önce mazot tankını kur');return false}if(!N){msg('Tank en büyük boyda');return false}
   if(!hedefListe(N.hedef).tamam){msg('Büyük tank kilitli: önce hedefi tamamla');return false}if(!api.harca(N.fiyat,`Mazot tankı büyütüldü: ${f(N.kap)} L`,'yatirim'))return false;
   S.tankSv=sv+1;tankKur();S.tankNot='';msg(`Mazot tankı ${f(N.kap)} L oldu · ayda ₺${f(N.aylik)} bakım ve sigorta. Zamdan önce doldurmak artık daha çok kazandırır.`);kaydet();ciz();emit('tank');api.tankKontrol();return true},
  enerjiAnlik(){const E=AYAR.enerji,t=T(),b=S.bant,L=yukKW(b),pv=S.yat.gunes?gunesKW((t%1440)/60):0,kw=L.top,ken=Math.min(kw,pv);
   return{kw,pv,satis:pv-ken,sebeke:kw-ken,L:L.L,gunes:!!S.yat.gunes,tepe:S.yat.gunes?AYAR.yatirim.gunes.kw*.85*mevsim(takvimAy()):0,satFiyat:AYAR.yatirim.gunes.satis,kwhFiyat:E.kwhFiyat}},
"""+s[j:]
# tüketim dökümü tek yerde
a="kw=E.bazKW+(b==='calisiyor'?E.bantKW:0)+(S.suntaHat&&S.suntaB==='calisiyor'?AYAR.sunta.kw:0)+(S.mobHat&&S.mobB==='calisiyor'?AYAR.mobilya.kw:0)+(S.gidaHat&&(S.gidaB==='calisiyor'||(S.gida||0)>0)?AYAR.gida.kw:0)+(S.tekHat&&S.tekB==='calisiyor'?AYAR.tekstil.kw:0)+(S.kimHat&&S.kimB==='calisiyor'?AYAR.kimya.kw:0)+(S.yapiHat&&S.yapiB==='calisiyor'?AYAR.yapi.kw:0)+(S.metHat&&S.metB==='calisiyor'?AYAR.metal.kw:0)+skw,"
R(a,"kw=yukKW(b).top+skw,")
R(" function hedefListe(H){",
  " function yukKW(b){const E=AYAR.enerji,L=[['Ofis, ışık, forklift',E.bazKW],['Bant 1 · kereste',b==='calisiyor'?E.bantKW:0]];\n"
  "  if(S.suntaHat)L.push(['Bant 2 · sunta',S.suntaB==='calisiyor'?AYAR.sunta.kw:0]);if(S.mobHat)L.push(['Bant 3 · mobilya',S.mobB==='calisiyor'?AYAR.mobilya.kw:0]);\n"
  "  if(S.gidaHat)L.push(['Bant 4 · gıda (soğuk oda)',(S.gidaB==='calisiyor'||(S.gida||0)>0)?AYAR.gida.kw:0]);if(S.tekHat)L.push(['Bant 5 · tekstil',S.tekB==='calisiyor'?AYAR.tekstil.kw:0]);\n"
  "  if(S.kimHat)L.push(['Bant 6 · kimya',S.kimB==='calisiyor'?AYAR.kimya.kw:0]);if(S.yapiHat)L.push(['Bant 7 · yapı',S.yapiB==='calisiyor'?AYAR.yapi.kw:0]);if(S.metHat)L.push(['Bant 8 · metal',S.metB==='calisiyor'?AYAR.metal.kw:0]);\n"
  "  return{L,top:L.reduce((a,x)=>a+x[1],0)}}\n"
  " function hedefListe(H){")
R("olayGun(dayN);navlunGun();","api.tankKontrol();olayGun(dayN);navlunGun();")

# ---------- haftalık ödeme ----------
R("  ayToplam:()=>api.ayKalemler().reduce((a,x)=>a+x[1],0),",
  "  haftaKalemler(){const g=AYAR.haftaGun/AYAR.ayGun;return api.ayKalemler().filter(x=>x.length<3).map(x=>/^(Elektrik|Su) faturası|^Şebekeye/.test(x[0])?x:[x[0],Math.round(x[1]*g)]).filter(x=>x[1])},\n"
  "  haftaToplam:()=>api.haftaKalemler().reduce((a,x)=>a+x[1],0),\n"
  "  bankaKalemleri:ab=>api.ayKalemler(ab).filter(x=>x.length>=3),\n"
  "  odemeY(){const H=AYAR.haftaGun,kh=H-((S.gun-1)%H),ka=AYAR.ayGun-((S.gun-1)%AYAR.ayGun),ht=api.haftaToplam(),bt=api.bankaKalemleri().reduce((a,x)=>a+x[1],0);return{gun:Math.min(kh,ka),haftaGun:kh,hafta:ht,banka:bt,bankaGun:ka,top:(kh<=ka?ht:0)+(ka<=kh?bt:0)}},\n"
  "  ayToplam:()=>api.odemeY().top,\n"
  "  muhKart:()=>muhKart(),\n")
R("if(dayN%AYAR.ayGun===1&&dayN>1){let top=0;for(const[n,m,kat,k,an]of api.ayKalemler(dayN-AYAR.ayGun)){hareket('Ay sonu: '+n,-m,kat||'odeme');top+=m;if(k){k.kalan-=an;k.kalanAy--}}S.fatura={kwh:0,su:0,sat:0,tas:{}};bankaAySonu();S.mesaiAy=0;msg(`Ay sonu ödemesi: −₺${f(top)}`)}",
  "if(dayN%AYAR.haftaGun===1&&dayN>1){let top=0;for(const[n,m]of api.haftaKalemler()){hareket('Hafta sonu: '+n,-m,'odeme');top+=m}S.fatura.kwh=0;S.fatura.su=0;S.fatura.sat=0;msg(`Haftalık ödeme yapıldı: maaş, SGK, kira ve faturalar −₺${f(top)}`);duy('haftaOdeme',top)}\n"
  "   if(dayN%AYAR.ayGun===1&&dayN>1){let top=0;for(const[n,m,kat,k,an]of api.bankaKalemleri(dayN-AYAR.ayGun)){hareket('Ay sonu banka: '+n,-m,kat||'odeme');top+=m;if(k){k.kalan-=an;k.kalanAy--}}S.fatura.tas={};bankaAySonu();S.mesaiAy=0;if(top)msg(`Ay sonu banka ödemesi: −₺${f(top)}`)}")
R("{const k=AYAR.ayGun-((S.gun-1)%AYAR.ayGun),top=api.ayToplam();if(k===3)msg(S.kasa<top?`Dikkat: 3 gün sonra ₺${f(top)} ödeme var, kasa yetmiyor!`:`3 gün sonra ay sonu ödemesi: ₺${f(top)}`)}",
  "{const o=api.odemeY();if(o.gun===2&&o.top>0)msg(S.kasa<o.top?`Dikkat: 2 gün sonra ₺${f(o.top)} ödeme var, kasa yetmiyor!`:`2 gün sonra ödeme günü: ₺${f(o.top)}`)}")
# eski ay sonu yazıları
R("top=api.ayToplam(),kg=AYAR.ayGun-((d-1)%AYAR.ayGun);for(const o of olayL())","top=api.ayToplam(),kg=api.odemeY().gun;for(const o of olayL())")
R("r.push(['am',`Ay sonu ${kg} gün sonra: kasa ₺${f(top-S.kasa)} eksik`])","r.push(['am',`Ödeme günü ${kg} gün sonra: kasa ₺${f(top-S.kasa)} eksik`])")
R("const mu=`<div class=\"tile\" style=\"grid-column:span 2\"><h3>Muhasebe</h3><dl><dt>Ay sonu (${kg} gün)</dt><dd>−₺${f(top)}</dd><dt>Kasa</dt><dd class=\"${S.kasa<0?'dn':''}\">${sg(S.kasa)}</dd>${S.kasa<top?`<dt>Eksik</dt><dd class=\"dn\">₺${f(top-S.kasa)}</dd>`:''}</dl>${muhT}<button class=\"btn sec\" data-go=\"banka\">Banka</button></div>`;",
  "const mu=`<div class=\"tile\" style=\"grid-column:span 2\">${muhKart()}${muhT}<button class=\"btn sec\" data-go=\"banka\">Banka</button></div>`;")
R("  kasaPop(){const ay=AYAR.ayGun-((S.gun-1)%AYAR.ayGun),net=S.toplamGelir-S.toplamGider;",
  "  kasaPop(){const OY=api.odemeY(),net=S.toplamGelir-S.toplamGider;")
R("`<b class=\"t\">Ay sonu (${ay} gün sonra)</b><dl>${api.ayKalemler().map(([n,m])=>`<dt>${n}</dt><dd class=\"${m<0?'up':'dn'}\">${m<0?'+':'−'}₺${f(Math.abs(m))}</dd>`).join('')}<dt class=\"tot\">Toplam (şimdiye kadar)</dt><dd class=\"tot\">−₺${f(api.ayToplam())}</dd></dl>`+",
  "`<b class=\"t\">Haftalık ödeme (${OY.haftaGun} gün sonra)</b><dl>${api.haftaKalemler().map(([n,m])=>`<dt>${n}</dt><dd class=\"${m<0?'up':'dn'}\">${m<0?'+':'−'}₺${f(Math.abs(m))}</dd>`).join('')}<dt class=\"tot\">Toplam</dt><dd class=\"tot\">−₺${f(OY.hafta)}</dd></dl>`+\n"
  "   (OY.banka?`<b class=\"t\">Banka · ay sonu (${OY.bankaGun} gün sonra)</b><dl>${api.bankaKalemleri().map(([n,m])=>`<dt>${n}</dt><dd class=\"${m<0?'up':'dn'}\">${m<0?'+':'−'}₺${f(Math.abs(m))}</dd>`).join('')}</dl>`:'')+")
R("  takvimPop(){const ay=AYAR.ayGun-((S.gun-1)%AYAR.ayGun);","  takvimPop(){const ay=api.odemeY().gun;")
R("<dt>Ay sonu ödemesi</dt><dd>${ay} gün sonra · ₺${f(api.ayToplam())}</dd>","<dt>Sıradaki ödeme</dt><dd>${api.odemeY().gun} gün sonra · ₺${f(api.ayToplam())}</dd>")
# panel
R("ay=C.ayToplam(),kalanGun=A.ayGun-((S.gun-1)%A.ayGun);","ay=C.ayToplam(),kalanGun=C.odemeY().gun;")
R("r.push(['dn',`Ay sonu ödemesine ₺${C.f(ay-S.kasa)} eksik (${kalanGun} gün)`,null]);","r.push(['dn',`Ödeme gününe ₺${C.f(ay-S.kasa)} eksik (${kalanGun} gün)`,null]);")
R("· ay sonu ödemesi ${tl(C.ayToplam())}</div>","· sıradaki ödeme ${tl(C.ayToplam())} (${C.odemeY().gun} gün)</div>")
R("kasadan ay sonunda çıkar.","kasadan her 7 günde bir çıkar (banka taksitleri ay sonunda).")
R("<span class=\"mut\">Bu ay faturası</span>","<span class=\"mut\">Bu hafta faturası</span>",2)
R("Maaşlar %10 artıyor (ay sonu maaş kalemleri).","Maaşlar %10 artıyor (haftalık maaş kalemleri).")

# muhasebe kartı
R(" function hedefListe(H){",
  r""" function muhKart(){const OY=api.odemeY(),hk=api.haftaKalemler(),PER=/maaş|Maaş|ekib|ekip|operatör|vardiya|temsilci|ofis|Ofis/;
  const per=hk.filter(x=>PER.test(x[0])&&!/faturası/.test(x[0])),dig=hk.filter(x=>!per.includes(x)),pt=per.reduce((a,x)=>a+x[1],0),r=n=>'₺'+f(n);
  const sat=x=>`<dt>${x[0]}</dt><dd class="${x[1]<0?'up':''}">${x[1]<0?'+':'−'}${r(Math.abs(x[1]))}</dd>`;
  return`<h3>Muhasebe · haftalık ödeme</h3><dl><dt>Ödeme günü</dt><dd>${OY.haftaGun} gün sonra (Gün ${S.gun+OY.haftaGun})</dd><dt>Ödenecek</dt><dd class="dn"><b>−${r(OY.hafta)}</b></dd><dt>Kasa</dt><dd class="${S.kasa<0?'dn':''}">${S.kasa<0?'−':''}${r(Math.abs(S.kasa))}</dd>${S.kasa<OY.top?`<dt>Eksik</dt><dd class="dn">${r(OY.top-S.kasa)}</dd>`:''}</dl>
  <p class="muhB">Personel yükü <b>−${r(pt)}</b></p><dl class="muhP">${per.map(sat).join('')}<dt class="alt">→ net maaşlar (%58)</dt><dd class="alt">${r(pt*.58)}</dd><dt class="alt">→ SGK primleri, işçi + işveren (%31)</dt><dd class="alt">${r(pt*.31)}</dd><dt class="alt">→ gelir vergisi ve damga vergisi (%11)</dt><dd class="alt">${r(pt*.11)}</dd></dl>
  <p class="muhB">Kira, depo, bakım ve faturalar <b>−${r(dig.reduce((a,x)=>a+x[1],0))}</b></p><dl class="muhP">${dig.map(sat).join('')}</dl>
  ${OY.banka?`<p class="muhB">Banka · ay sonu, ${OY.bankaGun} gün sonra <b>−${r(OY.banka)}</b></p><dl class="muhP">${api.bankaKalemleri().map(sat).join('')}</dl>`:''}
  <p class="hint">Maaş, SGK, kira ve faturalar her 7 günde bir ödenir; tutar aylığın 7/30'u, elektrik ve su o haftanın gerçek tüketimi. Kredi taksitleri ve faiz ay sonunda.</p>`}
 function hedefListe(H){""")

# ---------- ihale masası ----------
R("const pool=SEHIR.filter(x=>x.acik&&!S.siparisler.some(o=>o.k===x.k));","const pool=SEHIR.filter(x=>x.acik&&!S.siparisler.some(o=>o.k===x.k)&&!(S.ihale&&S.ihale.k===x.k));")
R("if(dm<=0)return;S.sonT=t;","if(dm<=0)return;S.sonT=t;ihaleIsle(t);")
R(" function hedefListe(H){",
  r""" function ihaleSans(i){const I=AYAR.ihale,X=I.secenek[i],rk=Math.max(0,...Object.values(RD()).map(r=>r.guc||1))-1;return Math.max(.05,Math.min(.9,X.sans+(itb()-50)*I.itibarC-rk*I.rakipC))}
 function ihaleIsle(t){const I=AYAR.ihale;let x=S.ihale;
  if(!x){if((S.teslimSayisi||0)<I.acilis)return;if(!S.ihaleT){S.ihaleT=t+60;return}if(t<S.ihaleT)return;const h=(t%1440)/60;if(h<I.saat[0]||h>=I.saat[1]){S.ihaleT=t+30;return}
   const pool=SEHIR.filter(c=>c.acik&&c.k!=='tek'&&!S.siparisler.some(o=>o.k===c.k));if(!pool.length){S.ihaleT=t+60;return}const c=pool[Math.floor(Math.random()*pool.length)],adet=I.adetler[Math.floor(Math.random()*I.adetler.length)];
   const kim=['Belediye fen işleri','Karayolları bölge müdürlüğü','TOKİ şantiyesi','Organize sanayi','Hastane inşaatı','Okul yapım birliği','Zincir market deposu','Mobilya kooperatifi'][Math.floor(Math.random()*8)];
   x=S.ihale={id:(S.ihaleN=(S.ihaleN||0)+1),k:c.k,n:c.n,kim,adet,birim:Math.round(c.fiyat*fiyatC()*I.prim*(1+(itb()-50)/500)/10)*10,t0:t,son:t+I.karar,gun:Math.ceil(adet/I.gunPalet)+I.ekGun,durum:'acik',sec:-1};
   msg(`İhale açıldı: ${kim}, ${c.n} · ${adet} palet kereste · teklif için ${I.karar} dk`);duy('ihale',x);kaydet();return}
  if(x.durum==='acik'&&t>=x.son){S.ihale=null;S.ihaleT=t+I.aralik[0]+Math.random()*(I.aralik[1]-I.aralik[0]);msg(`${x.n} ihalesine teklif vermedin, kapandı`);duy('ihaleSon',{x,ok:0,gec:1});return}
  if(x.durum==='teklif'&&t>=x.sonucT){const ok=Math.random()<x.sans;S.ihale=null;S.ihaleT=t+I.aralik[0]+Math.random()*(I.aralik[1]-I.aralik[0]);
   if(!ok){const r=AYAR.rakipler[Math.floor(Math.random()*AYAR.rakipler.length)];msg(`${x.n} ihalesini ${Math.random()<.5?r.ad:'başka bir firma'} kazandı. Dosya bedeli gitti.`);duy('ihaleSon',{x,ok:0});kaydet();return}
   const fy=Math.round(x.birim*I.secenek[x.sec].c/10)*10,tem=Math.round(fy*x.adet*I.teminat);
   if(S.kasa<tem){itibarDeg(-2,'ihale teminatı yatırılamadı');msg(`${x.n} ihalesini kazandın ama ₺${f(tem)} teminatı yatıramadın: ihale iptal, itibar −2`);duy('ihaleSon',{x,ok:0,tem:1});kaydet();return}
   hareket(`${x.kim} ihalesi kesin teminatı (%${Math.round(I.teminat*100)})`,-tem,'ihale');
   if(S.siparisler.some(o=>o.k===x.k))S.siparisler=S.siparisler.filter(o=>o.k!==x.k||o.alindi);
   const o={id:S.sid++,k:x.k,n:x.n,adet:x.adet,top:x.adet,fiyat:fy,son:T()+x.gun*1440,birikim:0,teslim:0,ihale:{kim:x.kim,teminat:tem}};S.siparisler.push(o);
   msg(`İhale kazanıldı: ${x.kim}, ${x.n} · ${x.adet} palet × ₺${f(fy)} · ${x.gun} gün süre · teminat ₺${f(tem)} sipariş bitince geri`);duy('ihaleSon',{x,ok:1,o});emit('siparis',o);kaydet();ciz()}}
 function hedefListe(H){""")
R("function odemeAl(o,oran,baslik){const tl=Math.round(o.birikim*oran);if(tl<=0)return;",
  "function odemeAl(o,oran,baslik){if(o.ihale&&o.ihale.teminat&&!o.ihale.bitti){o.ihale.bitti=1;if(oran>=1)hareket(`${o.ihale.kim} teminatı geri alındı`,o.ihale.teminat,'ihale');else{msg(`${o.n} ihalesi yarım kaldı: ₺${f(o.ihale.teminat)} teminat yandı`);S.gecmis.unshift({gun:S.gun,t:`${o.ihale.kim} teminatı yandı`,m:0,kat:'ihale'})}}const tl=Math.round(o.birikim*oran);if(tl<=0)return;")
R("else if(o.alindi){msg(`${o.n} siparişi zamanında karşılanmadı, iptal oldu`);",
  "else if(o.alindi||o.ihale){if(o.ihale&&o.ihale.teminat)msg(`${o.n} ihalesi teslim edilmedi: ₺${f(o.ihale.teminat)} teminat yandı`);msg(`${o.n} siparişi zamanında karşılanmadı, iptal oldu`);")
R("  muhKart:()=>muhKart(),\n",
  "  muhKart:()=>muhKart(),\n"
  "  ihale(){const x=S.ihale;if(!x)return null;return Object.assign({},x,{sec_:AYAR.ihale.secenek.map((X,i)=>({ad:X.ad,fiyat:Math.round(x.birim*X.c/10)*10,sans:ihaleSans(i)})),dosya:AYAR.ihale.dosya,teminat:AYAR.ihale.teminat,kalan:x.durum==='acik'?x.son-T():x.sonucT-T()})},\n"
  "  ihaleTeklif(i){const x=S.ihale,I=AYAR.ihale;if(!x||x.durum!=='acik'||!I.secenek[i])return false;if(!api.harca(I.dosya,`${x.kim} ihale dosyası`,'ihale'))return false;x.durum='teklif';x.sec=i;x.sans=ihaleSans(i);x.sonucT=T()+I.sonuc;msg(`Teklif verildi: ${x.n} · palet ₺${f(Math.round(x.birim*I.secenek[i].c/10)*10)} · sonuç ${I.sonuc} dk sonra`);kaydet();return true},\n"
  "  ihaleGec(){const x=S.ihale;if(!x||x.durum!=='acik')return false;x.son=T();return true},\n")
R("KAT:{dovizAl:'Dolar alım ve satımı',","KAT:{ihale:'İhale dosyası ve teminatı',dovizAl:'Dolar alım ve satımı',")
R("const KRENK={yol:'#f2a65a',","const KRENK={ihale:'#f5c26b',yol:'#f2a65a',")
# ses bağlamı v50'ye açılır (iPhone kilidi), harita konteynerleri renkli, arayüz katmanı
R("window.oyunSes=cal;","window.oyunSes=cal;window.__oyunAC=acx;")
R("const cols=[0xfafafa,0xe3e5e6,RED,0xc9ced2];","const cols=[0x2a6df4,0xf29d12,0x13a36b,0xe3e5e6,0x7b4fd6,0xfafafa];")
R("const cols=[0xfafafa,0xe3e5e6,0xc9ced2,RED];for(let i=0;i<5;i++)for(let k=0;k<2;k++)bx(.24,.16,.4,M(cols[(i+k)%4])","const cols=[0x2a6df4,0xf29d12,0x13a36b,0x7b4fd6];for(let i=0;i<5;i++)for(let k=0;k<2;k++)bx(.24,.16,.4,M(cols[(i+k)%4])")
js=open(d+'v50_notlar.js',encoding='utf-8').read()
R("</body>","<script>\n"+js+"\n</script>\n</body>")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch50 tamam')
