# v1.5: alma-kiralama dengesi, itibar, rakip firmalar, döviz (ihracat) ve çekler
# ZOR OYUN: araç satın alma ~6-8 ayda öder; itibar sipariş fiyatını ve fırsatları belirler; rakip duyurulu süre içinde
# başlanmayan siparişi daha ucuza kapar; ihracat geliri döviz hesabına girer (kur riski); çekli ödeme vadeli ve riskli.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# --- 1. denge: kira ucuz, satın alma pahalı ---
R("gunluk:2500,adet:2", "gunluk:2000,adet:2");R("gunluk:2100,adet:1", "gunluk:1700,adet:1");R("gunluk:5200,adet:2", "gunluk:3600,adet:2")
R("kamyon:{ad:'Kamyon',bg:290,fiyat:95000,", "kamyon:{ad:'Kamyon',bg:290,fiyat:130000,")
for k,a,b in [('eko',70000,220000),('std',85000,270000),('guc',120000,380000),('ev',275000,870000)]:
    R(f"fiyat:{a},hiz:", f"fiyat:{b},hiz:")
for a,b in [(35000,110000),(45000,145000),(95000,300000),(30000,95000),(85000,270000)]:
    R(f"fiyat:{a},kap:", f"fiyat:{b},kap:")

# --- ayarlar ---
R("  // nakliye firmaları: şoförlü araç kiralama", r"""  // itibar (v1.5): 0-100. Sipariş fiyatı ±%10, sipariş sıklığı, büyük sipariş (55+) ve ihracat (65+) buna bağlı
  itibar:{bas:50,zamaninda:1,tamam:2,tamamBuyuk:4,gec:-3,yarim:-5,iptal:-6,buyukMin:55,ihracatMin:65},
  // rakipler (v1.5): yeni siparişe teklif verir, fiyat kırar; duyurulan sürede sefere başlanmazsa siparişi alır
  rakipler:[{id:'a',ad:'Akın Kereste',renk:'gri'},{id:'b',ad:'Boğaz Orman Ürünleri',renk:'lacivert'}],rakipOlasilik:.35,rakipKir:.04,
  // döviz (v1.5): ihracat siparişi € öder, döviz hesabına girer; bozdururken banka %1 makas alır
  doviz:{eur:48.1,usd:41.2,makas:.01,ihrOlasilik:.25,ihrPrim:1.25,ulkeler:['Almanya','Romanya','Yunanistan','Bulgaristan','Hollanda']},
  // çek (v1.5): bazı müşteriler 30 gün vadeli çekle öder (%8 fazla); riski kartta yazar. Kırdırma ayda %3,5; karşılıksızda banka rücu eder
  cek:{olasilik:.3,vadeGun:30,prim:1.08,riskler:[.05,.1,.2],kirdirAy:.035,takipGun:20,takipOran:.5,takipMasraf:.1},
  // nakliye firmaları: şoförlü araç kiralama""")

# --- yardımcılar ---
R(" const sipKalan=o=>", r""" const itb=()=>S.itibar??AYAR.itibar.bas;
 function itibarDeg(n,neden){const e=itb();S.itibar=Math.max(0,Math.min(100,e+n));S.itLog=[[ZG().d,n,neden],...(S.itLog||[])].slice(0,12);if(Math.abs(n)>=3)msg(`İtibar ${n>0?'+':''}${n} (${neden}) · ${S.itibar}`)}
 const ihracatAcik=()=>itb()>=AYAR.itibar.ihracatMin&&(S.teslimSayisi||0)>=15;
 const kur=k=>(S.kur||{})[k]||AYAR.doviz[k];
 function karbon(){const ev=S.araclar.filter(a=>a.tur==='elektrikli tır').length,g=!!S.yat.gunes;return ev>=2&&g?'A':ev>=1||g?'B':'C'}
 // sipariş bitince ödeme: TL, döviz (ihracat) ya da vadeli çek
 function odemeAl(o,oran,baslik){const tl=Math.round(o.birikim*oran);if(tl<=0)return;S.ciro=(S.ciro||0)+tl;
  if(o.ihr){const e=Math.round(tl/o.kur0);S.doviz=S.doviz||{eur:0,usd:0};S.doviz.eur+=e;S.gecmis.unshift({gun:S.gun,t:`${baslik} · €${f(e)} döviz hesabına`,m:0,kat:'doviz'});msg(`${o.n} (${o.ihr}) ihracatı ödendi: €${f(e)} döviz hesabına geçti`);return}
  if(o.cek){const c={id:(S.cid=(S.cid||0)+1),kim:o.n,tutar:tl,vade:T()+o.cek.vade*1440,risk:o.cek.risk};S.cekler=[...(S.cekler||[]),c];S.gecmis.unshift({gun:S.gun,t:`${baslik} · ₺${f(tl)} çek (${o.cek.vade} gün vadeli)`,m:0,kat:'cek'});msg(`${o.n} ${o.cek.vade} gün vadeli ₺${f(tl)} çek verdi · karşılıksız riski %${Math.round(o.cek.risk*100)}`);return}
  hareket(baslik,tl,'satis')}
 function rakipIsle(){const t=T();for(const o of S.siparisler.slice()){if(!o.rakip||t<o.rakip.t||(o.teslim||0)>0||S.yolda.some(y=>y.sip===o.id))continue;
  S.siparisler=S.siparisler.filter(x=>x!==o);S.rakipAldi=S.rakipAldi||{};S.rakipAldi[o.rakip.id]=(S.rakipAldi[o.rakip.id]||0)+1;S.seri=(S.seri||[]).filter(x=>x.sip!==o.id);msg(`${o.rakip.ad} ${o.n} siparişini kaptı (${o.adet} palet): zamanında sefere başlamadık`);emit('siparis',null)}}
 function kurIsle(){const d=ZG().d;if(S.kurGun===d)return;S.kurGun=d;S.kur=S.kur||{eur:AYAR.doviz.eur,usd:AYAR.doviz.usd};const r=(Math.random()-.45)*.014;S.kur.eur=+(S.kur.eur*(1+r)).toFixed(2);S.kur.usd=+(S.kur.usd*(1+r*.9+(Math.random()-.5)*.004)).toFixed(2);S.kurGec=[...(S.kurGec||[]),S.kur.eur].slice(-30)}
 function cekIsle(){const t=T(),C=AYAR.cek;for(const c of (S.cekler||[])){if(c.son)continue;
  if(!c.durum&&t>=c.vade){if(Math.random()>=c.risk){c.son=1;if(c.kirdi)msg(`${c.kim} çeki vadesinde ödendi (bankaya kırdırılmıştı)`);else{hareket(`${c.kim} çeki tahsil edildi`,c.tutar,'cek');msg(`${c.kim} çeki tahsil edildi: +₺${f(c.tutar)}`)}}
   else{c.durum='karsiliksiz';c.takip=t+C.takipGun*1440;if(c.kirdi){hareket(`${c.kim} çeki karşılıksız: banka rücu etti`,-c.tutar,'cek')}msg(`${c.kim} çeki KARŞILIKSIZ çıktı (₺${f(c.tutar)}) · avukata verildi, ${C.takipGun} gün sonra sonuç`);c.kirdi=false}}
  else if(c.durum==='karsiliksiz'&&t>=c.takip){c.son=1;if(Math.random()<C.takipOran){const n=Math.round(c.tutar*(1-C.takipMasraf));hareket(`${c.kim} çeki icra ile tahsil (avukat payı düşüldü)`,n,'cek');msg(`${c.kim} çeki icrayla tahsil edildi: +₺${f(n)}`)}else msg(`${c.kim} çeki tahsil edilemedi: ₺${f(c.tutar)} zarar`)}}
  S.cekler=(S.cekler||[]).filter(c=>!c.son||t-c.vade<10*1440)}
 const sipKalan=o=>""")
R("   seriIsle();", "   seriIsle();rakipIsle();cekIsle();kurIsle();")

# --- sipariş üretimi: itibar, rakip, çek, ihracat ---
R("function yeniSiparis(k){const pool=SEHIR.filter(x=>x.acik&&!S.siparisler.some(o=>o.k===x.k));const c=k?",
  "function yeniSiparis(k){const pool=SEHIR.filter(x=>x.acik&&!S.siparisler.some(o=>o.k===x.k));let c=k?")
R("  if(!c)return null;const B=AYAR.buyukSiparis,buyuk=!k&&(S.teslimSayisi||0)>=3&&",
  "  const ihr=!k&&ihracatAcik()&&Math.random()<AYAR.doviz.ihrOlasilik&&pool.find(x=>x.k==='ist');if(ihr)c=ihr;\n  if(!c)return null;const B=AYAR.buyukSiparis,buyuk=!k&&!ihr&&itb()>=AYAR.itibar.buyukMin&&(S.teslimSayisi||0)>=3&&")
R("if(buyuk)o.buyuk=true;", r"""if(buyuk)o.buyuk=true;
  o.fiyat=Math.round(o.fiyat*(1+(itb()-50)/500)/10)*10;
  if(ihr){const D=AYAR.doviz;o.ihr=D.ulkeler[Math.floor(Math.random()*D.ulkeler.length)];o.kur0=kur('eur');o.fiyat=Math.round(o.fiyat*D.ihrPrim/10)*10;o.fiyatD=Math.round(o.fiyat/o.kur0)}
  else if(!k&&Math.random()<AYAR.cek.olasilik){const C=AYAR.cek;o.cek={vade:C.vadeGun,risk:C.riskler[Math.floor(Math.random()*C.riskler.length)]};o.fiyat=Math.round(o.fiyat*C.prim/10)*10}
  if(!k&&!ihr&&Math.random()<AYAR.rakipOlasilik){const r=AYAR.rakipler[Math.floor(Math.random()*AYAR.rakipler.length)];o.rakip={id:r.id,ad:r.ad,t:T()+(buyuk?1440:240+Math.floor(Math.random()*240))};o.fiyat=Math.round(o.fiyat*(1-AYAR.rakipKir)/10)*10}""")
R("if(o)msg(`${o.buyuk?'Büyük sipariş':'Yeni sipariş'}: ${o.n} · ${o.adet} palet kereste · toplam ₺${f(o.adet*o.fiyat)}${o.buyuk?` · ${Math.round((o.son-t)/1440)} gün içinde`:''}`)}",
  "if(o)msg(`${o.ihr?'İhracat siparişi ('+o.ihr+')':o.buyuk?'Büyük sipariş':'Yeni sipariş'}: ${o.n} · ${o.adet} palet kereste · toplam ${o.ihr?'€'+f(o.adet*o.fiyatD):'₺'+f(o.adet*o.fiyat)}${o.buyuk?` · ${Math.round((o.son-t)/1440)} gün içinde`:''}${o.cek?` · ${o.cek.vade} gün vadeli çek`:''}${o.rakip?` · ${o.rakip.ad} de teklif verdi: ${sure(o.rakip.t-t)} içinde sefere başlamazsan siparişi alır`:''}`)}")
# sipariş sıklığı itibara bağlı
R("if(t-S.sonSiparisT>=AYAR.siparisAralik&&", "if(t-S.sonSiparisT>=AYAR.siparisAralik*(1.3-itb()*.006)&&")

# --- itibar olayları ve ödeme ---
R("msg(`${y.n} siparişi geç teslim edildi: müşteri ₺${f(kes)} kesti`)}", "msg(`${y.n} siparişi geç teslim edildi: müşteri ₺${f(kes)} kesti`);itibarDeg(AYAR.itibar.gec,'geç teslim')}else if(o)itibarDeg(AYAR.itibar.zamaninda,'zamanında teslim')")
R("hareket(`${so.n} siparişi tamamlandı (${so.teslim} palet)`,so.birikim,'satis');S.ciro=(S.ciro||0)+so.birikim;",
  "odemeAl(so,1,`${so.n} siparişi tamamlandı (${so.teslim} palet)`);itibarDeg(so.buyuk?AYAR.itibar.tamamBuyuk:AYAR.itibar.tamam,'sipariş tamamlandı');")
R("if(o.birikim>0){const od=Math.round(o.birikim*(1-AYAR.gecIndirim));hareket(`${o.n} siparişi yarım kaldı: ${o.teslim} palet ödendi (%${Math.round(AYAR.gecIndirim*100)} kesinti)`,od,'satis');S.ciro=(S.ciro||0)+od;msg(",
  "if(o.birikim>0){const od=Math.round(o.birikim*(1-AYAR.gecIndirim));odemeAl(o,1-AYAR.gecIndirim,`${o.n} siparişi yarım kaldı: ${o.teslim} palet ödendi (%${Math.round(AYAR.gecIndirim*100)} kesinti)`);itibarDeg(AYAR.itibar.yarim,'sipariş yarım kaldı');msg(")
R("else msg(`${o.n} siparişi zamanında karşılanmadı, iptal oldu`);", "else{msg(`${o.n} siparişi zamanında karşılanmadı, iptal oldu`);itibarDeg(AYAR.itibar.iptal,'sipariş iptal')}")
R("  if(H.teslim)r.push(", "  if(H.itibar)r.push({ad:`İtibar ${H.itibar}`,v:itb(),h:H.itibar});\n  if(H.teslim)r.push(")

# --- API: döviz, çek, itibar, rakipler ---
R("  aracOz,\n", r"""  aracOz,itb,karbon,kur,
  dovizBoz(e){S.doviz=S.doviz||{eur:0,usd:0};e=Math.min(e,S.doviz.eur);if(e<=0)return false;const tl=Math.round(e*kur('eur')*(1-AYAR.doviz.makas));S.doviz.eur-=e;hareket(`€${f(e)} bozduruldu (kur ₺${kur('eur').toFixed(2).replace('.',',')}, makas %${AYAR.doviz.makas*100})`,tl,'doviz');msg(`€${f(e)} → ₺${f(tl)}`);kaydet();ciz();return true},
  cekKirdir(id){const c=(S.cekler||[]).find(x=>x.id===id);if(!c||c.kirdi||c.durum||c.son)return false;const ay=Math.max(0,(c.vade-T())/(30*1440)),n=Math.round(c.tutar*(1-AYAR.cek.kirdirAy*ay));c.kirdi=true;hareket(`${c.kim} çeki bankaya kırdırıldı (vadeye ${Math.ceil(ay*30)} gün)`,n,'cek');msg(`Çek kırdırıldı: +₺${f(n)} · karşılıksız çıkarsa banka ₺${f(c.tutar)} geri ister`);kaydet();ciz();return true},
  dovizHTML(){const E=(S.doviz||{}).eur||0,k=kur('eur'),g=S.kurGec||[],ilk=g[0]||k,deg=(k/ilk-1)*100,C=(S.cekler||[]).filter(c=>!c.son);
   const ck=C.length?`<dl>${C.map(c=>`<dt>${c.kim} · ₺${f(c.tutar)}</dt><dd>${c.durum?'<span class="dn">karşılıksız · takipte '+sure(Math.max(0,c.takip-T()))+'</span>':`vade ${sure(Math.max(0,c.vade-T()))} · risk %${Math.round(c.risk*100)}${c.kirdi?' · kırdırıldı':''}`}</dd>`).join('')}</dl>${C.filter(c=>!c.kirdi&&!c.durum).map(c=>`<button class="btn sec" data-d="kir:${c.id}">${c.kim} çekini kırdır · +₺${f(Math.round(c.tutar*(1-AYAR.cek.kirdirAy*Math.max(0,(c.vade-T())/(30*1440)))))}</button>`).join(' ')}`:'<p>Elde çek yok.</p>';
   return`<div class="tile"><h3>Döviz hesabı</h3><dl><dt>Euro</dt><dd>€${f(E)} ≈ ₺${f(Math.round(E*k))}</dd><dt>Kur</dt><dd>€1 = ₺${k.toFixed(2).replace('.',',')} · 30 günde ${deg>=0?'+':''}${deg.toFixed(1).replace('.',',')}%</dd><dt>Bozdurma makası</dt><dd>%${AYAR.doviz.makas*100}</dd></dl><p>İhracat siparişleri € öder. Kur her gün değişir: beklemek kazandırabilir de kaybettirebilir de. Ay sonu ödemesi ₺ ister.</p>${E>0?`<button class="btn" data-d="boz:all">Hepsini bozdur · ₺${f(Math.round(E*k*(1-AYAR.doviz.makas)))}</button>${E>=2000?` <button class="btn sec" data-d="boz:half">Yarısını bozdur</button>`:''}`:`<p>${ihracatAcik()?'İhracat siparişleri İstanbul limanından gelir.':`İhracat için itibar ${AYAR.itibar.ihracatMin} ve 15 teslimat gerekir (şimdi ${itb()} · ${S.teslimSayisi||0}).`}</p>`}</div>
    <div class="tile"><h3>Çekler</h3>${ck}<p>Kırdırınca parayı hemen alırsın (vadeye kalan her ay %${AYAR.cek.kirdirAy*100} kesinti); çek karşılıksız çıkarsa banka tutarı geri ister. Karşılıksız çek avukata gider: %${AYAR.cek.takipOran*100} ihtimalle ${AYAR.cek.takipGun} günde, avukat payı %${AYAR.cek.takipMasraf*100} düşülerek tahsil edilir.</p></div>`},
  dovizPop(){const E=(S.doviz||{}).eur||0;return`<b class="t">Döviz hesabı</b><dl><dt>Euro</dt><dd>€${f(E)}</dd><dt>Kur</dt><dd>€1 = ₺${kur('eur').toFixed(2).replace('.',',')}</dd><dt></dt><dd>$1 = ₺${kur('usd').toFixed(2).replace('.',',')}</dd><dt>Elde çek</dt><dd>${(S.cekler||[]).filter(c=>!c.son).length} · ₺${f((S.cekler||[]).filter(c=>!c.son&&!c.kirdi).reduce((a,c)=>a+c.tutar,0))}</dd></dl><p>Bozdurmak ve çek kırdırmak için Banka'ya git.</p>`},
  itibarPop(){const I=AYAR.itibar,v=itb(),L=S.itLog||[];return`<b class="t">İtibar ${v} / 100 · kredi notu ${notHarf(S.banka.not)} · karbon ${karbon()}</b><dl><dt>Sipariş fiyatı</dt><dd>${v>=50?'+':'−'}%${Math.abs((v-50)/5).toFixed(0)}</dd><dt>Sipariş sıklığı</dt><dd>${v>=50?'daha sık':'daha seyrek'}</dd><dt>Büyük sipariş</dt><dd>${v>=I.buyukMin?'açık':'itibar '+I.buyukMin+' gerekir'}</dd><dt>İhracat</dt><dd>${ihracatAcik()?'açık':'itibar '+I.ihracatMin+' + 15 teslimat'}</dd>${L.slice(0,4).map(x=>`<dt>Gün ${x[0]} · ${x[2]}</dt><dd class="${x[1]<0?'dn':'up'}">${x[1]>0?'+':''}${x[1]}</dd>`).join('')}</dl><p>Zamanında teslim ve biten sipariş itibarı artırır; geç teslim, yarım kalan ve iptal olan sipariş düşürür. Karbon: elektrikli tır ve güneş paneli iyileştirir.</p>`},
  rakipHTML(){const R_=S.rakipAldi||{},acik=S.siparisler.filter(o=>o.rakip);return`<div class="tile"><h3>Rakipler</h3><dl>${AYAR.rakipler.map(r=>`<dt>${r.ad} · ${r.renk} tırlar</dt><dd>bizden ${R_[r.id]||0} sipariş kaptı</dd>`).join('')}</dl>${acik.length?`<p style="margin-top:6px"><b>Teklif verdikleri siparişler</b></p><dl>${acik.map(o=>`<dt>${o.n} · ${o.rakip.ad}</dt><dd class="${o.rakip.t-T()<120?'dn':''}">${(o.teslim||0)>0||S.yolda.some(y=>y.sip===o.id)?'<span class="up">bizde</span>':sure(Math.max(0,o.rakip.t-T()))+' içinde başla'}</dd>`).join('')}</dl>`:''}<p>Rakip teklif verdiği siparişte fiyatı %${AYAR.rakipKir*100} kırar; duyurulan sürede sefere başlamazsan siparişi alır.</p></div>`},
""")

# --- arayüz ---
R("<button data-p=\"doviz\"><span>Döviz hesabı</span><b>$4.200 · €1.150</b></button>", "<button data-p=\"doviz\"><span>Döviz hesabı</span><b id=\"dovizB\">€0</b></button>")
R("<button data-p=\"itibar\"><span>İtibar · kredi · karbon</span><b>62 · B+ · C</b></button>", "<button data-p=\"itibar\"><span>İtibar · kredi · karbon</span><b id=\"itibarB\">50 · B · C</b></button>")
i=s.index(" doviz:()=>`<b class=\"t\">Döviz hesabı</b>");j=s.index("\n",i);s=s[:i]+" doviz:()=>CORE.hazir?CORE.dovizPop():'',"+s[j:]
i=s.index(" itibar:()=>`<b class=\"t\">İtibar 62 / 100");j=s.index("};\n",i);s=s[:i]+" itibar:()=>CORE.hazir?CORE.itibarPop():''"+s[j:]
R("<script>setInterval(()=>{if(!window.CORE||!CORE.hazir)return;const t=CORE.mbHaber();",
  "<script>setInterval(()=>{if(!window.CORE||!CORE.hazir)return;const S=CORE.S(),d=document.getElementById('dovizB'),i=document.getElementById('itibarB');if(d)d.textContent='€'+Math.round((S.doviz||{}).eur||0).toLocaleString('tr-TR')+((S.cekler||[]).some(c=>!c.son)?' · '+(S.cekler||[]).filter(c=>!c.son).length+' çek':'');if(i)i.textContent=CORE.itb()+' · '+CORE.notHarf(S.banka.not)+' · '+CORE.karbon()},1500)</script>\n<script>setInterval(()=>{if(!window.CORE||!CORE.hazir)return;const t=CORE.mbHaber();")
R("banka:['Banka','Kredi, mevduat ve faiz',()=>CORE.hazir?CORE.bankaHTML():''],", "banka:['Banka','Kredi, mevduat, döviz ve çekler',()=>CORE.hazir?CORE.bankaHTML()+CORE.dovizHTML():''],")
R("CORE.yonetimHTML()+CORE.bantHTML()", "CORE.yonetimHTML()+CORE.bantHTML()+CORE.rakipHTML()")
R(" if(b.dataset.b){const a=b.dataset.b.split(':');", " if(b.dataset.d){const a=b.dataset.d.split(':');if(a[0]==='boz'){const E=(CORE.S().doviz||{}).eur||0;CORE.dovizBoz(a[1]==='half'?Math.floor(E/2):E)}else if(a[0]==='kir')CORE.cekKirdir(+a[1]);const B=$('#scrB'),y=B.scrollTop;B.innerHTML=SCR.banka[2]();B.scrollTop=y;return}\n if(b.dataset.b){const a=b.dataset.b.split(':');")
R("KAT:{satis:'Kereste satışı',", "KAT:{satis:'Kereste satışı',cek:'Çek tahsilatı',doviz:'Döviz bozdurma (ihracat)',")
R("const KRENK={satis:'#5fd0a5',", "const KRENK={satis:'#5fd0a5',cek:'#7fd6b0',doviz:'#62c9e8',")
# şehir kartı: ihracat €, çek, rakip
R("function ordSpan(o){const top=(o.teslim||0)+o.adet;return`toplam ₺${fmt(top*o.fiyat)}",
  "function ordSpan(o){const top=(o.teslim||0)+o.adet;return`${o.ihr?`ihracat → ${o.ihr} · toplam €${fmt(top*o.fiyatD)}`:`toplam ₺${fmt(top*o.fiyat)}`}${o.cek?` · ${o.cek.vade} gün vadeli çek, risk %${Math.round(o.cek.risk*100)}`:''}${o.rakip&&!(o.teslim||0)?` · <b style=\"display:inline;color:#b20d13\">${o.rakip.ad} ${CORE.sure(Math.max(0,o.rakip.t-CORE.T()))} içinde alır</b>`:''}")
# rakip tır düğmesi: isimli
R("<button id=\"rivals\" class=\"on\" aria-pressed=\"true\">Rakip tırları</button>", "<button id=\"rivals\" class=\"on\" aria-pressed=\"true\" title=\"Akın Kereste (gri) · Boğaz Orman Ürünleri (lacivert)\">Rakip tırları</button>")
R("s:`${y.adet} palet · +₺${fmt(y.gelir)} kasaya girdi`", "s:y.sip?(y.sipOdendi?`sipariş tamamlandı · ödeme alındı`:`${y.adet} palet · ödeme sipariş bitince`):`${y.adet} palet · +₺${fmt(y.gelir)} kasaya girdi`")
R("s:`${o.adet} palet kereste · ₺${fmt(o.fiyat)} / palet`", "s:`${o.adet} palet kereste · ${o.ihr?'€'+fmt(o.adet*o.fiyatD)+' ihracat':'toplam ₺'+fmt(o.adet*o.fiyat)}${o.rakip?' · rakip teklif verdi':''}`")
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok14')
