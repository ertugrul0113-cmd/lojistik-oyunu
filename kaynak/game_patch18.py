# v1.8 Duyurulan olaylar: tasarım notlarındaki yol olayları ve fabrika, depo, müşteri, piyasa olayları.
# Hepsi önceden duyurulur (haber bandı, bildirim, takvim, Yönetim > Olaylar), etkisi kartta sayıyla yazar.
# Etkiler tek yerde uygulanır: olayUygula() AYAR değerlerini (mazot, tomruk, maaş, yükleme, bant fiyatı, sipariş aralığı,
# depo) temel değerlerden yeniden hesaplar; yol süreleri teklif() içinde yolC() ile çarpılır.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

OLAY=r"""
 // ---------- v1.8 olaylar ----------
 const OB={ag:JSON.parse(JSON.stringify(AYAR.ayGiderleri)),sofor:AYAR.soforMaas,rampa:AYAR.rampaMaas,vard:AYAR.vardiyaDuzen.map(v=>v.maas),bant:AYAR.bantSv.map(x=>[x.maas||0,x.fiyat||0]),mesai:AYAR.mesai.gunluk,
  mazot:AYAR.mazotFiyat,tomruk:AYAR.tomrukTon,yukleme:AYAR.yuklemePalet,aralik:AYAR.siparisAralik,depo:AYAR.depoKap,rakip:AYAR.rakipOlasilik};
 const DOGU=['erz','agr','van','hak','ard'],BUYUK=['ist','ank','izm','bur'];
 const gb=D=>({ay:takvimAy(D),g:((D-1)%AYAR.ayGun)+1,hg:(D-1)%7});
 const HG=['Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi','Pazar'];
 const oT=()=>T(),olayL=()=>(S.olaylar=S.olaylar||[]);
 const aktif=(k,t)=>{t=t??oT();return olayL().find(o=>o.k===k&&t>=o.bas&&t<o.bit)};
 const yakin=k=>olayL().find(o=>o.k===k&&!o.bitti);
 const sN=k=>(SEHIR.find(c=>c.k===k)||{n:k}).n;
 const yuzde=c=>`%${Math.round(Math.abs(c-1)*100)}`;
 const gunYaz=dk=>dk>=1440?`${Math.round(dk/1440)} gün`:sure(dk);
 const kisVar=()=>S.al&&S.al.kis&&ZG().d-S.al.kis<150, frigoVar=()=>S.al&&S.al.frigo&&ZG().d-S.al.frigo<120;
 const frigoYasak=()=>[6,7,8].includes(takvimAy())&&S.araclar.some(a=>a.dorse==='frigo')&&!frigoVar();
 const fiyatC=()=>(S.fiyatC||1)*(aktif('konut')?1.05:1);
 // yol süresi çarpanı: kalkış anındaki olaylar
 function yolC(k,t){t=t??oT();const h=(t%1440)/60,D=Math.floor(t/1440)+1,r=[];let c=(S.yolKisa&&S.yolKisa[k])||1;if(c!==1)r.push([`yeni otoyol · ${yuzde(c)} kısa`,c]);
  const ek=(o,ad,x)=>{if(o){c*=x;r.push([`${ad} · ${yuzde(x)} ${x>1?'yavaş':'hızlı'}`,x])}};
  if(BUYUK.includes(k))ek(aktif('bayramTrafik',t),'Bayram trafiği',1.3);
  ek(aktif('bosYol',t),'Bayramda boş yollar',.85);
  if(DOGU.includes(k))ek(aktif('kar',t),kisVar()?'Kar (kış lastiği var)':'Kar (kış lastiği yok)',kisVar()?1.2:1.4);
  if(['zon','tra','ank'].includes(k)&&h>=5&&h<10)ek(aktif('sis',t),'Sis (05–10 arası kalkış)',1.25);
  if(['izm','mug','ant'].includes(k)&&gb(D).hg>=5)ek(aktif('tatil',t),'Hafta sonu tatil trafiği',1.2);
  if(k==='izm')ek(aktif('firtina',t),'Fırtına, köprüde hız sınırı',1.3);
  {const o=aktif('geceBakim',t);if(o&&o.p.k===k&&(h>=22||h<6))ek(o,'Gece yol bakımı (22–06 arası kalkış)',1.2)}
  {const o=aktif('yolCalisma',t);if(o&&o.p.k===k)ek(o,'Yol çalışması',1.25)}
  if(['kon','ada'].includes(k))ek(aktif('hasat',t),'Hasat, yolda traktör',1.1);
  return{c,r}}
 function uretimC(h,t){let c=S.bantBonus||1;
  if(aktif('sicak',t)&&!(S.al&&S.al.vantilator)&&h>=13&&h<16)c*=.9;
  {const o=aktif('bayramIzin',t);if(o&&o.sec!=='isci')c*=.7}
  {const o=aktif('usta',t);if(o&&o.sec==='evet'&&h>=8&&h<12)c=0}
  {const o=aktif('stajyer',t);if(o&&o.sec==='evet')c*=1.04}
  return c}
 // AYAR'ı temel değerlerden yeniden kur (kayıt yüklenince, olay başlayınca ve bitince)
 function olayUygula(){if(!S)return;const mc=S.maasC||1,t=oT();
  AYAR.ayGiderleri=OB.ag.map(x=>x[2]==='maas'?[x[0],Math.round(x[1]*mc),x[2]]:[...x]);
  {const o=aktif('stajyer');if(o&&o.sec==='evet')AYAR.ayGiderleri.push(['Stajyerler (2 kişi)',10000,'maas'])}
  if(S.sigortaEk)AYAR.ayGiderleri.push(['Yangın sigortası ek primi (söndürme sistemi yok)',S.sigortaEk,'ofis']);
  AYAR.soforMaas=Math.round(OB.sofor*mc);AYAR.rampaMaas=Math.round(OB.rampa*mc);AYAR.mesai.gunluk=Math.round(OB.mesai*mc);
  AYAR.vardiyaDuzen.forEach((v,i)=>v.maas=Math.round(OB.vard[i]*mc));
  const fuar=aktif('fuar');AYAR.bantSv.forEach((x,i)=>{if(OB.bant[i][0])x.maas=Math.round(OB.bant[i][0]*mc);if(OB.bant[i][1])x.fiyat=Math.round(OB.bant[i][1]*(fuar?.85:1))});
  AYAR.mazotFiyat=+(OB.mazot*(S.mazotC||1)).toFixed(2);
  AYAR.tomrukTon=Math.round(OB.tomruk*(aktif('orman')?1.2:1)*(S.tomrukC||1));
  {let y=OB.yukleme;if(aktif('sayim'))y*=2;if(S.forkliftBit>t)y*=.7;AYAR.yuklemePalet=y}
  AYAR.siparisAralik=Math.round(OB.aralik*(aktif('konut')?.75:1));
  AYAR.depoKap=OB.depo+(S.komsuBit>t?40:0);
  AYAR.rakipOlasilik=OB.rakip*(aktif('rakipZor')?.5:1)}
 // olay tanımları: ad, tür, açıklama; seçenekli olanlarda secenek ve sec()
 const OLAYLAR={
  bayramTrafik:{ad:'Bayram trafiği',tur:'Yol',m:o=>`Bayramdan önce 2 gün İstanbul, Ankara, İzmir ve Bursa seferleri %30 yavaş. Erken gönder.`},
  bosYol:{ad:'Bayramda boş yollar',tur:'Yol',m:o=>`Bayramın 2. ve 3. günü bütün seferler %15 hızlı.`},
  kar:{ad:'Doğu Anadolu\'da kar',tur:'Yol',m:o=>`Erzurum, Ağrı, Van, Hakkari ve Ardahan seferleri ${kisVar()?'%20 (kış lastiği var)':'%40 (kış lastiği yok, %20\'ye iner)'} yavaş.`},
  sis:{ad:'Sis',tur:'Yol',m:o=>`Zonguldak, Trabzon ve Ankara'ya sabah 05–10 arası çıkan sefer %25 yavaş. Öğleden sonra göndermek çözüm.`},
  tatil:{ad:'Tatil trafiği',tur:'Yol',m:o=>`Temmuz-ağustos hafta sonları İzmir, Muğla ve Antalya seferleri %20 yavaş. Hafta içi gönder.`},
  firtina:{ad:'Fırtına ve yan rüzgâr',tur:'Yol',m:o=>`Çanakkale Köprüsü'nde tırlara hız sınırı: İzmir seferleri %30 yavaş.`},
  geceBakim:{ad:'Gece yol bakımı',tur:'Yol',m:o=>`${sN(o.p.k)} yolunda 22–06 arası kalkan sefer %20 yavaş. Gündüz gönder.`},
  yolCalisma:{ad:'Yol çalışması',tur:'Yol',m:o=>`${sN(o.p.k)} yolunda bir hafta çalışma var: seferler %25 yavaş.`},
  hasat:{ad:'Hasat dönemi',tur:'Yol',m:o=>`Konya ve Adana yollarında traktörler: %10 yavaş. Dönüş yükü ilanları 2 kat sık.`},
  otoyol:{ad:'Yeni otoyol açılışı',tur:'Yol',m:o=>`${sN(o.p.k)} yolu açılışla kalıcı olarak %10 kısalıyor.`},
  mazotZam:{ad:'Akaryakıt fiyatı',tur:'Piyasa',m:o=>o.basladi?`Mazot ${o.p.z>0?'zammı':'indirimi'} geldi: %${Math.abs(o.p.z)}.`:`Mazota %${Math.abs(o.p.z)} ${o.p.z>0?'zam':'indirim'} geliyor (₺${String(AYAR.mazotFiyat).replace('.',',')} → ₺${String(+(AYAR.mazotFiyat*(1+o.p.z/100)).toFixed(2)).replace('.',',')} /L). ${o.p.z>0?'Zamdan önce yola çıkan ve tankı dolduran eski fiyattan alır.':'Tankı doldurmak için indirimi beklemek kârlı.'}`},
  kisHazir:{ad:'Kış hazırlığı',tur:'Hazırlık',m:o=>kisVar()?'Kış lastiği ve zincir alındı: karda Doğu seferleri %20 yavaş.':`Kış lastiği ve zincir ₺45.000. Alınmazsa Doğu Anadolu karında seferler %40, alınırsa %20 yavaş.`,al:'kis'},
  frigoYaz:{ad:'Frigorifik yaz kontrolü',tur:'Hazırlık',m:o=>frigoVar()?'Soğutma kontrolü yapıldı.':`Haziran-ağustos: soğutma kontrolü yaptırılmazsa frigorifik araç gıda dönüş yükü alamaz. Araç başı ₺12.000.`,al:'frigo'},
  sicak:{ad:'Yaz sıcağı',tur:'Fabrika',m:o=>S.al&&S.al.vantilator?'Soğutma kurulu: sıcak üretimi etkilemiyor.':`Temmuz-ağustos 13–16 arası bant %10 yavaş. Vantilatör ve soğutma ₺60.000, bir kez alınır.`,al:'vantilator'},
  bayramIzin:{ad:'Bayram izinleri',tur:'Fabrika',m:o=>o.sec==='isci'?'Geçici işçi tutuldu: bant bayramda normal hızda.':o.sec==='izin'?'İzin verildi: bayramda bant %30 yavaş.':'Bant ekibi bayram izni istiyor. İzin verirsen 3 gün bant %30 yavaş; geçici işçi tutarsan ₺24.000, hız aynı.',
   secenek:[['izin','İzin ver'],['isci','Geçici işçi tut · ₺24.000']],sec:(o,k)=>k==='isci'?api.harca(24000,'Bayram için geçici işçi','maas'):true},
  fuar:{ad:'Makine fuarı',tur:'Fabrika',m:o=>`Fuar haftası bant seviyesi yükseltmesi %15 indirimli.`},
  usta:{ad:'Ustanın önerisi',tur:'Fabrika',m:o=>o.sec==='evet'?'Kabul edildi: bant o gün 08–12 arası duracak, sonra kalıcı %5 hızlı.':o.sec==='hayir'?'Öneri reddedildi.':'Usta bant ayarı öneriyor: bant bir sabah (08–12) durur, sonra kalıcı olarak %5 hızlı çalışır.',
   secenek:[['evet','Kabul et'],['hayir','Gerek yok']]},
  stajyer:{ad:'Meslek lisesi stajyerleri',tur:'Fabrika',m:o=>o.sec==='evet'?'Stajyerler çalışıyor: bant %4 hızlı, ayda ₺10.000.':'Yazın 2 stajyer alınabilir: 2 ay boyunca ayda ₺10.000, bant %4 hızlı.',
   secenek:[['evet','Stajyer al · ayda ₺10.000'],['hayir','Gerek yok']]},
  sayim:{ad:'Yıl sonu sayımı',tur:'Depo',m:o=>`Sayım günü depo yarım hızda: tıra yükleme 2 kat uzun sürer. Sevkiyatı önceden yap.`},
  itfaiye:{ad:'İtfaiye denetimi',tur:'Depo',m:o=>S.al&&S.al.yangin?'Yangın söndürme sistemi kurulu: denetimden geçer.':`Denetime kadar yangın söndürme sistemi kurulmazsa ceza yok, ama sigorta primi ayda ₺6.000 artar. Sistem ₺85.000.`,al:'yangin'},
  forklift:{ad:'Forklift kiralama kampanyası',tur:'Depo',m:o=>o.sec==='evet'?'Ek forklift kiralandı: 30 gün yükleme %30 hızlı.':'Yoğun sezon öncesi ek forklift 30 günlüğüne ₺15.000: tıra yükleme %30 hızlı.',
   secenek:[['evet','Kirala · ₺15.000'],['hayir','Gerek yok']],sec:(o,k)=>{if(k!=='evet')return true;if(!api.harca(15000,'Ek forklift (30 gün kampanya)','yatirim'))return false;S.forkliftBit=oT()+30*1440;return true}},
  komsu:{ad:'Komşu depo boş',tur:'Depo',m:o=>o.sec==='evet'?'Komşu depo kiralandı: 30 gün +40 palet yer.':'Depo %90 dolu. Yandaki depo 30 günlüğüne ₺25.000: +40 palet yer (60 → 100).',
   secenek:[['evet','Kirala · ₺25.000'],['hayir','Gerek yok']],sec:(o,k)=>{if(k!=='evet')return true;if(!api.harca(25000,'Komşu depo (30 gün)','kira'))return false;S.komsuBit=oT()+30*1440;return true}},
  acil:{ad:'Acil sipariş',tur:'Müşteri',m:o=>`${sN(o.p.k)} yarın için ${o.p.adet} palet istiyor, fiyat %50 fazla (palet ₺${f(o.p.fiyat)}). 1 gün içinde teslim; karar için ${sure(60)}.`,
   secenek:[['evet','Siparişi al'],['hayir','Alma']],sec:(o,k)=>{if(k!=='evet')return true;if(S.siparisler.some(x=>x.k===o.p.k)){msg('O şehrin açık siparişi var');return false}const x=yeniSiparis(o.p.k);if(!x)return false;x.adet=x.top=o.p.adet;x.fiyat=o.p.fiyat;x.son=oT()+1440;x.acil=1;msg(`Acil sipariş alındı: ${x.n} · ${x.adet} palet · 1 gün`);return true}},
  magaza:{ad:'Yeni mağaza açılışı',tur:'Müşteri',m:o=>`${sN(o.p.k)}'da büyük mobilya mağazası açılıyor: 10 gün boyunca oradan sipariş daha sık ve %20 büyük.`},
  toplu:{ad:'Toplu alım teklifi',tur:'Müşteri',m:o=>o.sec==='evet'?`Sözleşme imzalandı: ${sN(o.p.k)} 90 gün, her 10 günde 10 palet, %8 indirimli.`:`${sN(o.p.k)}'daki büyük müşteri %8 indirim karşılığında 90 günlük sözleşme öneriyor: her 10 günde 10 palet sipariş garanti.`,
   secenek:[['evet','Sözleşmeyi imzala'],['hayir','Reddet']],sec:(o,k)=>{if(k==='evet'){S.sozlesme=(S.sozlesme||[]).filter(x=>x.bit>oT());S.sozlesme.push({k:o.p.k,bit:oT()+90*1440,son:0})}return true}},
  ziyaret:{ad:'Müşteri ziyareti',tur:'Müşteri',m:o=>`${sN(o.p.k)} müşterisi tesisi ziyaret edecek. O gün son 7 günde geç teslim yoksa ve depo %90'ın altındaysa itibar +3.`},
  vade:{ad:'Vade uzatma isteği',tur:'Müşteri',m:o=>o.sec==='evet'?'Kabul edildi: ödeme 15 gün sonra, itibar +2.':`${sN(o.p.k)} siparişinin ödemesini 15 gün sonra yapmak istiyor. Kabul edersen itibar +2 ama para 15 gün geç gelir.`,
   secenek:[['evet','Kabul et · itibar +2'],['hayir','Reddet']],sec:(o,k)=>{if(k!=='evet')return true;const x=S.siparisler.find(z=>z.id===o.p.sip);if(!x){msg('Sipariş artık yok');return false}x.cek={vade:15,risk:0,uzatma:1};itibarDeg(2,'vade uzatma kabul');return true}},
  telafi:{ad:'Gecikme telafisi',tur:'Müşteri',m:o=>o.sec==='evet'?'Telafi verildi: itibar kaybı yarıya indi.':`${sN(o.p.k)} geç teslim için ₺${f(o.p.tutar)} telafi istiyor. Verirsen itibar kaybının yarısı geri gelir (+2).`,
   secenek:[['evet','Telafi ver · ₺'+'{t}'],['hayir','Verme']],sec:(o,k)=>{if(k!=='evet')return true;if(!api.harca(o.p.tutar,`${sN(o.p.k)} geç teslim telafisi`,'satis'))return false;itibarDeg(2,'gecikme telafisi');return true}},
  asgari:{ad:'Asgari ücret zammı',tur:'Piyasa',m:o=>`Maaşlar %10 artıyor (ay sonu maaş kalemleri). Aynı gün piyasa kereste fiyatları %8 artar.`},
  orman:{ad:'Orman yangını sezonu',tur:'Piyasa',m:o=>`Ağustosta Muğla ve Antalya'dan tomruk kesimi durur: yerli tomruk %20 pahalı. Temmuzda stok yap.`},
  konut:{ad:'Konut kampanyası',tur:'Piyasa',m:o=>`Devlet konut kampanyası: 60 gün sipariş daha sık gelir (%25) ve kereste %5 pahalı satılır.`},
  rakipZor:{ad:'Rakip zor durumda',tur:'Piyasa',m:o=>o.sec==='al'?`${o.p.ad} küçülüyor: teklifleri yarıya indi. İkinci el tırı alındı.`:`${o.p.ad} küçülüyor: 60 gün siparişlere yarı yarıya az teklif verir. İkinci el tenteli tırını ₺${f(o.p.fiyat)}'ye (%30 ucuz) satıyor.`,
   secenek:[['al','Tırı al · ₺'+'{t}'],['hayir','Gerek yok']],sec:(o,k)=>{if(k!=='al')return true;if(!api.harca(o.p.fiyat,`${o.p.ad} ikinci el tırı`,'yatirim'))return false;const id=Math.max(0,...S.araclar.map(a=>a.id))+1;S.araclar.push({id,ad:'Tır '+id+' (2. el)',tur:'mazotlu tır',kiralik:false,kap:20,gunluk:0,sofor:SOFOR[id%SOFOR.length],depoL:600,cekici:'std',dorse:'tente'});S.alinan=(S.alinan||0)+1;emit('filo');return true}},
  kur:{ad:'Kur avantajı',tur:'Piyasa',m:o=>`Euro son 5 günde %${o.p.d} yükseldi: yurt dışı müşteri ek ihracat siparişi verdi.`}
 };
 const OLAY_PLAN=[ // takvim olayları: D = başlayacağı gün; lead = kaç gün önce duyurulur
  {k:'bayramTrafik',lead:3,sure:2,gun:g=>(g.ay===4&&g.g===8)||(g.ay===6&&g.g===15)},
  {k:'bosYol',lead:3,sure:2,gun:g=>(g.ay===4&&g.g===11)||(g.ay===6&&g.g===18)},
  {k:'bayramIzin',lead:7,sure:3,gun:g=>(g.ay===4&&g.g===10)||(g.ay===6&&g.g===17)},
  {k:'kisHazir',lead:0,sure:30,gun:g=>g.ay===11&&g.g===1},
  {k:'tatil',lead:3,sure:60,gun:g=>g.ay===7&&g.g===1},
  {k:'hasat',lead:3,sure:60,gun:g=>g.ay===6&&g.g===1},
  {k:'frigoYaz',lead:3,sure:90,gun:g=>g.ay===6&&g.g===1,kosul:()=>S.araclar.some(a=>a.dorse==='frigo')},
  {k:'sicak',lead:25,sure:60,gun:g=>g.ay===7&&g.g===1},
  {k:'fuar',lead:10,sure:5,gun:g=>g.ay===10&&g.g===5},
  {k:'stajyer',lead:3,sure:60,gun:g=>g.ay===6&&g.g===10},
  {k:'sayim',lead:5,sure:1,gun:g=>g.ay===12&&g.g===30},
  {k:'forklift',lead:0,sure:5,gun:g=>g.ay===4&&g.g===1},
  {k:'asgari',lead:30,sure:0,gun:g=>(g.ay===1||g.ay===7)&&g.g===1},
  {k:'orman',lead:30,sure:30,gun:g=>g.ay===8&&g.g===1},
  // rastgele olaylar: sans = günlük ihtimal
  {k:'kar',lead:2,sure:3,sans:.15,ay:[12,1,2]},
  {k:'sis',lead:1,sure:2,sans:.1,ay:[11,12,1,2]},
  {k:'firtina',lead:1,sure:2,sans:.06,ay:[12,1,2,3]},
  {k:'geceBakim',lead:2,sure:7,sans:.03,p:()=>({k:['ist','ank','izm'][Math.floor(Math.random()*3)]})},
  {k:'yolCalisma',lead:2,sure:7,sans:.05,p:()=>{const L=SEHIR.filter(c=>c.acik&&c.k!=='tek');return L.length?{k:L[Math.floor(Math.random()*L.length)].k}:null}},
  {k:'otoyol',lead:20,sure:0,sans:.006,min:60,ara:300,p:()=>{const L=SEHIR.filter(c=>c.acik&&c.k!=='tek'&&!(S.yolKisa&&S.yolKisa[c.k]));return L.length?{k:L[Math.floor(Math.random()*L.length)].k}:null}},
  {k:'mazotZam',lead:1,sure:0,sans:.045,ara:35,p:()=>({z:Math.random()<.25?-[2,3][Math.floor(Math.random()*2)]:[2,3,4][Math.floor(Math.random()*3)]})},
  {k:'usta',lead:1,sure:1,sans:.02,min:10,ara:40,kosul:()=>(S.ustaSay||0)<2},
  {k:'itfaiye',lead:20,sure:0,sans:.012,min:30,ara:300,kosul:()=>!(S.al&&S.al.yangin)},
  {k:'magaza',lead:3,sure:10,sans:.05,ara:15,p:()=>{const L=SEHIR.filter(c=>c.acik&&c.k!=='tek');return L.length?{k:L[Math.floor(Math.random()*L.length)].k}:null}},
  {k:'ziyaret',lead:3,sure:1,sans:.04,ara:12,p:()=>{const L=SEHIR.filter(c=>c.acik&&c.k!=='tek');return L.length?{k:L[Math.floor(Math.random()*L.length)].k}:null}},
  {k:'konut',lead:5,sure:60,sans:.015,min:20,ara:120},
  {k:'rakipZor',lead:0,sure:60,sans:.006,min:60,ara:300,p:()=>{const r=AYAR.rakipler[Math.floor(Math.random()*AYAR.rakipler.length)];return{ad:r.ad,fiyat:Math.round((MK().cekici.std.fiyat+MK().dorse.tente.fiyat)*.7/1000)*1000}},son:5}];
 function olayKur(k,D,sure,p,son){const t=oT(),o={id:(S.oid=(S.oid||0)+1),k,bas:(D-1)*1440+(sure?0:8*60),bit:(D-1+sure)*1440+(sure?0:8*60),duy:t,p:p||{},sec:null};
  if(OLAYLAR[k].secenek)o.son=son?t+son:o.bas>t?o.bas:o.bit;olayL().push(o);S.olaySon=S.olaySon||{};S.olaySon[k]=ZG().d;
  const O=OLAYLAR[k],ne=o.bas>t?`${gunYaz(o.bas-t)} sonra`:'şimdi';msg(`${O.ad} · ${ne}: ${O.m(o)}`);emit('olay',o);return o}
 // anlık teklifler (duyuru gerekmez, karar süresi var)
 function olayTeklif(k,p,dk,sure){const t=oT(),D=ZG().d;const o={id:(S.oid=(S.oid||0)+1),k,bas:t,bit:t+(sure||dk),duy:t,son:t+dk,p:p||{},sec:null};olayL().push(o);S.olaySon=S.olaySon||{};S.olaySon[k]=D;msg(`${OLAYLAR[k].ad}: ${OLAYLAR[k].m(o)}`);emit('olay',o);return o}
 function olayGun(dayN){const L=olayL();
  for(const P of OLAY_PLAN){if(yakin(P.k))continue;const son=(S.olaySon||{})[P.k];if(P.ara&&son&&dayN-son<P.ara)continue;if(P.min&&dayN<P.min)continue;if(P.kosul&&!P.kosul())continue;
   let D=null;if(P.gun){const x=dayN+P.lead;if(P.gun(gb(x)))D=x}else if(P.ay?P.ay.includes(takvimAy(dayN+P.lead)):true){if(Math.random()<P.sans)D=dayN+P.lead}
   if(D===null)continue;const p=P.p?P.p():{};if(p===null)continue;olayKur(P.k,D,P.sure,p,P.son?P.son*1440:0)}
  // durumdan doğan teklifler
  const t=oT();
  if(!yakin('komsu')&&!(S.komsuBit>t)&&S.depo>=AYAR.depoKap*.9&&!((S.olaySon||{}).komsu>dayN-20))olayTeklif('komsu',{},2*1440);
  if(!yakin('toplu')&&(S.teslimSayisi||0)>=10&&!(S.sozlesme||[]).some(x=>x.bit>t)&&Math.random()<.03){const L=SEHIR.filter(c=>c.acik&&c.k!=='tek');if(L.length)olayTeklif('toplu',{k:L[Math.floor(Math.random()*L.length)].k},1440)}
  if(!yakin('vade')&&Math.random()<.06){const L=S.siparisler.filter(o=>!o.ihr&&!o.cek&&!o.acil);if(L.length){const x=L[Math.floor(Math.random()*L.length)];olayTeklif('vade',{k:x.k,sip:x.id},720)}}
  if(!yakin('kur')&&ihracatAcik()&&(S.kurGec||[]).length>=6){const g=S.kurGec,dd=(g[g.length-1]/g[g.length-6]-1)*100;if(dd>=2&&!S.siparisler.some(x=>x.k==='ist')&&!((S.olaySon||{}).kur>dayN-10)){const x=yeniSiparis('ist');if(x){const Dv=AYAR.doviz;x.ihr=Dv.ulkeler[Math.floor(Math.random()*Dv.ulkeler.length)];x.kur0=kur('eur');x.fiyat=Math.round(x.fiyat*Dv.ihrPrim/10)*10;x.fiyatD=Math.round(x.fiyat/x.kur0);olayTeklif('kur',{d:dd.toFixed(1).replace('.',',')},1,1440)}}}
  S.olaylar=L.filter(o=>!(o.bitti&&t-o.bit>3*1440));olayUygula()}
 function olayTick(t){const D=ZG().d;let deg=false;
  for(const o of olayL()){const O=OLAYLAR[o.k];if(!O)continue;
   if(o.son&&o.sec===null&&t>=o.son){o.sec=o.k==='bayramIzin'?'izin':'yok';deg=true;if(o.k==='bayramIzin')msg('Bayram izinleri: karar verilmedi, izin verildi (bant %30 yavaş)')}
   if(!o.basladi&&t>=o.bas){o.basladi=1;deg=true;
    if(o.k==='mazotZam'){S.mazotC=(S.mazotC||1)*(1+o.p.z/100);msg(`Mazot ${o.p.z>0?'zammı':'indirimi'} geldi: %${Math.abs(o.p.z)}`)}
    else if(o.k==='asgari'){S.maasC=(S.maasC||1)*1.1;S.fiyatC=(S.fiyatC||1)*1.08;msg('Asgari ücret zammı: maaşlar %10, kereste fiyatları %8 arttı')}
    else if(o.k==='otoyol'){S.yolKisa=S.yolKisa||{};S.yolKisa[o.p.k]=.9;msg(`Yeni otoyol açıldı: ${sN(o.p.k)} yolu %10 kısaldı`)}
    else if(o.k==='ziyaret'){if((!S.sonGec||D-S.sonGec>=7)&&S.depo<AYAR.depoKap*.9)itibarDeg(3,'müşteri ziyareti');else msg(`${sN(o.p.k)} müşterisi ziyarette: son 7 günde geç teslim var ya da depo çok dolu, itibar artmadı`)}
    else if(o.k==='itfaiye'){if(!(S.al&&S.al.yangin)){S.sigortaEk=6000;msg('İtfaiye denetimi: söndürme sistemi yok, sigorta primi ayda ₺6.000 arttı')}else msg('İtfaiye denetiminden geçildi')}
    else if(!o.son&&o.bas>o.duy)msg(`${O.ad} başladı: ${O.m(o)}`);emit('olay',o)}
   if(!o.bitti&&t>=o.bit){o.bitti=1;deg=true;if(o.k==='usta'&&o.sec==='evet'){S.bantBonus=+((S.bantBonus||1)*1.05).toFixed(4);S.ustaSay=(S.ustaSay||0)+1;msg('Ustanın bant ayarı bitti: bant kalıcı olarak %5 hızlı')}}}
  // sözleşme siparişleri
  for(const z of (S.sozlesme||[])){if(z.bit<=t||S.siparisler.some(x=>x.k===z.k)||t-z.son<10*1440)continue;const x=yeniSiparis(z.k);if(x){z.son=t;x.adet=x.top=10;x.fiyat=Math.round(x.fiyat*.92/10)*10;x.soz=1;msg(`Sözleşme siparişi: ${x.n} · 10 palet · %8 indirimli`)}}
  if(S.forkliftBit&&S.forkliftBit<=t&&S.forkliftBit>t-5){deg=true}
  if(deg){olayUygula();emit('olay',null)}}
 function olaySatir(o,t){const O=OLAYLAR[o.k],ne=t<o.bas?`${gunYaz(o.bas-t)} sonra`:t<o.bit?`sürüyor · ${gunYaz(o.bit-t)} kaldı`:'bitti';return{O,ne}}
 function olayAl(ne){const t=oT();S.al=S.al||{};
  if(ne==='kis'){if(kisVar())return false;if(!api.harca(45000,'Kış lastiği ve zincir','bakim'))return false;S.al.kis=ZG().d}
  else if(ne==='frigo'){const n=S.araclar.filter(a=>a.dorse==='frigo').length;if(!n||frigoVar())return false;if(!api.harca(12000*n,`Frigorifik yaz kontrolü (${n} araç)`,'bakim'))return false;S.al.frigo=ZG().d}
  else if(ne==='vantilator'){if(S.al.vantilator)return false;if(!api.harca(60000,'Vantilatör ve soğutma','yatirim'))return false;S.al.vantilator=1}
  else if(ne==='yangin'){if(S.al.yangin)return false;if(!api.harca(85000,'Yangın söndürme sistemi','yatirim'))return false;S.al.yangin=1;S.sigortaEk=0}
  else return false;olayUygula();kaydet();emit('olay',null);return true}
 const OLAY_AL={kis:[45000,kisVar],frigo:[12000,frigoVar],vantilator:[60000,()=>S.al&&S.al.vantilator],yangin:[85000,()=>S.al&&S.al.yangin]};
 function olayHTML(){const t=oT(),L=olayL().filter(o=>!o.bitti).sort((a,b)=>a.bas-b.bas);
  const kart=o=>{const{O,ne}=olaySatir(o,t),bek=O.secenek&&o.sec===null&&o.son>t,A=O.al&&OLAY_AL[O.al],alindi=A&&A[1]();
   const btn=bek?`<div class="olB">${O.secenek.map(([k,ad])=>`<button class="btn${k==='hayir'||k==='izin'?' sec':''}" data-y="olay:${o.id}:${k}">${ad.replace('{t}',f(o.p.tutar||o.p.fiyat||0))}</button>`).join('')}</div><small class="olS">Karar için ${sure(o.son-t)}</small>`:A&&!alindi?`<div class="olB"><button class="btn" data-y="olayAl:${O.al}">${O.al==='frigo'?`Kontrol yaptır · ₺${f(12000*S.araclar.filter(a=>a.dorse==='frigo').length)}`:`Al · ₺${f(A[0])}`}</button></div>`:'';
   return`<div class="olK ${bek?'bek':''}"><b>${O.ad}<i>${O.tur} · ${ne}</i></b><p>${O.m(o)}</p>${btn}</div>`};
  const kal=[...(S.sozlesme||[]).filter(z=>z.bit>t).map(z=>`<div class="olK"><b>Sözleşme · ${sN(z.k)}<i>${gunYaz(z.bit-t)} kaldı</i></b><p>Her 10 günde 10 palet, %8 indirimli.</p></div>`),
   ...(S.bantBonus>1?[`<div class="olK"><b>Usta ayarı<i>kalıcı</i></b><p>Bant %${Math.round((S.bantBonus-1)*100)} hızlı.</p></div>`]:[]),
   ...(S.forkliftBit>t?[`<div class="olK"><b>Ek forklift<i>${gunYaz(S.forkliftBit-t)} kaldı</i></b><p>Tıra yükleme %30 hızlı.</p></div>`]:[]),
   ...(S.komsuBit>t?[`<div class="olK"><b>Komşu depo<i>${gunYaz(S.komsuBit-t)} kaldı</i></b><p>Depo ${AYAR.depoKap} palet. Bitince 60'a iner, fazlası bandı durdurur.</p></div>`]:[]),
   ...(S.sigortaEk?[`<div class="olK"><b>Yangın sigortası ek primi<i>ayda ₺${f(S.sigortaEk)}</i></b><p>Söndürme sistemi kurulursa kalkar.</p><div class="olB"><button class="btn" data-y="olayAl:yangin">Sistemi kur · ₺85.000</button></div></div>`]:[])];
  return`<div class="tile" style="grid-column:1/-1"><h3>Olaylar ve duyurular</h3>${L.length||kal.length?`<div class="olG">${L.map(kart).join('')}${kal.join('')}</div>`:'<p>Şu an duyurulmuş olay yok. Olaylar önceden haber bandında ve burada duyurulur.</p>'}
   <p class="olN">Mazot ${S.mazotC>1?`+%${Math.round((S.mazotC-1)*100)}`:'zamsız'} · maaşlar ${S.maasC>1?`+%${Math.round((S.maasC-1)*100)}`:'zamsız'} · kereste fiyatları ${S.fiyatC>1?`+%${Math.round((S.fiyatC-1)*100)}`:'başlangıçta'}</p></div>`}
 function olayHaber(){const t=oT();return olayL().filter(o=>!o.bitti&&o.k!=='kur').sort((a,b)=>a.bas-b.bas).slice(0,6).map(o=>{const{O,ne}=olaySatir(o,t);return[O.ad+' · '+ne,O.m(o).replace(/<[^>]+>/g,'')]})}
 function yolDurum(k){const y=yolC(k);if(y.c===1)return'';return`<dt>Yol durumu</dt><dd class="${y.c>1?'dn':'up'}">${y.r.map(x=>x[0]).join(' · ')}<small style="display:block;color:var(--mut);font-size:11px">sefer şu an kalkarsa ${y.c>1?'+':'−'}%${Math.round(Math.abs(y.c-1)*100)} süre</small></dd>`}
 if(S){bantUygula();vUygula();olayUygula()}"""
R(" if(S){bantUygula();vUygula()}", OLAY)

# yol süresi: teklif
R("return{o,a,adet,fiyat,gelir:adet*fiyat,mazot:tk_m,ev,dur:api.seferSure(km)*aracHiz(a)+ev.dur}}".replace('tk_m','ev.yolTL'),
  "return{o,a,adet,fiyat,gelir:adet*fiyat,mazot:ev.yolTL,ev,dur:api.seferSure(km)*aracHiz(a)*yolC(k).c+ev.dur}}")
R("return{o,a,adet,fiyat,gelir:adet*fiyat,mazot:api.mazot(km,a),dur:api.seferSure(km)*aracHiz(a)}},",
  "return{o,a,adet,fiyat,gelir:adet*fiyat,mazot:api.mazot(km,a),dur:api.seferSure(km)*aracHiz(a)*yolC(k).c}},")
# üretim hızı
R("S.prog+=dm*AYAR.bantPaletVardiya/(8*60)", "S.prog+=dm*AYAR.bantPaletVardiya/(8*60)*uretimC(h,t)")
# fiyat: piyasa ve konut kampanyası
R("function sehirFiyat(k){const c=SEHIR.find(x=>x.k===k);return c?c.fiyat:7000}", "function sehirFiyat(k){const c=SEHIR.find(x=>x.k===k);return Math.round((c?c.fiyat:7000)*fiyatC()/10)*10}")
R("const o={id:S.sid++,k:c.k,n:c.n,adet,top:adet,fiyat:Math.round(c.fiyat*(buyuk?", "const o={id:S.sid++,k:c.k,n:c.n,adet,top:adet,fiyat:Math.round(c.fiyat*fiyatC()*(buyuk?")
# mağaza açılışı: o şehirden sipariş daha sık ve %20 büyük
R("let c=k?SEHIR.find(x=>x.k===k):pool[Math.floor(Math.random()*pool.length)];",
  "let c=k?SEHIR.find(x=>x.k===k):pool[Math.floor(Math.random()*pool.length)];const mg=!k&&aktif('magaza');if(mg&&Math.random()<.4){const z=pool.find(x=>x.k===mg.p.k);if(z)c=z}")
R("S.siparisler.push(o);emit('siparis',o);return o}", "if(mg&&c.k===mg.p.k&&!buyuk){o.adet=o.top=Math.round(o.adet*1.2)}S.siparisler.push(o);emit('siparis',o);return o}")
# hasat: dönüş yükü ilanı 2 kat sık
R("if(t-(S.sonDonusT||0)<D.aralik||", "if(t-(S.sonDonusT||0)<D.aralik*(aktif('hasat')?.5:1)||")
# frigorifik yaz kontrolü
R("uy=!!a&&dorseUygun(a,tur),ok=!!a&&a.kap>=o.adet&&uy,", "uy=!!a&&dorseUygun(a,tur),fy=tur==='gıda'&&frigoYasak(),ok=!!a&&a.kap>=o.adet&&uy&&!fy,")
R("neden:!a?'araç yok':!uy?", "neden:!a?'araç yok':fy?'frigorifik yaz kontrolü yapılmadı (Yönetim > Olaylar)':!uy?")
# geç teslim: telafi teklifi ve ziyaret için son geç gün
R("y.gelir-=kes;y.gec=kes;", "y.gelir-=kes;y.gec=kes;S.sonGec=ZG().d;if(!yakin('telafi'))olayTeklif('telafi',{k:y.k,tutar:Math.round((y.gelir+kes)*.1/100)*100},1440);")
# tick ve gün
R("seriIsle();rakipIsle();cekIsle();kurIsle();", "seriIsle();rakipIsle();cekIsle();kurIsle();olayTick(t);")
R("   mesaiBaslat();kaydet();ciz()},", "   olayGun(dayN);mesaiBaslat();kaydet();ciz()},")
# api
R("  vardiyaBilgi(){", r"""  olayHTML,olayHaber,olayAl,yolDurum,yolC,olayUygula,
  olayMetin:o=>{const O=OLAYLAR[o.k];return O?[O.ad,O.m(o).replace(/<[^>]+>/g,'')]:['','']},
  olaySec(id,k){const o=olayL().find(x=>x.id===+id);if(!o||o.sec!==null)return false;const O=OLAYLAR[o.k];if(!O||!O.secenek||!O.secenek.some(x=>x[0]===k))return false;if(o.son<=oT()){msg('Karar süresi geçti');return false}
   if(O.sec&&!O.sec(o,k))return false;o.sec=k;msg(`${O.ad}: ${O.m(o)}`);olayUygula();kaydet();emit('olay',null);return true},
  olayBekleyen:()=>S?olayL().filter(o=>OLAYLAR[o.k]&&OLAYLAR[o.k].secenek&&o.sec===null&&o.son>oT()).length:0,
  olayYakin(n){const t=oT();return olayL().filter(o=>!o.bitti&&o.k!=='kur').sort((a,b)=>a.bas-b.bas).slice(0,n||4).map(o=>{const x=olaySatir(o,t);return[x.O.ad,x.ne]})},
  vardiyaBilgi(){""")
# aksaklıklar: karar bekleyen olay
R("aksakliklar(){const r=[],D=api.durum(),d=ZG().d,t=T(),top=api.ayToplam(),kg=AYAR.ayGun-((d-1)%AYAR.ayGun);",
  "aksakliklar(){const r=[],D=api.durum(),d=ZG().d,t=T(),top=api.ayToplam(),kg=AYAR.ayGun-((d-1)%AYAR.ayGun);for(const o of olayL())if(OLAYLAR[o.k]&&OLAYLAR[o.k].secenek&&o.sec===null&&o.son>t)r.push(['am',`Karar bekliyor: ${OLAYLAR[o.k].ad} (${sure(o.son-t)})`]);")
# Yönetim ekranında olay kartı
R("return gm+mu+ik+sat}", "return olayHTML()+gm+mu+ik+sat}")
R("if(b.dataset.y){if(b.dataset.y==='bant')CORE.bantYukselt();",
  "if(b.dataset.y){if(b.dataset.y.startsWith('olay:')){const[,id,k]=b.dataset.y.split(':');CORE.olaySec(id,k)}if(b.dataset.y.startsWith('olayAl:'))CORE.olayAl(b.dataset.y.slice(7));if(b.dataset.y==='bant')CORE.bantYukselt();")
# takvim penceresi
R("<p>1 oyun günü gerçekte 1 saat sürer. Sayfa kapalıyken saat durur.</p>`},",
  "${api.olayYakin(4).length?`<b class=\"t\" style=\"margin-top:8px\">Yaklaşan olaylar</b><dl>${api.olayYakin(4).map(([a,n])=>`<dt>${a}</dt><dd>${n}</dd>`).join('')}</dl>`:''}<p>1 oyun günü gerçekte 1 saat sürer. Sayfa kapalıyken saat durur.</p>`},")
# şehir kartı: yol durumu
R("function tekHTML(c,km){if(!CORE.hazir)return'';const tk=CORE.teklif(c.k,km),rb=CORE.rampaBekle();return`",
  "function tekHTML(c,km){if(!CORE.hazir)return'';const tk=CORE.teklif(c.k,km),rb=CORE.rampaBekle();return`${CORE.yolDurum(c.k)}")
# haber bandı: uydurma maddeler yerine gerçek olaylar
R(""" <em><b>Yol çalışması</b>Bolu Dağı'nda bir hafta tünel çalışması var: İstanbul–Ankara seferi yaklaşık 40 dakika uzuyor.</em>
 <em><b>Kış</b>Doğu Anadolu'da kar var: Erzurum–Ağrı seferi yaklaşık 10 dakika uzuyor.</em>
 <em><b>Piyasa</b>İnşaat mevsimi yaklaşıyor, İstanbul'da kereste fiyatı yükselişte.</em>
""", """ <span class="olH"></span>
""")
R(""" <em><b>Deneme</b>Araçlar bu sahnede hızlandırıldı, isimler ve sayılar örnektir.</em>
""", "")
R("</style></head><body>", r"""/* v1.8 olaylar */
.olG{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px;margin-top:6px}
.olK{border:1px solid var(--ln);border-radius:10px;padding:8px 10px;background:#fafbfc}.olK.bek{border-color:#e3141b;background:#fff4f4}
.olK b{display:flex;justify-content:space-between;gap:6px;font-size:13px;align-items:baseline}.olK b i{font-style:normal;font-weight:400;font-size:11px;color:var(--mut);white-space:nowrap}
.olK p{margin:4px 0 0;font-size:12px;line-height:1.35}.olB{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}.olB .btn{min-height:32px;padding:0 10px;font-size:12px}
.olS{display:block;margin-top:4px;font-size:11px;color:#e3141b}.olN{font-size:11px;color:var(--mut);margin-top:8px}
@media (max-height:430px){.olG{grid-template-columns:repeat(auto-fill,minmax(200px,1fr))}.olK p{font-size:11px}}
</style></head><body>""")
# UI: bildirim ve haber bandı
R("const gmBasla=()=>{", r"""CORE.on.olay=o=>{try{kartYenile()}catch(e){}if(o&&(!o.basladi||(o.son&&o.sec===null))){const m=CORE.olayMetin(o);notify({t:m[0],s:m[1],u:o.son?1:0,go:()=>goScr('yonetim')})}};
setInterval(()=>{if(!window.CORE||!CORE.hazir)return;const L=CORE.olayHaber(),h=L.map(([a,b])=>`<em><b>${a}</b>${b}</em>`).join('');document.querySelectorAll('.olH').forEach(e=>{if(e.innerHTML!==h)e.innerHTML=h})},3000);
const gmBasla=()=>{""")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch18 tamam')
