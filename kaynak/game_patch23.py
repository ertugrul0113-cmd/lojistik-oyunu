# v2.0 rakiplerin büyümesi ve yatırım kredisi.
# RAKİPLER: Akın Kereste (Bursa) ve Boğaz Orman Ürünleri (İstanbul) her gün biraz güçlenir; bizden kaptıkları sipariş onları
#  hızlandırır, elimizden aldığımız (teklif verdikleri ama bizim teslim ettiğimiz) sipariş yavaşlatır. Güç 2/3/4'te dönem atlarlar.
#  Her dönemde yeni bir şehirde şube açarlar (10 gün önce duyurulur). Şube şehrinde teklif sıklığı +%25, başlama süresi kısalır.
#  Bölge firması ve üstünde fiyat savaşı açabilirler: 5 gün önce duyurulur, 14 gün kereste ve ürün fiyatları %8 (İhracatçı'da %10) düşer.
#  Karşı hamle: şube şehrine satış temsilcisi (ayda ₺45.000): o şehirde rakip teklifi %60 azalır, başlama süresi 1,5 kat.
# KREDİ: büyük yatırımlar (sunta, mobilya, bant seviyesi) bankadan finanse edilebilir: %30 peşin, %70 kredi, 36 ay,
#  faiz politika + not farkı − 2 puan (teşvik). Limit son 30 gün satışının 1,2 katı x not çarpanı. Şart: açık yatırım kredisi varken
#  kasa 10 gün üst üste eksi kalırsa banka kalan borcu muaccel eder (hemen tahsil) ve kredi notu 20 düşer. İlk eksi günde uyarır.
# Zor oyun: rakipler zamanla baskı kurar; kredi erken büyütür ama 36 ayda borcun ~1,9 katı ödenir ve nakit hatası pahalıya patlar.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("rakipOlasilik:.35,rakipKir:.04,", """rakipOlasilik:.35,rakipKir:.04,
  rakipBuyu:{gunluk:.012,kapti:.08,kaybetti:.04,sube:.15,temsilci:{aylik:45000,azalt:.6,sure:1.5},savas:{sans:.005,once:5,sure:14,oran:[.08,.08,.1]},ev:{a:'bur',b:'ist'}},
  yatKredi:{pesin:.3,vade:36,tesvik:2,limitOran:1.2,eksiGun:10,notCeza:-20},""")
# --- rakip durumu ve büyüme ---
R("/* v1.8 olaylar */\n", "/* v2.0 rakipler */\n.rkB{margin:3px 0 10px;text-align:left}.rkB small{display:block;color:var(--mut);font-size:.9em;margin:2px 0}.rkS{display:flex;justify-content:space-between;align-items:center;gap:6px;padding:2px 0;border-top:1px solid #0001}.rkS b{font-size:1.05em}.tmB{border:1px solid var(--a,#e3141b);color:var(--a,#e3141b);background:#fff;border-radius:6px;padding:1px 6px;font:inherit;font-size:.9em;font-weight:600;white-space:nowrap}\n/* v1.8 olaylar */\n")
R(" function rakipIsle(){", r""" const RD=()=>{if(!S.rakipD){S.rakipD={};for(const r of AYAR.rakipler)S.rakipD[r.id]={guc:1,donem:0,sube:[AYAR.rakipBuyu.ev[r.id]]}}return S.rakipD};
 const rakipDonem=g=>Math.max(0,Math.min(3,Math.floor(g)-1));
 function rakipGuc(id,x,neden){const R_=RD()[id];if(!R_)return;R_.guc=Math.max(1,+(R_.guc+x).toFixed(3));const dn=rakipDonem(R_.guc);
  if(dn>R_.donem){R_.donem=dn;const r=AYAR.rakipler.find(z=>z.id===id),pool=SEHIR.filter(c=>c.acik&&!R_.sube.includes(c.k)&&c.k!=='tek');
   if(pool.length){pool.sort((a,b)=>a.km-b.km);const c=pool[Math.floor(Math.random()*Math.min(4,pool.length))];S.rakipPlan=[...(S.rakipPlan||[]),{id,k:c.k,n:c.n,t:T()+10*1440}];
    msg(`${r.ad} ${AYAR.donemler[dn].ad} oldu: 10 gün sonra ${c.n}'da şube açacak. Oradaki siparişlere daha sık ve daha hızlı teklif verecek.`);emit('rakipHaber',{id})}}}
 function rakipGun(){const B=AYAR.rakipBuyu,t=T();for(const r of AYAR.rakipler){rakipGuc(r.id,B.gunluk);const R_=RD()[r.id];
   if(R_.donem>=1&&!S.fiyatSavas&&Math.random()<B.savas.sans){const o=B.savas.oran[Math.min(2,R_.donem-1)];S.fiyatSavas={id:r.id,ad:r.ad,bas:t+B.savas.once*1440,bit:t+(B.savas.once+B.savas.sure)*1440,oran:o};msg(`${r.ad} fiyat savaşı başlatıyor: ${B.savas.once} gün sonra, ${B.savas.sure} gün boyunca satış fiyatları %${Math.round(o*100)} düşecek. Stoğunu şimdi erit ya da bekletme.`);emit('rakipHaber',{id:r.id})}}
  if(S.fiyatSavas&&t>S.fiyatSavas.bit){msg(`${S.fiyatSavas.ad}'ın fiyat savaşı bitti, fiyatlar toparlandı`);S.fiyatSavas=null}
  for(const p of (S.rakipPlan||[]).slice())if(t>=p.t){S.rakipPlan=S.rakipPlan.filter(x=>x!==p);const R_=RD()[p.id];if(!R_.sube.includes(p.k))R_.sube.push(p.k);msg(`${AYAR.rakipler.find(z=>z.id===p.id).ad} ${p.n}'da şube açtı`);emit('rakipHaber',{id:p.id})}}
 const savasC=()=>S.fiyatSavas&&T()>=S.fiyatSavas.bas&&T()<S.fiyatSavas.bit?1-S.fiyatSavas.oran:1;
 function rakipSec(k){const B=AYAR.rakipBuyu,D=RD(),tem=S.temsilci&&S.temsilci[k];const L=AYAR.rakipler.map(r=>{const R_=D[r.id];let p=AYAR.rakipOlasilik/AYAR.rakipler.length*(1+R_.donem*.15);if(R_.sube.includes(k))p+=B.sube;if(S.fiyatSavas&&S.fiyatSavas.id===r.id)p+=.1;if(tem)p*=1-B.temsilci.azalt;return{r,R_,p}});
  for(const x of L)if(Math.random()<x.p)return x;return null}
 function rakipIsle(){""")
R("S.rakipAldi[o.rakip.id]=(S.rakipAldi[o.rakip.id]||0)+1;", "S.rakipAldi[o.rakip.id]=(S.rakipAldi[o.rakip.id]||0)+1;rakipGuc(o.rakip.id,AYAR.rakipBuyu.kapti);")
R("  if(!k&&!ihr&&Math.random()<AYAR.rakipOlasilik){const r=AYAR.rakipler[Math.floor(Math.random()*AYAR.rakipler.length)];o.rakip={id:r.id,ad:r.ad,t:T()+(buyuk?1440:240+Math.floor(Math.random()*240))};o.fiyat=Math.round(o.fiyat*(1-AYAR.rakipKir)/10)*10}",
  "  {const x=!k&&!ihr&&rakipSec(c.k);if(x){const r=x.r,dn=x.R_.donem,sb=x.R_.sube.includes(c.k),tem=S.temsilci&&S.temsilci[c.k];let w=buyuk?1440:240+Math.floor(Math.random()*240);if(sb)w*=.75;w*=1-dn*.08;if(tem)w*=AYAR.rakipBuyu.temsilci.sure;o.rakip={id:r.id,ad:r.ad,t:T()+Math.round(Math.max(120,w))};o.fiyat=Math.round(o.fiyat*(1-AYAR.rakipKir-dn*.01)/10)*10}}")
# rakibin teklif verdiği siparişi biz bitirirsek rakip zayıflar
R("if(o.adet<=0){S.siparisler=S.siparisler.filter(z=>z!==o);odemeAl(o,1,", "if(o.adet<=0){if(o.rakip)rakipGuc(o.rakip.id,-AYAR.rakipBuyu.kaybetti);S.siparisler=S.siparisler.filter(z=>z!==o);odemeAl(o,1,")
R("if(so.adet<=0){S.siparisler=S.siparisler.filter(x=>x!==so);", "if(so.adet<=0){if(so.rakip)rakipGuc(so.rakip.id,-AYAR.rakipBuyu.kaybetti);S.siparisler=S.siparisler.filter(x=>x!==so);")
# fiyat savaşı satış fiyatına
R(" const fiyatC=()=>(S.fiyatC||1)*(aktif('konut')?1.05:1);", " const fiyatC=()=>(S.fiyatC||1)*(aktif('konut')?1.05:1)*savasC();")
R("olayGun(dayN);navlunGun();", "olayGun(dayN);navlunGun();rakipGun();yatKrediGun();")
# temsilci aylık gideri
R("...(S.mobHat?[['Mobilya ekibi (Bant 3, kalifiye)',", "...(Object.keys(S.temsilci||{}).length?[[`Satış temsilcileri (${Object.keys(S.temsilci).map(k=>(SEHIR.find(c=>c.k===k)||{n:k}).n).join(', ')})`,Object.keys(S.temsilci).length*AYAR.rakipBuyu.temsilci.aylik]]:[]),...(S.mobHat?[['Mobilya ekibi (Bant 3, kalifiye)',")
R("   // mobilya bandı (Bant 3): suntadan, kalifiye ekiple", "   {const n=Object.keys(S.temsilci||{}).length;if(n)pl('ofis',-n*AYAR.rakipBuyu.temsilci.aylik*dm/(AYAR.ayGun*1440))}\n   // mobilya bandı (Bant 3): suntadan, kalifiye ekiple")
# --- yatırım kredisi ---
R(" function krediKapat(id){", r""" const yatFaiz=()=>{const f0=krediFaiz();return f0===null?null:f0-AYAR.yatKredi.tesvik};
 const acikYat=()=>BN().kredi.filter(k=>k.yat).reduce((a,k)=>a+k.kalan,0);
 function yatLimit(){const B=AYAR.banka,Y=AYAR.yatKredi,h=notHarf(BN().not);if(h==='D'||ZG().d<=AYAR.ayGun)return 0;return Math.max(0,Math.floor(son30Satis()*Y.limitOran*B.carpan[h]/10000)*10000-acikYat())}
 const YATIRIM={sunta:{ad:'Sunta hattı (Bant 2)',fiyat:()=>AYAR.sunta.fiyat,kur:()=>api.suntaKur(),acik:()=>!S.suntaHat},
  mobilya:{ad:'Mobilya hattı (Bant 3)',fiyat:()=>AYAR.mobilya.fiyat,kur:()=>api.mobilyaKur(),acik:()=>!S.mobHat&&!!S.suntaHat},
  bant:{ad:'Üretim bandı seviyesi',fiyat:()=>(AYAR.bantSv[S.bantSv||1]||{}).fiyat||0,kur:()=>api.bantYukselt(),acik:()=>!!AYAR.bantSv[S.bantSv||1]}};
 function yatTeklif(k){const Y=AYAR.yatKredi,X=YATIRIM[k],F=X.fiyat(),P=Math.round(F*(1-Y.pesin)/10000)*10000,fz=yatFaiz(),lim=yatLimit();
  return{ad:X.ad,F,P,pesin:F-P,fz,lim,vade:Y.vade,taksit:fz===null?0:taksitHesap(P,fz,Y.vade),ok:fz!==null&&P<=lim&&ZG().d>AYAR.ayGun}}
 function yatKredi(k){const X=YATIRIM[k];if(!X||!X.acik())return false;const t=yatTeklif(k),B=AYAR.banka;
  if(ZG().d<=AYAR.ayGun){msg('Banka en az 1 aylık faaliyet geçmişi istiyor');return false}
  if(t.fz===null){msg('Kredi notu D: banka yatırım kredisi vermiyor');return false}
  if(t.P>t.lim){msg(`Yatırım kredisi limiti yetmiyor: en fazla ₺${f(t.lim)} (son 30 gün satışına bağlı)`);return false}
  if(S.kasa<t.pesin+Math.round(t.P*B.masraf)){msg(`Peşinat ve dosya masrafı için ₺${f(t.pesin+Math.round(t.P*B.masraf))} gerekli`);return false}
  const b=BN(),kr={id:++b.sonId,ana:t.P,kalan:t.P,faiz:t.fz,vade:t.vade,kalanAy:t.vade,taksit:t.taksit,gun:ZG().d,yat:X.ad};
  hareket(`Yatırım kredisi ${kr.id}: ${X.ad} (${t.vade} ay, yıllık %${t.fz})`,t.P,'kredi');
  if(!X.kur()){hareket(`Yatırım kredisi ${kr.id} iade`,-t.P,'kredi');b.sonId--;return false}
  b.kredi.push(kr);hareket(`Yatırım kredisi ${kr.id} dosya masrafı`,-Math.round(t.P*B.masraf),'faiz');
  msg(`${X.ad} krediyle kuruldu: ₺${f(t.pesin)} peşin, ₺${f(t.P)} kredi · aylık taksit ₺${f(t.taksit)} × ${t.vade} · şart: kasa ${AYAR.yatKredi.eksiGun} gün üst üste eksi kalmasın`);kaydet();ciz();emit('banka');return true}
 function yatKrediGun(){const b=BN(),Y=AYAR.yatKredi;if(!b.kredi.some(k=>k.yat)){b.yatEksi=0;return}
  if(S.kasa<0){b.yatEksi=(b.yatEksi||0)+1;const kal=Y.eksiGun-b.yatEksi;
   if(kal>0){if(b.yatEksi===1||kal<=3)msg(`Yatırım kredisi şartı: kasa eksi. ${kal} gün içinde artıya geçmezse banka kalan ₺${f(acikYat())} borcu hemen ister.`)}
   else{const top=acikYat();for(const k of b.kredi.filter(x=>x.yat))hareket(`Yatırım kredisi ${k.id} muaccel oldu (${k.yat})`,-k.kalan,'kredi');b.kredi=b.kredi.filter(x=>!x.yat);b.yatEksi=0;notDegis(Y.notCeza,'yatırım kredisi muaccel');
    msg(`Banka yatırım kredilerini muaccel etti: ₺${f(top)} hesaptan tahsil edildi, kredi notu ${-Y.notCeza} puan düştü`);emit('banka')}}else b.yatEksi=0}
 function yatButon(k){if(!S||!YATIRIM[k].acik())return'';const t=yatTeklif(k);return`<button class="btn sec" data-y="yk:${k}" ${t.ok&&S.kasa>=t.pesin?'':'disabled'}>Krediyle kur · %${Math.round(AYAR.yatKredi.pesin*100)} peşin ₺${f(t.pesin)}</button><p style="font-size:12px;color:var(--mut);margin:4px 0 0">${t.fz===null?'Kredi notu D: banka vermiyor':ZG().d<=AYAR.ayGun?'Banka 1 aylık geçmiş istiyor':`Kredi ₺${f(t.P)} · ${t.vade} ay · %${t.fz} · taksit ₺${f(t.taksit)}/ay · toplam faiz ₺${f(t.taksit*t.vade-t.P)}${t.P>t.lim?` · limit ₺${f(t.lim)} yetmiyor`:''}. Kasa ${AYAR.yatKredi.eksiGun} gün eksi kalırsa banka borcu hemen ister.`}</p>`}
 function krediKapat(id){""")
# düğmeler: sunta, mobilya, bant
R("<button class=\"btn\" data-y=\"sunta\" ${h.tamam&&S.kasa>=U.fiyat?'':'disabled'}>${h.tamam?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button></div>`;",
  "<button class=\"btn\" data-y=\"sunta\" ${h.tamam&&S.kasa>=U.fiyat?'':'disabled'}>${h.tamam?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button>${h.tamam?yatButon('sunta'):''}</div>`;")
R("${h.tamam&&S.suntaHat?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button></div>`;", "${h.tamam&&S.suntaHat?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button>${h.tamam&&S.suntaHat?yatButon('mobilya'):''}</div>`;")
R("${h.tamam?`<button class=\"btn\" data-y=\"bant\">Seviye ${n+1} · ₺${f(L.fiyat)}</button>`:hl(h.r)}</div>`},", "${h.tamam?`<button class=\"btn\" data-y=\"bant\">Seviye ${n+1} · ₺${f(L.fiyat)}</button>${yatButon('bant')}`:hl(h.r)}</div>`},")
# rakipler kartı
R("  rakipHTML(){const R_=S.rakipAldi||{}", r"""  rakipTemsilci(k){S.temsilci=S.temsilci||{};if(S.temsilci[k]){delete S.temsilci[k];msg(`${(SEHIR.find(c=>c.k===k)||{n:k}).n} temsilcisi bırakıldı`)}else{S.temsilci[k]=ZG().d;msg(`${(SEHIR.find(c=>c.k===k)||{n:k}).n}'da satış temsilcisi işe başladı: ayda ₺${f(AYAR.rakipBuyu.temsilci.aylik)}. Rakip teklifleri orada %${AYAR.rakipBuyu.temsilci.azalt*100} azalır.`)}kaydet();emit('banka');return true},
  rakipDurum:()=>({d:RD(),plan:S.rakipPlan||[],savas:S.fiyatSavas||null,tem:S.temsilci||{}}),
  rakipGucEkle:(id,x)=>rakipGuc(id,x),rakipGunTest:()=>rakipGun(),yatKredi,yatTeklif,yatLimit,yatKrediGun,
  rakipHTML(){const D_=RD(),B=AYAR.rakipBuyu,t=T(),sn=k=>(SEHIR.find(c=>c.k===k)||{n:k}).n,sv=S.fiyatSavas;
   const kart=AYAR.rakipler.map(r=>{const R_=D_[r.id],sonraki=Math.min(4,Math.floor(R_.guc)+1),pl=(S.rakipPlan||[]).filter(p=>p.id===r.id);
    return`<div class="rkB"><div class="rkS" style="border:0"><b>${r.ad}</b><span>${AYAR.donemler[R_.donem].ad}</span></div><div class="lvl"><i style="width:${Math.round((R_.guc%1)*100)}%"></i></div><small>${R_.donem<3?`${AYAR.donemler[R_.donem+1].ad} olmaya %${Math.round((R_.guc%1)*100)}`:'en büyük dönemde'}</small>${R_.sube.map(k=>`<div class="rkS"><span>${sn(k)} şubesi${S.temsilci&&S.temsilci[k]?' · temsilcimiz var':' · temsilci yok'}</span><button class="tmB" data-y="tem:${k}">${S.temsilci&&S.temsilci[k]?'Bırak':'Tut'}</button></div>`).join('')}${pl.map(p=>`<div class="rkS dn"><span>${sn(p.k)} şubesi ${sure(Math.max(0,p.t-t))} sonra açılıyor</span></div>`).join('')}</div>`}).join('');
   return`<div class="tile"><h3>Rakipler</h3>${sv?`<p class="dn"><b>Fiyat savaşı · ${sv.ad}</b> ${t<sv.bas?`${sure(sv.bas-t)} sonra başlıyor`:`sürüyor, ${sure(sv.bit-t)} kaldı`}: satış fiyatları %${Math.round(sv.oran*100)} düşük.</p>`:''}${kart}
    <p>Rakipler her gün biraz büyür. Bizden kaptıkları her sipariş onları hızlandırır, teklif verdikleri siparişi bizim bitirmemiz yavaşlatır. Şube şehrinde daha sık ve daha hızlı teklif verirler. Satış temsilcisi (ayda ₺${f(B.temsilci.aylik)}) o şehirde rakip teklifini %${B.temsilci.azalt*100} azaltır.</p></div>`+api.rakipHTML0()},
  rakipHTML0(){const R_=S.rakipAldi||{}""")
R("if(b.dataset.y==='mobilya')CORE.mobilyaKur();", "if(b.dataset.y==='mobilya')CORE.mobilyaKur();if(b.dataset.y.startsWith('yk:'))CORE.yatKredi(b.dataset.y.slice(3));if(b.dataset.y.startsWith('tem:'))CORE.rakipTemsilci(b.dataset.y.slice(4));")
R("<h3>Rakipler</h3><dl>${AYAR.rakipler.map(r=>", "<h3>Rakip teklifleri</h3><dl>${AYAR.rakipler.map(r=>")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch23 tamam')
