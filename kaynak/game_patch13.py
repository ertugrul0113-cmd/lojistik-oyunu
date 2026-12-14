# v1.4: oyuncu notları paketi
# sipariş serisi (araç sipariş bitene kadar gidip gelir, ödeme sonda tek sefer), büyük siparişler,
# üretim bandı seviyesi, otomatik tomruk tedariki, otomatik besleme varsayılan açık, dozer hızlı,
# başlangıç kasası düşük, nakliye firması tırı ayrı renk, yol haberleri dakikayla, firma kartı yazısı küçük
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# --- ayarlar ---
R("baslangicKasa:184250,", "baslangicKasa:125000,")
R("<b id=\"kasa\">₺184.250</b>", "<b id=\"kasa\">₺125.000</b>")
R("beslemeKap:16, aktarSure:20,", "beslemeKap:16, aktarSure:10,")
R("  // nakliye firmaları: şoförlü araç kiralama", r"""  // büyük sipariş (v1.4): toplu, primli; son teslim = adet/gunPalet + ekGun gün. Ödeme sipariş bitince tek sefer.
  buyukSiparis:{olasilik:.3,adetler:[40,60,80,120],prim:[1.2,1.3],gunPalet:8,ekGun:2},
  // üretim bandı seviyeleri (v1.4): her seviye vardiyada +4 palet, bant ekibine maaş ve elektrik ekler. ZOR OYUN: ~6 ayda öder, hedefle açılır.
  bantSv:[{palet:10},{palet:14,fiyat:1200000,maas:30000,kw:14,hedef:{teslim:30}},{palet:18,fiyat:2000000,maas:30000,kw:14,hedef:{teslim:60,ciro:5000000}}],
  // otomatik tomruk tedariki (v1.4): saha eşiğin altına düşünce tır kendiliğinden sipariş edilir; tedarikçi sözleşme farkı alır
  otoTomruk:{esik:24,fark:.04},
  // nakliye firmaları: şoförlü araç kiralama""")
R("besleme:0,otoBesle:false,", "besleme:0,otoBesle:true,")

# --- bant seviyesi ---
R("const evMi=a=>a&&a.tur==='elektrikli tır';", r"""const evMi=a=>a&&a.tur==='elektrikli tır';
 // üretim bandı seviyesi: AYAR'daki bant değerlerini kayıttaki seviyeye göre ayarlar (panel ve tesis de AYAR'ı okur)
 const BANT0={kw:AYAR.enerji.bantKW};
 function bantUygula(){const L=AYAR.bantSv,n=Math.min(L.length,(S&&S.bantSv)||1);AYAR.bantPaletVardiya=L[n-1].palet;AYAR.enerji.bantKW=BANT0.kw+L.slice(1,n).reduce((a,x)=>a+x.kw,0)}
 if(S)bantUygula(); // kayıt yüklendiyse (BANT0 tanımlandıktan sonra)
 const bantMaas=()=>AYAR.bantSv.slice(1,(S&&S.bantSv)||1).reduce((a,x)=>a+x.maas,0);
 // sipariş: yolda olmayan kalan palet
 const sipKalan=o=>o.adet-S.yolda.filter(y=>y.sip===o.id&&!y.teslim).reduce((a,y)=>a+y.adet,0);""")
R("if(n)pl('maas',-n*dm/(AYAR.ayGun*1440));", "if(n)pl('maas',-n*dm/(AYAR.ayGun*1440));{const bm=bantMaas();if(bm)pl('maas',-bm*dm/(AYAR.ayGun*1440))}")
R("...((S.rampa||1)>=2?[['Rampa 2 forklift operatörü',AYAR.rampaMaas]]:[]),", "...((S.rampa||1)>=2?[['Rampa 2 forklift operatörü',AYAR.rampaMaas]]:[]),...(bantMaas()?[[`Bant ekibi ek maaş (seviye ${S.bantSv})`,bantMaas()]]:[]),")
R("  aracOz,\n", r"""  aracOz,
  bantSeviye:()=>(S.bantSv||1),
  bantYukselt(){const n=(S.bantSv||1),L=AYAR.bantSv[n];if(!L){msg('Bant en yüksek seviyede');return false}if(!hedefListe(L.hedef).tamam){msg('Bant seviyesi kilitli: önce hedefi tamamla');return false}
   if(!api.harca(L.fiyat,`Üretim bandı seviye ${n+1}`))return false;S.bantSv=n+1;bantUygula();msg(`Üretim bandı seviye ${n+1}: vardiyada ${L.palet} palet · ek maaş ayda ₺${f(L.maas)} · bant ${f(AYAR.enerji.bantKW)} kW çeker`);kaydet();ciz();emit('bant',S.bant);return true},
  bantHTML(){const n=(S.bantSv||1),L=AYAR.bantSv[n],cur=AYAR.bantSv[n-1],hl=r=>`<ul class="goal">${r.map(x=>`<li class="${x.v>=x.h?'ok':''}">${x.v>=x.h?'✓':'○'} ${x.ad} (${x.h>=1e5?'%'+Math.floor(Math.min(1,x.v/x.h)*100):Math.min(x.v,x.h)+'/'+x.h})</li>`).join('')}</ul>`;
   if(!L)return`<div class="tile"><h3>Üretim bandı · seviye ${n}</h3><dl><dt>Vardiyada</dt><dd>${cur.palet} palet</dd></dl><p>En yüksek seviye.</p></div>`;const h=hedefListe(L.hedef);
   return`<div class="tile${h.tamam?'':' lock'}"><h3>Üretim bandı · seviye ${n} → ${n+1}</h3><dl><dt>Vardiyada</dt><dd>${cur.palet} → <b>${L.palet} palet</b></dd><dt>Tomruk</dt><dd>günde ${f(L.palet*AYAR.tomrukPalet)} ton</dd><dt>Ek maaş</dt><dd>₺${f(L.maas)} / ay</dd><dt>Elektrik</dt><dd>+${L.kw} kW çalışırken</dd><dt>Fiyat</dt><dd>₺${f(L.fiyat)}</dd></dl><p>Bant hızlanır ama tomruk, depo ve araçlar da yetişmeli.</p>${h.tamam?`<button class="btn" data-y="bant">Seviye ${n+1} · ₺${f(L.fiyat)}</button>`:hl(h.r)}</div>`},
""")

# --- otomatik tomruk tedariki ---
R("  tomrukSiparis(){const b=AYAR.tomrukTir*AYAR.tomrukTon;", "  tomrukSiparis(oto){const b=Math.round(AYAR.tomrukTir*AYAR.tomrukTon*(oto?1+AYAR.otoTomruk.fark:1));")
R("hareket(`Tomruk siparişi (${AYAR.tomrukTir} ton)`,-b,'tomruk');", "hareket(`Tomruk siparişi (${AYAR.tomrukTir} ton)${oto?' · otomatik tedarik':''}`,-b,'tomruk');")
R("  otoBesle(v){", "  otoTomrukAyar(v){S.otoTomruk=!!v;msg(v?`Otomatik tedarik açık: sahada ${AYAR.otoTomruk.esik} tondan az tomruk kalınca tır sipariş edilir (tedarikçi %${Math.round(AYAR.otoTomruk.fark*100)} fark alır)`:'Otomatik tedarik kapalı');kaydet();emit('tomrukSiparis');return S.otoTomruk},\n  otoBesle(v){")
R("   if(S.otoBesle&&!S.aktarim&&S.besleme<6&&S.tomruk>=AYAR.tomrukPalet)api.aktar(true);",
  r"""   if(S.otoBesle&&!S.aktarim&&S.besleme<6&&S.tomruk>=AYAR.tomrukPalet)api.aktar(true);
   if(S.otoTomruk){const yol=S.tomrukYolda.reduce((a,x)=>a+x.ton,0),b=Math.round(AYAR.tomrukTir*AYAR.tomrukTon*(1+AYAR.otoTomruk.fark));if(S.tomruk+yol<AYAR.otoTomruk.esik&&S.tomruk+yol+AYAR.tomrukTir<=AYAR.sahaKap){if(S.kasa>=b){S.otoTUyari=0;api.tomrukSiparis(true)}else if(!S.otoTUyari){S.otoTUyari=1;msg('Otomatik tedarik: kasa tomruğa yetmiyor, sipariş verilemedi')}}}
   seriIsle();""")

# --- büyük sipariş ---
R("  if(!c)return null;const adet=k?8:[5,6,8,10,10,12][Math.floor(Math.random()*6)];const zaman=c.km/70/3*60;\n  const o={id:S.sid++,k:c.k,n:c.n,adet,fiyat:Math.round(c.fiyat*(1.06+Math.random()*.12)/10)*10,son:T()+AYAR.siparisSure};",
  "  if(!c)return null;const B=AYAR.buyukSiparis,buyuk=!k&&(S.teslimSayisi||0)>=3&&Math.random()<B.olasilik&&!S.siparisler.some(o=>o.buyuk);const adet=k?8:buyuk?B.adetler[Math.floor(Math.random()*B.adetler.length)]:[5,6,8,10,10,12][Math.floor(Math.random()*6)];\n  const o={id:S.sid++,k:c.k,n:c.n,adet,top:adet,fiyat:Math.round(c.fiyat*(buyuk?B.prim[0]+Math.random()*(B.prim[1]-B.prim[0]):1.06+Math.random()*.12)/10)*10,son:T()+(buyuk?(Math.ceil(adet/B.gunPalet)+B.ekGun)*1440:AYAR.siparisSure),birikim:0,teslim:0};if(buyuk)o.buyuk=true;")
R("if(o)msg(`Yeni sipariş: ${o.n} · ${o.adet} palet kereste · ₺${f(o.fiyat)}/palet`)}",
  "if(o)msg(`${o.buyuk?'Büyük sipariş':'Yeni sipariş'}: ${o.n} · ${o.adet} palet kereste · toplam ₺${f(o.adet*o.fiyat)}${o.buyuk?` · ${Math.round((o.son-t)/1440)} gün içinde`:''}`)}")

# teklif: siparişin yolda olmayan kalanı; zorunlu araç (seri)
R("teklif(k,km,donus){const o=api.siparis(k),a=donus?aracDonus(k,km):aracBos(km),kap=a?a.kap:10;const fiyat=o?o.fiyat:sehirFiyat(k);const adet=Math.min(kap,o?o.adet:kap,S.depo);",
  "teklif(k,km,donus,aid){const o0=api.siparis(k),o=o0&&sipKalan(o0)>0?o0:null,a=aid?S.araclar.find(x=>x.id===aid&&!S.yolda.some(y=>y.arac===aid)):donus?aracDonus(k,km):aracBos(km),kap=a?a.kap:10;const fiyat=o?o.fiyat:sehirFiyat(k);const adet=Math.min(kap,o?sipKalan(o):kap,S.depo);")
R("gonder(k,n,km,donus){const tk=api.teklif(k,km,donus);", "gonder(k,n,km,donus,aid){const tk=api.teklif(k,km,donus,aid);")
R("firmaTeklif(k,km,id){const F=firma(id),o=api.siparis(k),", "firmaTeklif(k,km,id){const F=firma(id),o0=api.siparis(k),o=o0&&sipKalan(o0)>0?o0:null,")
R("const adet=Math.min(F.yukKap,o?o.adet:F.yukKap,S.depo);", "const adet=Math.min(F.yukKap,o?sipKalan(o):F.yukKap,S.depo);")

# teslim: sipariş seferinin geliri birikir, sipariş bitince tek seferde ödenir
R("if(y.firma)S.firmaIs[y.firma]=(S.firmaIs[y.firma]||0)+1;hareket(`${y.n} teslimatı (${y.adet} palet)${y.firma?' · '+firma(y.firma).ad:''}`,y.gelir,'satis');S.teslimSayisi++;S.ciro=(S.ciro||0)+y.gelir;acilisKontrol();\n     if(y.sip){const o=S.siparisler.find(x=>x.id===y.sip);if(o){o.adet-=y.adet;if(o.adet<=0)S.siparisler=S.siparisler.filter(x=>x!==o)}}",
  "if(y.firma)S.firmaIs[y.firma]=(S.firmaIs[y.firma]||0)+1;const so=y.sip&&S.siparisler.find(x=>x.id===y.sip);S.teslimSayisi++;\n     if(so){so.birikim=(so.birikim||0)+y.gelir;so.teslim=(so.teslim||0)+y.adet;so.adet-=y.adet;y.sipTop=so.teslim+Math.max(0,so.adet);if(so.adet<=0){S.siparisler=S.siparisler.filter(x=>x!==so);hareket(`${so.n} siparişi tamamlandı (${so.teslim} palet)`,so.birikim,'satis');S.ciro=(S.ciro||0)+so.birikim;y.sipOdendi=so.birikim;emit('siparis',null)}}\n     else{hareket(`${y.n} teslimatı (${y.adet} palet)${y.firma?' · '+firma(y.firma).ad:''}`,y.gelir,'satis');S.ciro=(S.ciro||0)+y.gelir}acilisKontrol();")
R("msg(`${y.n} teslim edildi: +₺${f(y.gelir)} · araç geri dönüyor",
  "msg(`${y.n} teslim edildi: ${y.sip?(y.sipOdendi?`sipariş tamamlandı, +₺${f(y.sipOdendi)} ödendi`:`${y.adet} palet · sipariş ${y.sipTop?(y.sipTop-((S.siparisler.find(x=>x.id===y.sip)||{}).adet||0))+'/'+y.sipTop:''} · ödeme sipariş bitince`):'+₺'+f(y.gelir)} · araç geri dönüyor")
# süresi dolan sipariş: teslim edilen kısım kesintiyle ödenir
R("S.siparisler=S.siparisler.filter(x=>x!==o);msg(`${o.n} siparişi zamanında karşılanmadı, iptal oldu`);emit('siparis',null)}",
  "S.siparisler=S.siparisler.filter(x=>x!==o);if(o.birikim>0){const od=Math.round(o.birikim*(1-AYAR.gecIndirim));hareket(`${o.n} siparişi yarım kaldı: ${o.teslim} palet ödendi (%${Math.round(AYAR.gecIndirim*100)} kesinti)`,od,'satis');S.ciro=(S.ciro||0)+od;msg(`${o.n} siparişi süresinde bitmedi: teslim edilen ${o.teslim} palet için ₺${f(od)} ödendi`)}else msg(`${o.n} siparişi zamanında karşılanmadı, iptal oldu`);emit('siparis',null)}")

# seri: araç dönünce sipariş bitmediyse depo yetince yeniden yüklenip gider
R("if(e>=2&&!(y.donus&&t<y.donus.geldi+y.donus.bek)){S.yolda=S.yolda.filter(x=>x!==y);",
  "if(e>=2&&!(y.donus&&t<y.donus.geldi+y.donus.bek)){S.yolda=S.yolda.filter(x=>x!==y);{const so=y.sip&&!y.firma&&S.siparisler.find(x=>x.id===y.sip),a=S.araclar.find(x=>x.id===y.arac);if(so&&a&&a.seriDur!==so.id&&sipKalan(so)>0){S.seri=(S.seri||[]).filter(x=>x.arac!==a.id);S.seri.push({arac:a.id,sip:so.id,k:y.k,n:y.n,km:y.km})}}")
R("function donusTeklif(k,km,a){", r"""function seriIsle(){if(!S.seri||!S.seri.length)return;for(const r of S.seri.slice()){const o=S.siparisler.find(x=>x.id===r.sip),a=S.araclar.find(x=>x.id===r.arac);
  if(!o||!a||S.yolda.some(y=>y.arac===a.id)||sipKalan(o)<=0||a.seriDur===o.id){S.seri=S.seri.filter(x=>x!==r);continue}
  if(S.depo>=Math.min(a.kap,sipKalan(o))){S.seri=S.seri.filter(x=>x!==r);api.gonder(r.k,r.n,r.km,false,a.id)}}}
function donusTeklif(k,km,a){""")
R("  aracDurum(a){const y=S.yolda.find(x=>x.arac===a.id);",
  "  seriDurdur(aid){const r=(S.seri||[]).find(x=>x.arac===aid);const y=S.yolda.find(x=>x.arac===aid&&x.sip);const sid=r?r.sip:y?y.sip:0;const a=S.araclar.find(x=>x.id===aid);if(!a||!sid)return false;a.seriDur=sid;S.seri=(S.seri||[]).filter(x=>x.arac!==aid);msg(`${a.ad} sipariş serisinden çıktı: bu seferden sonra tesiste kalır`);kaydet();ciz();emit('filo');return true},\n  seriMi:aid=>{const r=(S.seri||[]).find(x=>x.arac===aid);if(r)return r;const y=S.yolda.find(x=>x.arac===aid&&x.sip&&!x.firma),a=S.araclar.find(x=>x.id===aid);return y&&a&&a.seriDur!==y.sip&&S.siparisler.some(o=>o.id===y.sip)?{sip:y.sip,n:y.n,yolda:1}:null},\n  aracDurum(a){const y=S.yolda.find(x=>x.arac===a.id);{const r=!y&&(S.seri||[]).find(x=>x.arac===a.id);if(r){const o=S.siparisler.find(x=>x.id===r.sip);if(o)return{t:`Sipariş serisi → ${r.n} · depoda ${Math.min(a.kap,sipKalan(o))} palet bekleniyor (${S.depo} var)`,c:'y'}}}")
# filo kartı: seri bilgisi ve durdur
R("</dl>${a.kiralik?`<button class=\"btn sec\" data-f=\"iade:${a.id}\"",
  "</dl>${api.seriMi(a.id)?`<p>Sipariş serisinde: ${api.seriMi(a.id).n} siparişi bitene kadar gidip gelir.</p><button class=\"btn sec\" data-f=\"seri:${a.id}\">Seriyi durdur</button>`:''}${a.kiralik?`<button class=\"btn sec\" data-f=\"iade:${a.id}\"")
R("else if(f.startsWith('iade:')){CORE.iade(+f.slice(5))}", "else if(f.startsWith('iade:')){CORE.iade(+f.slice(5))}else if(f.startsWith('seri:')){CORE.seriDurdur(+f.slice(5))}")
# yönetim satış kartı: toplam
R("return`<dt>${o.n}</dt><dd>${o.adet} palet · ₺${f(o.fiyat)} ·", "return`<dt>${o.n}${o.buyuk?' · büyük':''}</dt><dd>${o.teslim?o.teslim+'/'+(o.teslim+o.adet):o.adet} palet · toplam ₺${f((o.adet+(o.teslim||0))*o.fiyat)} ·")
# yönetim: bant seviyesi kartı
R("yonetim:['Yönetim','Tesisteki yönetim binası',()=>(CORE.hazir?CORE.yonetimHTML():'')+", "yonetim:['Yönetim','Tesisteki yönetim binası',()=>(CORE.hazir?CORE.yonetimHTML()+CORE.bantHTML():'')+")
R("if(b.dataset.y){if(b.dataset.y==='mesai')", "if(b.dataset.y){if(b.dataset.y==='bant')CORE.bantYukselt();if(b.dataset.y==='mesai')")

# --- şehir kartı: sipariş toplamı, sefer başına gelir gösterilmez ---
R("return o?`<div class=\"ord\"><b>Sipariş · ${o.adet} palet kereste</b><span>₺${fmt(o.fiyat)} / palet · ${ordDurum(o)}</span></div>`",
  "return o?`<div class=\"ord\"><b>${o.buyuk?'Büyük sipariş':'Sipariş'} · ${(o.teslim||0)+o.adet} palet kereste</b><span>${ordSpan(o)}</span></div>`")
R("function ordDurum(o){", "function ordSpan(o){const top=(o.teslim||0)+o.adet;return`toplam ₺${fmt(top*o.fiyat)}${o.teslim?` · ${o.teslim}/${top} teslim`:''} · ${ordDurum(o)}`}\nfunction ordDurum(o){")
R("if(o&&sp)sp.innerHTML=`₺${fmt(o.fiyat)} / palet · ${ordDurum(o)}`", "if(o&&sp)sp.innerHTML=ordSpan(o)")
R("<dt>Fiyat</dt><dd>₺${fmt(tk.fiyat)} / palet${tk.o?' · sipariş':' · pazar'}</dd><dt>Teslimde gelir</dt><dd class=\"up\">+₺${fmt(tk.gelir)}</dd>",
  "${tk.o?`<dt>Sipariş toplamı</dt><dd class=\"up\">+₺${fmt(((tk.o.teslim||0)+tk.o.adet)*tk.fiyat)}<small style=\"display:block;color:var(--mut);font-size:11px\">sipariş bitince tek seferde ödenir · araç bitene kadar gidip gelir${tk.adet?` (~${Math.ceil(CORE.sipKalan(tk.o)/Math.max(1,tk.a?tk.a.kap:10))} sefer)`:''}</small></dd>`:`<dt>Fiyat</dt><dd>₺${fmt(tk.fiyat)} / palet · pazar</dd><dt>Teslimde gelir</dt><dd class=\"up\">+₺${fmt(tk.gelir)}</dd>`}")
R("<dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot-tk.ev.tesisTL)}</b></dd>`", "${tk.o?'':`<dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot-tk.ev.tesisTL)}</b></dd>`}`")
R("<dt>Mazot (gidiş-dönüş)</dt><dd class=\"dn\">−₺${fmt(tk.mazot)}</dd><dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot)}</b></dd>`",
  "<dt>Mazot (gidiş-dönüş)</dt><dd class=\"dn\">−₺${fmt(tk.mazot)}${tk.o?' / sefer':''}</dd>${tk.o?'':`<dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot)}</b></dd>`}`")
R("  firma,hedefListe,", "  firma,hedefListe,sipKalan:o=>sipKalan(o),")

# --- tesis kartı (harita): otomatik tedarik düğmesi ---
R("<button class=\"go sec\" data-a=\"tomruk\">", "<button class=\"go sec\" data-a=\"ototomruk\">Otomatik tedarik: ${CORE.hazir&&CORE.S().otoTomruk?'açık':'kapalı'}</button><button class=\"go sec\" data-a=\"tomruk\">")
R("if(a==='oto'){CORE.otoBesle(!CORE.S().otoBesle);showCity(sel)}", "if(a==='oto'){CORE.otoBesle(!CORE.S().otoBesle);showCity(sel)}\n if(a==='ototomruk'){CORE.otoTomrukAyar(!CORE.S().otoTomruk);showCity(sel)}")
# genel müdür: otomatik besleme açıkken adım kendiliğinden tamamlanır
R("CORE.on.teslim=()=>{gmEv('deliver');kartYenile()};", "CORE.on.teslim=()=>{gmEv('deliver');kartYenile()};CORE.on.aktarim=()=>{try{if(CORE.S().aktarim)gmEv('aktarim')}catch(x){}};")
R("Sağdaki kartta <b>Hammadde</b>ye dokun ve <b>Banda tomruk aktar</b>a bas. İstersen otomatik beslemeyi de açabilirsin.",
  "Otomatik besleme açık: besleme alanı azalınca dozer tomruğu kendisi taşır. Beklemek istemezsen <b>Hammadde</b> kartında <b>Banda tomruk aktar</b>a bas.")

# --- nakliye firması tırı ayrı renk (turuncu kabin, turuncu şeritli beyaz dorse) ---
R("const mats=owner==='us'?[OURcab,OURtr,WHITE]:", "const mats=owner==='us'?[OURcab,OURtr,WHITE]:owner==='f'?[FIRcab,WHITE,FIRcab]:")
R("const OURcab=REDM,", "const FIRcab=M(0xf28a17,{roughness:.55}),OURcab=REDM,")
R("v=addTruck(y.firma?'a':'us',", "v=addTruck(y.firma?'f':'us',")

# --- yol haberleri: yüzde yerine süre ---
R("Bolu Dağı'nda bir hafta yol çalışması var, İstanbul–Ankara yolu yaklaşık %30 yavaş.", "Bolu Dağı'nda bir hafta tünel çalışması var: İstanbul–Ankara seferi yaklaşık 40 dakika uzuyor.")
R("Doğu Anadolu'da kar var, Erzurum–Ağrı yolu yaklaşık %20 yavaş.", "Doğu Anadolu'da kar var: Erzurum–Ağrı seferi yaklaşık 10 dakika uzuyor.")

# --- market: firma kartlarında yazı küçük ---
R("   return AYAR.firmalar.map(F=>{const ac=api.firmaAcik(F.id),bos=api.firmaBosArac(F.id),A=F.arac;\n    return`<div class=\"tile${ac?'':' lock'}\">",
  "   return AYAR.firmalar.map(F=>{const ac=api.firmaAcik(F.id),bos=api.firmaBosArac(F.id),A=F.arac;\n    return`<div class=\"tile fr${ac?'':' lock'}\">")
R("<h3 style=\"margin:0\">Nakliye firmaları</h3><p style=\"margin:2px 0 0;font-size:12px;color:var(--mut)\">", "<h3 style=\"margin:0;font-size:13px\">Nakliye firmaları</h3><p style=\"margin:2px 0 0;font-size:11px;color:var(--mut)\">")
R(".mkch{", ".tile.fr h3{font-size:13px}.tile.fr p,.tile.fr dl{font-size:11px}.tile.fr dd{font-weight:400}\n.mkch{")
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok13')
