# v1.7 oyuncu notları: vardiya düzeni (1, 2 ya da 3 vardiya = 7/24), toplu siparişte kalan miktar,
# oyun tesisten başlar, Yönetim yazıları kaymaz, "Not al" yerine 10× test hızı düğmesi, baştan tır kiralanabilir
# (Süleymanpaşa Tır Kiralama), otomatik besleme besleme alanını dolu tutar, bant seviyesi tesiste de görünür,
# Filo'daki market kartı kalktı (market sol menüde), muhasebede bugün / dün / 7 gün / 30 gün
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# ---------- 1: vardiya düzeni ----------
R("  bantSv:[{palet:10},", r"""  // vardiya düzeni (v1.7): bant her vardiyada aynı hızda çalışır. Ek vardiya ekibi maaş ister, gece ekibi gece zammıyla.
  // ZOR OYUN: üretim 2-3 katına çıkar ama satılamayan palet depoyu doldurur, tomruk ve elektrik de 2-3 kat gider.
  vardiyaDuzen:[{ad:'1 vardiya',bas:8,bit:16,maas:0},{ad:'2 vardiya',bas:8,bit:24,maas:150000},{ad:'3 vardiya (7/24)',bas:0,bit:24,maas:340000}],
  bantSv:[{palet:10},""")
R(" if(S)bantUygula(); // kayıt yüklendiyse (BANT0 tanımlandıktan sonra)",
  r""" const vIdx=()=>Math.max(1,Math.min(3,(S&&S.vardiyaN)||1));
 function vUygula(){const V=AYAR.vardiyaDuzen[vIdx()-1];AYAR.vardiya=[V.bas,V.bit]}
 const vardMaas=()=>AYAR.vardiyaDuzen[vIdx()-1].maas;
 const s2=n=>String(n%24).padStart(2,'0');
 const vYaz=()=>AYAR.vardiya[1]-AYAR.vardiya[0]>=24?'7/24 · 24 saat':`${s2(AYAR.vardiya[0])}:00–${s2(vSon())}:00`;
 if(S){bantUygula();vUygula()} // kayıt yüklendiyse (BANT0 tanımlandıktan sonra)""")
R(" const vSon=()=>AYAR.vardiya[1]+(S&&S.mesaiGun===ZG().d?AYAR.mesai.saat:0);",
  " const vSon=()=>AYAR.vardiya[1]+(S&&S.mesaiGun===ZG().d&&vIdx()===1?AYAR.mesai.saat:0);")
R("function mesaiBaslat(){const M=AYAR.mesai,d=ZG().d;if(!S.mesai||", "function mesaiBaslat(){const M=AYAR.mesai,d=ZG().d;if(!S.mesai||vIdx()>1||")
R("ek=M.saat*AYAR.bantPaletVardiya/(AYAR.vardiya[1]-AYAR.vardiya[0]);", "ek=M.saat*AYAR.bantPaletVardiya/8;")
R("S.prog+=dm*AYAR.bantPaletVardiya/((AYAR.vardiya[1]-AYAR.vardiya[0])*60);", "S.prog+=dm*AYAR.bantPaletVardiya/(8*60);")
R("if(b==='vardiya')msg('Vardiya bitti (16:00), bant yarın 08:00\\'de başlar')",
  "if(b==='vardiya')msg(`Vardiya bitti (${s2(vSon())}:00), bant yarın ${s2(AYAR.vardiya[0])}:00'da başlar`)")
R("vardiya:'Vardiya dışı (08:00–16:00)'", "vardiya:`Vardiya dışı (${vYaz()})`")
R("<dt>Vardiya</dt><dd>${AYAR.vardiya[0]}:00–${AYAR.vardiya[1]}:00</dd>", "<dt>Vardiya</dt><dd>${AYAR.vardiyaDuzen[vIdx()-1].ad} · ${vYaz()}</dd>")
R("{const bm=bantMaas();if(bm)pl('maas',-bm*dm/(AYAR.ayGun*1440))}", "{const bm=bantMaas()+vardMaas();if(bm)pl('maas',-bm*dm/(AYAR.ayGun*1440))}")
R("...(bantMaas()?[[`Bant ekibi ek maaş (seviye ${S.bantSv})`,bantMaas()]]:[]),",
  "...(bantMaas()?[[`Bant ekibi ek maaş (seviye ${S.bantSv})`,bantMaas()]]:[]),...(vardMaas()?[[`Ek vardiya ekipleri (${AYAR.vardiyaDuzen[vIdx()-1].ad})`,vardMaas()]]:[]),")
R("  bantSeviye:()=>(S.bantSv||1),", r"""  bantSeviye:()=>(S.bantSv||1),
  vardiyaBilgi(){const V=AYAR.vardiyaDuzen[vIdx()-1];return{n:vIdx(),ad:V.ad,saat:vYaz(),gunluk:Math.round(AYAR.bantPaletVardiya*(V.bit-V.bas)/8),maas:V.maas}},
  vardiyaAyar(n){n=Math.max(1,Math.min(3,n|0));if(n===vIdx())return true;const V=AYAR.vardiyaDuzen[n-1];S.vardiyaN=n;vUygula();if(n>1)S.mesai=false;
   msg(n===1?'Tek vardiyaya dönüldü: bant 08:00–16:00 çalışır':`${V.ad}: bant ${vYaz()} çalışır · ek maaş ayda ₺${f(V.maas)}`);kaydet();ciz();emit('bant',S.bant);return true},
  bantSonraki(){const n=S.bantSv||1,L=AYAR.bantSv[n];if(!L)return'Bant en yüksek seviyede.';const h=hedefListe(L.hedef);
   return h.tamam?`Seviye ${n+1}: vardiyada ${L.palet} palet · ₺${f(L.fiyat)} · ek maaş ₺${f(L.maas)}/ay, +${L.kw} kW.`:`Seviye ${n+1} kilitli (vardiyada ${L.palet} palet, ₺${f(L.fiyat)}). Gereken: ${h.r.map(x=>`${x.ad} (${x.h>=1e5?'%'+Math.floor(Math.min(1,x.v/x.h)*100):Math.min(x.v,x.h)+'/'+x.h})`).join(', ')}.`},
  bantDugme(){const n=S.bantSv||1,L=AYAR.bantSv[n];if(!L)return'';const ok=hedefListe(L.hedef).tamam;return`<button class="go" id="tBant" ${ok?'':'disabled'}>${ok?`Bandı yükselt · seviye ${n+1} · ₺${f(L.fiyat)}`:`Seviye ${n+1} kilitli · önce hedef`}</button>`},""")
# İnsan kaynakları kartında vardiya seçimi
R("<dt>Bant ekibi</dt><dd>${isci} kişi · ${AYAR.vardiya[0]}:00–${vSon()}:00</dd>",
  "<dt>Bant ekibi</dt><dd>${isci+(vIdx()-1)*4} kişi · ${vYaz()}</dd>")
R("   <div class=\"sw\">Her gün fazla mesai<button data-y=\"mesai\" aria-pressed=\"${!!S.mesai}\" aria-label=\"Fazla mesai\"></button></div>",
  r"""   <h3 style="margin:10px 0 2px;font-size:13px">Vardiya düzeni</h3><div class="seg">${AYAR.vardiyaDuzen.map((v,i)=>`<button data-y="vard${i+1}" class="${vIdx()===i+1?'on':''}">${v.ad}</button>`).join('')}</div>
   <p>Bant her vardiyada ${AYAR.bantPaletVardiya} palet üretir. 2 vardiya (08:00–24:00) ayda +₺${f(AYAR.vardiyaDuzen[1].maas)}, 3 vardiya (7/24) ayda +₺${f(AYAR.vardiyaDuzen[2].maas)} maaş ister (gece zammı dahil). Tomruk ve elektrik de üretimle artar; satamayacağın palet depoyu doldurur.</p>
   ${vIdx()>1?'<p>Birden çok vardiyada fazla mesai yok.</p>':`<div class="sw">Her gün fazla mesai<button data-y="mesai" aria-pressed="${!!S.mesai}" aria-label="Fazla mesai"></button></div>`}""")
R("   <p>Vardiya ${M.saat} saat uzar,", "   ${vIdx()>1?'':`<p>Vardiya ${M.saat} saat uzar,")
R("Satamayacağın palet için mesai zarar.</p></div>`;", "Satamayacağın palet için mesai zarar.</p>`}</div>`;")
R("if(b.dataset.y){if(b.dataset.y==='bant')CORE.bantYukselt();", "if(b.dataset.y){if(b.dataset.y==='bant')CORE.bantYukselt();if(b.dataset.y.startsWith('vard'))CORE.vardiyaAyar(+b.dataset.y.slice(4));")
# genel müdür: ilk adım tesiste, vardiya anlatımı, 10× düğmesi
R("{t:()=>`Hoş geldin! Ben genel müdürün. <b>${CORE.S().sirket}</b> bugün işe başlıyor. Önce tesisimize bakalım: soldaki <b>Tesis</b>e dokun.`,hl:()=>q('#rail [data-s=tesis]'),done:'scr:tesis'},",
  "{t:()=>`Hoş geldin! Ben genel müdürün. <b>${CORE.S().sirket}</b> bugün işe başlıyor. Oyuna Tekirdağ'daki tesisimizden başlıyoruz.`,ok:'Başla'},")
R("{t:'Burası kiralık tesisimiz. Bant 1 sabah 08:00 ile 16:00 arası çalışır, vardiyada 10 palet kereste üretir.",
  "{t:'Burası kiralık tesisimiz. Bant 1 şimdilik tek vardiya, 08:00–16:00 çalışır ve vardiyada 10 palet kereste üretir. Yönetim > İnsan kaynaklarından 2 ya da 3 vardiyaya (7/24) geçebilirsin, ama her ekip maaş ister.")
R("Beklemek istemezsen <b>✎ Not al</b> panelindeki test hızı zamanı hızlandırır.", "Beklemek istemezsen sağ alttaki <b>10×</b> düğmesi zamanı hızlandırır.")

# ---------- 2: toplu siparişte kalan miktar (kart, harita etiketi) ----------
R("return o?`<div class=\"ord\"><b>${o.buyuk?'Büyük sipariş':'Sipariş'} · ${(o.teslim||0)+o.adet} palet kereste</b><span>${ordSpan(o)}</span></div>`",
  "return o?`<div class=\"ord\"><b>${o.buyuk?'Büyük sipariş':'Sipariş'} · ${o.teslim?`kalan ${o.adet} / ${o.teslim+o.adet}`:o.adet} palet kereste</b>${o.teslim?`<div class=\"lvl\"><i style=\"width:${Math.round(o.teslim/(o.teslim+o.adet)*100)}%\"></i></div>`:''}<span>${ordSpan(o)}</span></div>`")
R("<small class=\"o\">Sipariş · ${o.adet} palet · ${ordKisa(o)}</small>", "<small class=\"o\">Sipariş · ${o.teslim?`kalan ${o.adet}/${o.teslim+o.adet}`:o.adet} palet · ${ordKisa(o)}</small>")

# ---------- 3: oyun tesisten başlar (yeni oyunda ve açılışta) ----------
R("const gmBasla=()=>{const S=CORE.S();gmStart(S&&S.gi!=null?S.gi:0)};if(CORE.hazir)setTimeout(gmBasla,1200);else CORE.on.basla=()=>{sehirListe();setTimeout(gmBasla,600)};",
  "const gmBasla=()=>{const S=CORE.S();gmStart(S&&S.gi!=null?S.gi:0)};const tesisteBasla=()=>{if(!tesisAcik)goScr('tesis')};if(CORE.hazir){setTimeout(gmBasla,1200);setTimeout(tesisteBasla,700)}else CORE.on.basla=()=>{sehirListe();setTimeout(gmBasla,600);setTimeout(tesisteBasla,200)};")

# ---------- 5 + 6: yazı kaymaları, 10× düğmesi ----------
R("</style></head><body>", r"""/* v1.7: kartlarda iki sütun eşit paylaşır, uzun yazı alt satıra geçer (Yönetim, Market firma kartları) */
.tile dl{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr)}.tile dd{overflow-wrap:anywhere}
.tile .seg button{padding:0 4px}
.muh{width:100%;border-collapse:collapse;font-size:12px;margin-top:6px}.muh th{font-weight:400;color:var(--mut);text-align:end;padding:0 0 2px 4px}.muh td{padding:3px 0 3px 4px;border-top:1px solid var(--ln);text-align:end;font-weight:500;white-space:nowrap}.muh th:first-child,.muh td:first-child{text-align:start;font-weight:400;color:var(--mut);padding-left:0}.muh .up{color:#0f8a4f}.muh .dn{color:var(--a)}
@media (max-height:430px){.muh{font-size:9px}}
</style></head><body>""")
R("  const b=document.createElement('button');b.id='notBtn';b.textContent='✎ Not al';document.body.appendChild(b);\n  const p=document.createElement('aside');p.id='notP';p.hidden=true;document.body.appendChild(p);\n  b.onclick=()=>{p.hidden=!p.hidden;api.ciz()};",
  r"""  // v1.7: "Not al" kalktı; yerine test için 10× hız düğmesi (kaydedilmez, sayfa açılınca normal hız)
  const b=document.createElement('button');b.id='notBtn';b.className='hiz';b.textContent='10×';b.setAttribute('aria-pressed','false');b.setAttribute('aria-label','Zamanı 10 kat hızlandır');document.body.appendChild(b);
  const p=document.createElement('aside');p.id='notP';p.hidden=true;document.body.appendChild(p);
  b.onclick=()=>{api.carpan=api.carpan>1?1:10;const a=api.carpan>1;b.setAttribute('aria-pressed',a);b.textContent=a?'10× açık':'10×';msg(a?'Test hızı açık: zaman ve araçlar 10 kat hızlı':'Normal hız')};""")
R("#notBtn{position:fixed;", "#notBtn.hiz{top:auto!important;bottom:calc(max(32px,calc(env(safe-area-inset-bottom) + 26px)) + 62px)!important;right:max(10px,env(safe-area-inset-right))!important;min-width:54px;background:#16191d}#notBtn.hiz[aria-pressed=true]{background:#e3141b}\n@media (max-height:430px){#notBtn.hiz{bottom:calc(max(18px,calc(env(safe-area-inset-bottom) + 14px)) + 34px)!important;min-width:40px}}\n#notBtn{position:fixed;")
# kaydı silme artık Ayarlar'da
R("<button class=\"btn\" data-a=\"gmreset\">İpuçlarını baştan başlat</button>')],",
  "<button class=\"btn\" data-a=\"gmreset\">İpuçlarını baştan başlat</button>')+T('Kayıt','<p>Oyun bu cihazda otomatik kaydedilir.</p><button class=\"btn sec\" data-f=\"sifirla\">Yeni oyun (kaydı sil)</button>')],")
R("else if(f==='era')setEra(1);", "else if(f==='sifirla'){if(confirm('Kayıt silinsin mi? Oyun baştan başlar.')){localStorage.removeItem('lojistik_kayit');location.reload()}}else if(f==='era')setEra(1);")

# ---------- 7: baştan tır kiralanabilen yerel firma (pahalı) ----------
R("    not:'Büyük ve güvenilir, pahalı. Tır kiralar.',hedef:{teslim:10}}],",
  r"""    not:'Büyük ve güvenilir, pahalı. Tır kiralar.',hedef:{teslim:10}},
   // v1.7: baştan tır kiralanabilsin. ZOR OYUN: Marmara'dan pahalı (₺4.200/gün, 10 gün peşin ₺42.000), tek tır, %88 zamanında
   {id:'suleyman',ad:'Süleymanpaşa Tır Kiralama',sehir:'Tekirdağ',guven:.88,minGun:10,kmUcret:32,yukKap:20,arac:{tur:'mazotlu tır',kap:20,gunluk:4200,adet:1},
    not:'Küçük yerel filo, baştan tır kiralar. Pahalı ve tek tırı var.'}],""")

# ---------- 8: otomatik besleme besleme alanını dolu tutar ----------
R("if(S.otoBesle&&!S.aktarim&&S.besleme<6&&S.tomruk>=AYAR.tomrukPalet)api.aktar(true);",
  "if(S.otoBesle&&!S.aktarim&&S.besleme<=AYAR.beslemeKap-4&&S.tomruk>=AYAR.tomrukPalet)api.aktar(true);")
R("Otomatik besleme açık: besleme alanı azalınca dozer tomruğu kendisi taşır. Beklemek istemezsen <b>Hammadde</b> kartında <b>Banda tomruk aktar</b>a bas.',done:'aktarim'},",
  "Otomatik besleme açık: besleme alanında yer açılınca dozer tomruğu kendisi taşır, elle bir şey yapman gerekmez.',ok:'Anladım'},")

# ---------- 12: Filo'daki market kartı kalktı (market sol menüde) ----------
R("""return araclar+fis+`<div class="tile wide"><h3>Araç marketi</h3><p>Tır, dorse ve kamyon satın al ya da nakliye firmalarından kirala. Firmaların güvenilirliği ve "taşımayı firmaya ver" ücretleri de orada.</p><button class="btn" data-go="market">Markete git</button></div>`},""",
  "return araclar+fis},")

# ---------- 14: muhasebe: bugün, dün, 7 gün, 30 gün ----------
R("  const mu=`<div class=\"tile\"><h3>Muhasebe</h3>", r"""  const G31=api.gunler(31),bugG=G31.slice(-1),gecG=G31.slice(0,-1),kf=x=>{const a=Math.abs(x),t=a>=1e6?(a/1e6).toFixed(a>=1e7?0:1).replace('.',',')+' M':a>=1e4?Math.round(a/1e3)+' bin':f(a);return(x<0?'−':'')+'₺'+t};
  const satir=(ad,L)=>{const gel=L.reduce((a,g)=>a+sum(g.gel),0),gid=L.reduce((a,g)=>a+sum(g.gid),0);return`<tr><td>${ad}</td><td class="up">${kf(gel)}</td><td class="dn">${kf(gid)}</td><td class="${gel-gid<0?'dn':'up'}">${kf(gel-gid)}</td></tr>`};
  const muhT=`<table class="muh"><tr><th>Dönem</th><th>Gelir</th><th>Gider</th><th>Net</th></tr>${satir('Bugün',bugG)}${satir('Dün',gecG.slice(-1))}${satir('7 gün',gecG.slice(-7))}${satir('30 gün',gecG.slice(-30))}</table>`;
  const mu=`<div class="tile" style="grid-column:span 2"><h3>Muhasebe</h3>""")
R("<dt>Son 7 gün gelir</dt><dd class=\"up\">₺${f(gel7)}</dd><dt>Son 7 gün gider</dt><dd class=\"dn\">₺${f(gid7)}</dd><dt>Net</dt><dd class=\"${gel7-gid7<0?'dn':'up'}\">${sg(gel7-gid7)}</dd></dl><button class=\"btn sec\" data-go=\"banka\">Banka</button></div>`;",
  "</dl>${muhT}<button class=\"btn sec\" data-go=\"banka\">Banka</button></div>`;")

open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch16 tamam')
