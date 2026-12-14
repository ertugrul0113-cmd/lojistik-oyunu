# v1.3: Tır ve dorse marketi. Araç tek parça: çekici (Ekonomik/Standart/Güçlü/Elektrikli) + dorse
# (Tenteli/Kapalı kasa/Frigorifik/Açık kasa/Çift dorse) alırken seçilir; kamyon ayrı satılır.
# Satın alma ve kiralama Market ekranında; Filo sadece elimizdeki araçları gösterir.
# ZOR OYUN: dorse yükle eşleşmeli (dönüş yükü), güçlü çekici çok yakar, her kendi aracın aylık bakım/sigortası var.
import os,re;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# --- ayarlar ---
R("  // nakliye firmaları: şoförlü araç kiralama",
r"""  // araç marketi (v1.3): araç = çekici + dorse (alırken seçilir, sonra değişmez); kamyon ayrı.
  // hiz: sefer süresi çarpanı (büyük = yavaş), yakit: L/km çarpanı, bakim: aylık bakım + sigorta + muayene (kendi aracında)
  market:{tirLkm:.28,
   kamyon:{ad:'Kamyon',bg:290,fiyat:95000,kap:10,hiz:1,yakit:1,bakim:6000,hedef:{teslim:10},mal:['kereste','mobilya','kâğıt','tekstil','ambalaj'],not:'10 palet, kasası kapalı ve araca bağlı. Küçük siparişler için.'},
   cekici:{eko:{ad:'Ekonomik',bg:420,fiyat:70000,hiz:1.12,yakit:.85,bakim:8000,hedef:{teslim:20,ciro:1500000},not:'Ucuz ve az yakar ama yükle yavaş: seferler %12 uzun sürer.'},
    std:{ad:'Standart',bg:480,fiyat:85000,hiz:1,yakit:1,bakim:9000,hedef:{teslim:20,ciro:1500000},not:'Dengeli. Eski "mazotlu tır" bu çekicidir.'},
    guc:{ad:'Güçlü',bg:540,fiyat:120000,hiz:.92,yakit:1.2,bakim:11000,hedef:{tir:1,ciro:2500000},not:'Seferler %8 kısa ama %20 fazla yakar. Çift dorseyi sadece bu çeker.'},
    ev:{ad:'Elektrikli',bg:490,fiyat:275000,hiz:1,yakit:1,bakim:6000,hedef:{tir:2,yat:'gunes'},not:'Mazot yok; batarya ve yolda şarj molası. Batarya 2 palet yer kaplar.'}},
   dorse:{tente:{ad:'Tenteli dorse',kisa:'Tenteli',fiyat:35000,kap:20,hiz:1,yakit:1,bakim:0,mal:['kereste','kâğıt','ambalaj','seramik'],not:'En ucuz dorse, kuru yük.'},
    kapali:{ad:'Kapalı kasa dorse',kisa:'Kapalı kasa',fiyat:45000,kap:20,hiz:1,yakit:1.03,bakim:0,mal:['kereste','mobilya','kâğıt','tekstil','ambalaj'],not:'Mobilya ve tekstil ancak kapalı kasada taşınır.'},
    frigo:{ad:'Frigorifik dorse',kisa:'Frigorifik',fiyat:95000,kap:18,hiz:1,yakit:1.12,bakim:4000,hedef:{donus:5},mal:['gıda','kereste','kâğıt','tekstil','ambalaj'],not:'Soğuk zincir: gıda sadece bununla taşınır. Soğutucu %12 fazla yakar, bakımı pahalı.'},
    acik:{ad:'Açık kasa dorse',kisa:'Açık kasa',fiyat:30000,kap:20,hiz:1,yakit:.98,bakim:0,mal:['kereste','seramik'],not:'Platform: ağır yük. Mobilya, kâğıt, tekstil taşımaz.'},
    cift:{ad:'Çift dorse',kisa:'Çift dorse',fiyat:85000,kap:40,hiz:1.2,yakit:1.45,bakim:6000,guc:1,hedef:{tir:2,ciro:3000000},mal:['kereste','kâğıt','ambalaj'],not:'İki tenteli dorse, 40 palet. Güçlü çekici ister; seferler %20 uzun, rampada iki kat yüklenir.'}}},
  // nakliye firmaları: şoförlü araç kiralama""")

# --- yardımcılar ---
R("const evMi=a=>a&&a.tur==='elektrikli tır';",
r"""const evMi=a=>a&&a.tur==='elektrikli tır';
 // --- araç marketi (v1.3): aracın çekici ve dorsesi (eski kayıtta: tır = standart + tenteli, kamyon = kapalı kasa) ---
 const MK=()=>AYAR.market;
 function aracOz(a){const M=MK();if(a&&a.tur==='kamyon'){const K=M.kamyon;return{ck:'kamyon',dk:'kasa',c:K,d:{ad:'Kapalı kasa',kisa:'Kapalı kasa',kap:K.kap,hiz:1,yakit:1,bakim:0,mal:K.mal}}}
  const ck=(a&&a.cekici)||(evMi(a)?'ev':'std'),dk=(a&&a.dorse)||'tente';return{ck,dk,c:M.cekici[ck],d:M.dorse[dk]}}
 const aracLkm=a=>{const o=aracOz(a);return o.ck==='kamyon'?AYAR.mazotLkm:MK().tirLkm*o.c.yakit*o.d.yakit};
 const aracHiz=a=>{const o=aracOz(a);return o.c.hiz*o.d.hiz};
 const aracBakim=a=>{const o=aracOz(a);return o.c.bakim+(o.d.bakim||0)};
 const aracTanim=a=>{const o=aracOz(a);return o.ck==='kamyon'?`kamyon · ${o.c.bg} bg`:`${o.c.ad} ${o.c.bg} bg · ${o.d.kisa}`};
 const malTur=o=>o.tur||(AYAR.donus.turler.find(t=>(o.fab||'').includes(' '+t+' '))||'kereste');
 const dorseUygun=(a,tur)=>aracOz(a).d.mal.includes(tur);
 // dönüş yüküyle gönderirken: boştaki araçlardan ilanı alabilen
 function aracDonus(k,km){const o=donusIlan(k),L=S.araclar.filter(a=>!S.yolda.some(y=>y.arac===a.id));return(o&&L.find(a=>a.kap>=o.adet&&dorseUygun(a,malTur(o))))||aracBos(km)}""")

# elektrikli: dorse sürtünmesi tüketime eklenir
R("const E=AYAR.tirlar.ev,need=km*2*E.tuk,", "const E=AYAR.tirlar.ev,need=km*2*E.tuk*aracOz(a).d.yakit,")

# dönüş yükü: ilan türü, dorse eşleşmesi, araca göre yakıt
R("const o={id:(S.sid=(S.sid||0)+1),k:c.k,n:c.n,adet,fab:", "const o={id:(S.sid=(S.sid||0)+1),k:c.k,n:c.n,adet,tur,fab:")
R("const ok=!!a&&a.kap>=o.adet,ucret=", "const tur=malTur(o),uy=!!a&&dorseUygun(a,tur),ok=!!a&&a.kap>=o.adet&&uy,ucret=")
R("Math.round(km*AYAR.mazotLkm*D.yakit*AYAR.mazotFiyat);", "Math.round(km*aracLkm(a)*D.yakit*AYAR.mazotFiyat);")
R("neden:!a?'araç yok':a.kap<o.adet?`${a.ad} ${a.kap} palet alır`:''}",
  "neden:!a?'araç yok':!uy?`${tur} için ${tur==='gıda'?'frigorifik':tur==='seramik'?'tenteli ya da açık kasa':'kapalı kasa'} dorse gerekir (${a.ad}: ${aracOz(a).d.kisa})`:a.kap<o.adet?`${a.ad} ${a.kap} palet alır`:''}")
R("S.donusIlan=S.donusIlan.filter(x=>x!==dt.o)}}", "S.donusIlan=S.donusIlan.filter(x=>x!==dt.o);S.donusSayisi=(S.donusSayisi||0)+1}}")

# hedef: dönüş yükü sayısı
R("  if(H.teslim)r.push(", "  if(H.donus)r.push({ad:`${H.donus} dönüş yükü taşı`,v:S.donusSayisi||0,h:H.donus});\n  if(H.teslim)r.push(")

# yakıt ve sefer süresi araca göre
R("mazotL:km=>km*2*AYAR.mazotLkm,", "mazotL:(km,a)=>km*2*(a?aracLkm(a):AYAR.mazotLkm),")
R("mazotBol(km){const L=api.mazotL(km),", "mazotBol(km,a){const L=api.mazotL(km,a),")
R("mazot(km){const m=api.mazotBol(km);", "mazot(km,a){const m=api.mazotBol(km,a);")
R("teklif(k,km){const o=api.siparis(k),a=aracBos(km),", "teklif(k,km,donus){const o=api.siparis(k),a=donus?aracDonus(k,km):aracBos(km),")
R("dur:api.seferSure(km)+ev.dur}}", "dur:api.seferSure(km)*aracHiz(a)+ev.dur}}")
R("mazot:api.mazot(km),dur:api.seferSure(km)}},", "mazot:api.mazot(km,a),dur:api.seferSure(km)*aracHiz(a)}},")
R("gonder(k,n,km,donus){const tk=api.teklif(k,km);", "gonder(k,n,km,donus){const tk=api.teklif(k,km,donus);")
R("mb=ev?{L:0,tk:0,tkTL:0,pompa:0,tas:0}:api.mazotBol(km);", "mb=ev?{L:0,tk:0,tkTL:0,pompa:0,tas:0}:api.mazotBol(km,tk.a);")
R("yakit=Math.max(5,Math.round(100-(y.km*Math.min(2,e))*AYAR.mazotLkm/", "yakit=Math.max(5,Math.round(100-(y.km*Math.min(2,e))*aracLkm(a)/")

# satın alma: tirAl yerine aracAl (tirAl eski çağrılar için kalır)
i=s.index("  tirAl(t){const TR=AYAR.tirlar");j=s.index("return true},\n",i)+len("return true},\n")
assert s.count("  tirAl(t){const TR=AYAR.tirlar")==1 and "S.alinan=(S.alinan||0)+1" in s[i:j]
s=s[:i]+r"""  aracFiyat(ck,dk){const M=MK();return ck==='kamyon'?M.kamyon.fiyat:M.cekici[ck].fiyat+M.dorse[dk].fiyat},
  aracKontrol(ck,dk){const M=MK(),kam=ck==='kamyon',C=kam?M.kamyon:M.cekici[ck],D=kam?null:M.dorse[dk];if(!C||(!kam&&!D))return{ok:false,neden:'Böyle bir araç yok'};
   if(D&&D.guc&&ck!=='guc')return{ok:false,neden:`${D.ad} sadece güçlü çekiciyle çekilir`};
   const h1=hedefListe(C.hedef),h2=hedefListe(D&&D.hedef),fiyat=api.aracFiyat(ck,dk);
   if(!h1.tamam||!h2.tamam)return{ok:false,kilit:1,neden:'Hedef tamamlanınca açılır',hedef:[...h1.r,...h2.r],fiyat};
   if(S.kasa<fiyat)return{ok:false,neden:`Kasa yetmiyor: ₺${f(fiyat)} gerekli`,fiyat};return{ok:true,fiyat}},
  aracAl(ck,dk){const k=api.aracKontrol(ck,dk);if(!k.ok){msg(k.kilit?'Bu araç henüz kilitli: önce hedefi tamamla':k.neden);return false}
   const M=MK(),kam=ck==='kamyon',ev=ck==='ev',C=kam?M.kamyon:M.cekici[ck],D=kam?null:M.dorse[dk],kap=kam?C.kap:D.kap-(ev?2:0);
   const id=Math.max(0,...S.araclar.map(a=>a.id))+1,a={id,ad:(kam?'Kamyon ':ev?'Elektrikli tır ':'Tır ')+id,tur:kam?'kamyon':ev?'elektrikli tır':'mazotlu tır',kiralik:false,kap,gunluk:0,sofor:SOFOR[id%SOFOR.length],depoL:ev?0:kam?300:600};
   if(!kam){a.cekici=ck;a.dorse=dk}if(ev)a.sarj=AYAR.tirlar.ev.bat;S.araclar.push(a);
   if(ev)S.ev=(S.ev||0)+1;else if(!kam)S.alinan=(S.alinan||0)+1;const tan=kam?'Kamyon':`${C.ad} çekici · ${D.ad}`;
   hareket(`${tan} alındı`,-k.fiyat,'yatirim');kaydet();ciz();emit('filo');msg(`${tan} alındı: −₺${f(k.fiyat)} · ${kap} palet · şoför ayda ₺${f(AYAR.soforMaas)}, bakım ve sigorta ayda ₺${f(aracBakim(a))}`);return true},
  tirAl(t){return api.aracAl(t==='ev'?'ev':'std','tente')},
"""+s[j:]

# aylık bakım: sürekli gider olarak işler, ay sonunda ödenir
R("if(n)pl('maas',-n*dm/(AYAR.ayGun*1440))}", "if(n)pl('maas',-n*dm/(AYAR.ayGun*1440));const bk=S.araclar.filter(a=>!a.kiralik).reduce((s_,a)=>s_+aracBakim(a),0);if(bk)pl('bakim',-bk*dm/(AYAR.ayGun*1440))}")
R("ayKalemler(ab){const E=AYAR.enerji,ns=S.araclar.filter(a=>!a.kiralik).length;", "ayKalemler(ab){const E=AYAR.enerji,ns=S.araclar.filter(a=>!a.kiralik).length,bk=S.araclar.filter(a=>!a.kiralik).reduce((s_,a)=>s_+aracBakim(a),0);")
R("[[`Şoför maaşı ve SGK (${ns} kişi)`,ns*AYAR.soforMaas]]:[]),", "[[`Şoför maaşı ve SGK (${ns} kişi)`,ns*AYAR.soforMaas]]:[]),...(bk?[[`Araç bakım, sigorta, muayene (${ns} araç)`,bk]]:[]),")
R("arac:'Araç kirası',", "arac:'Araç kirası',bakim:'Araç bakım ve sigorta',")
R("arac:'#ff9f7a',", "arac:'#ff9f7a',bakim:'#d9a0ff',")

# Filo: araç kartında çekici/dorse, taşıdığı yükler, bakım
R("return`<div class=\"tile\"><h3>${a.ad} · ${a.tur}${a.kiralik?' · kiralık':''}</h3><dl><dt>Durum</dt><dd><span class=\"st ${dd.c}\">${dd.t}</span></dd><dt>Kapasite</dt><dd>${a.kap} palet</dd>",
  "return`<div class=\"tile\"><h3>${a.ad} · ${aracTanim(a)}${a.kiralik?' · kiralık':''}</h3><dl><dt>Durum</dt><dd><span class=\"st ${dd.c}\">${dd.t}</span></dd><dt>Kapasite</dt><dd>${a.kap} palet</dd><dt>Taşır</dt><dd>${aracOz(a).d.mal.join(', ')}</dd>")
R("<dt>Şoför maaşı</dt><dd>₺${f(AYAR.soforMaas)} / ay</dd>", "<dt>Şoför maaşı</dt><dd>₺${f(AYAR.soforMaas)} / ay</dd><dt>Bakım ve sigorta</dt><dd>₺${f(aracBakim(a))} / ay</dd>")

# Filo'dan firma kartları ve "Tır satın al" çıkar; firmalar markete taşınır (kiralama düğmesi orada)
i=s.index("   const firmalar=AYAR.firmalar.map(F=>");j=s.index("+firmalar+tir},\n",i)+len("+firmalar+tir},\n")
blk=s[i:j];fi=blk[:blk.index("   const tir=`")]
fi=fi.replace("   const firmalar=AYAR.firmalar.map(F=>","  firmaHTML(){const hl=H=>{const x=hedefListe(H);return x.r.length?`<ul class=\"goal\">${x.r.map(r=>`<li class=\"${r.v>=r.h?'ok':''}\">${r.v>=r.h?'✓':'○'} ${r.ad} (${r.h>=1e5?'%'+Math.floor(Math.min(1,r.v/r.h)*100):Math.min(r.v,r.h)+'/'+r.h})</li>`).join('')}</ul>`:''};\n   return AYAR.firmalar.map(F=>")
k1=fi.index("${ac?`<button class=\"btn\" data-f=\"kir:");k2=fi.index(":`<p style=",k1)
fi=fi[:k1]+"${ac?''"+fi[k2:]
fi=fi.rstrip()
assert fi.endswith(".join('');"),fi[-60:]
fi=fi[:-1]+"},\n"
s=s[:i]+r"""   return araclar+fis+`<div class="tile wide"><h3>Araç marketi</h3><p>Tır, dorse ve kamyon satın al ya da nakliye firmalarından kirala. Firmaların güvenilirliği ve "taşımayı firmaya ver" ücretleri de orada.</p><button class="btn" data-go="market">Markete git</button></div>`},
"""+fi+s[j:]

# Market ekranı (çekirdek): seçilen çekici + dorse kartı, satın al / kirala, firmalar
R("  zamanBagla(g,st){", r"""  marketHTML(ck,dk){const M=MK();if(ck!=='kamyon'&&!M.cekici[ck])ck='std';const kam=ck==='kamyon';if(!M.dorse[dk]||(M.dorse[dk].guc&&ck!=='guc'))dk='tente';
   const C=kam?M.kamyon:M.cekici[ck],D=kam?null:M.dorse[dk],sanal={tur:kam?'kamyon':ck==='ev'?'elektrikli tır':'mazotlu tır',cekici:ck,dorse:dk},o=aracOz(sanal),ev=ck==='ev',kap=kam?C.kap:D.kap-(ev?2:0);
   const kt=api.aracKontrol(ck,dk),fiyat=api.aracFiyat(ck,dk),hz=aracHiz(sanal),E=AYAR.tirlar.ev,tuk=E.tuk*o.d.yakit,bk=aracBakim(sanal),km=156;
   const yuzde=x=>x>1.001?`<span class="dn">%${Math.round((x-1)*100)} yavaş</span>`:x<.999?`<span class="up">%${Math.round((1-x)*100)} hızlı</span>`:'standart';
   const sefer=ev?km*2*tuk*AYAR.enerji.kwhFiyat:km*2*aracLkm(sanal)*AYAR.mazotFiyat;
   const hl=r=>r.length?`<ul class="goal">${r.map(x=>`<li class="${x.v>=x.h?'ok':''}">${x.v>=x.h?'✓':'○'} ${x.ad} (${x.h>=1e5?'%'+Math.floor(Math.min(1,x.v/x.h)*100):Math.min(x.v,x.h)+'/'+x.h})</li>`).join('')}</ul>`:'';
   const ch=`<div class="mkc"><span>Araç</span>${[['kamyon','Kamyon'],...Object.entries(M.cekici).map(([k,v])=>[k,v.ad])].map(([k,n])=>`<button data-m="c:${k}" class="${k===ck?'on':''}">${n}</button>`).join('')}</div>`+
    `<div class="mkc"><span>Dorse</span>${Object.entries(M.dorse).map(([k,v])=>`<button data-m="d:${k}" class="${!kam&&k===dk?'on':''}" ${kam||(v.guc&&ck!=='guc')?'disabled':''}>${v.kisa}</button>`).join('')}</div>`;
   const kir=AYAR.firmalar.filter(F=>kam?F.arac.tur==='kamyon':(ck==='std'&&dk==='tente'&&F.arac.tur==='mazotlu tır'));
   const kirH=kir.length?kir.map(F=>{const ac=api.firmaAcik(F.id),bos=api.firmaBosArac(F.id);return`<button class="btn sec" data-f="kir:${F.id}" ${ac&&bos>0?'':'disabled'}>Kirala · ${F.ad} · ₺${f(F.arac.gunluk)}/gün${ac?(bos>0?` · ${F.minGun} gün peşin ₺${f(F.arac.gunluk*F.minGun)}`:' · müsait yok'):' · kilitli'}</button>`}).join(''):`<p>Kiralık yok: firmalar sadece kamyon ve standart tenteli tır kiralar.</p>`;
   return`<div class="tile wide"><div class="mk"><div><div class="mkv" id="mkv" data-k="${ck}/${dk}"><b>${kam?'Kamyon':C.ad+' · '+D.kisa}</b><i>döndürmek için sürükle</i></div></div>
    <div><div class="pr">₺${f(fiyat)}${kam?'':`<small> çekici ₺${f(C.fiyat)} + dorse ₺${f(D.fiyat)}</small>`}</div><p style="margin:0 0 6px">${C.not}${kam?'':' '+D.not}</p>
    <dl><dt>Çekici</dt><dd>${kam?'Kamyon':C.ad} · ${C.bg} bg</dd><dt>Kasa</dt><dd>${o.d.ad}</dd><dt>Kapasite</dt><dd>${kap} palet</dd><dt>Taşır</dt><dd>${o.d.mal.join(', ')}</dd>
    <dt>Hız</dt><dd>${yuzde(hz)} · İstanbul gidişi ${sure(api.seferSure(km)*hz)}</dd>
    <dt>${ev?'Enerji':'Yakıt'}</dt><dd>${ev?`${tuk.toFixed(2).replace('.',',')} kWh/km · menzil ~${Math.round(E.bat/tuk)} km`:`${(aracLkm(sanal)*100).toFixed(0)} L/100 km`} · İstanbul seferi ₺${f(Math.round(sefer))}</dd>
    <dt>Aylık sabit</dt><dd>şoför ₺${f(AYAR.soforMaas)} + bakım, sigorta ₺${f(bk)}</dd></dl>
    ${kt.kilit?hl(kt.hedef):''}<div class="mkb">${kt.ok?`<button class="btn" data-m="al:${ck}:${dk}">Satın al · ₺${f(fiyat)}</button>`:`<button class="btn" disabled>${kt.neden}</button>`}${kirH}</div></div><div class="mkch">${ch}</div></div></div>
    <div class="tile wide" style="background:transparent;border:0;padding:4px 2px 0"><h3 style="margin:0">Nakliye firmaları</h3><p style="margin:2px 0 0;font-size:12px;color:var(--mut)">Şoförlü araç kirala ya da taşımayı firmaya ver (şehir kartında "Taşımayı firmaya ver"). Kiranın ilk günleri peşin ödenir, iade edilse de geri verilmez. Firma geç kalırsa siparişte müşteri %${Math.round(AYAR.gecIndirim*100)} keser.</p></div>`+api.firmaHTML()},
  aracOz,
  zamanBagla(g,st){""")

# --- arayüz: menü düğmesi, ekran, vitrin ---
R("""Filo<span class="bd" id="bFilo">3</span></button>""",
  """Filo<span class="bd" id="bFilo">3</span></button>
 <button data-s="market"><svg viewBox="0 0 24 24"><path d="M3 9l1.5-5h15L21 9"/><path d="M4 9v11h16V9"/><path d="M3 9h18"/><path d="M9 20v-6h6v6"/></svg>Market</button>""")
R(" filo:['Filo','Araçlar ve firmalar',()=>CORE.filoHTML()],",
  " filo:['Filo','Elimizdeki araçlar',()=>CORE.filoHTML()],\n market:['Market','Tır, dorse ve kamyon · satın al ya da kirala',()=>CORE.hazir?CORE.marketHTML(MKS.ck,MKS.dk):''],")
R("$('#scrB').innerHTML=f();$('#scr').hidden=false;", "$('#scrB').innerHTML=f();$('#scr').hidden=false;if(k==='market')vitrin();")
R("$('#scrB').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;",
  "$('#scrB').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;\n if(b.dataset.m){const p=b.dataset.m.split(':');if(p[0]==='c')MKS.ck=p[1];else if(p[0]==='d')MKS.dk=p[1];else if(p[0]==='al')CORE.aracAl(p[1],p[2]);mkCiz();return}")
R("const was=FL.own>=2&&FL.sun;$('#scrB').innerHTML=SCR.filo[2]();",
  "const was=FL.own>=2&&FL.sun;if(cur==='market'){mkCiz();return}$('#scrB').innerHTML=SCR.filo[2]();")

R("let cur='harita';", r"""let cur='harita';
/* ---------- Market vitrini (v1.3): seçilen aracı köşeli oyuncak tarzında döndürür ---------- */
const MKS={ck:'std',dk:'tente'};
function mkCiz(){const B=$('#scrB'),y=B.scrollTop;B.innerHTML=SCR.market[2]();B.scrollTop=y;vitrin()}
const VT={r:null,sc:null,cam:null,g:null,key:'',raf:0,ang:.7,hold:0};
const VM={tarp:M(0xe4e7ea),blue:M(0x2f6fd6,{roughness:.5}),green:M(0x16a463,{roughness:.5}),wood:M(0xc08f5a),woodE:M(0xe0bd8c),steel:M(0x9aa2a9,{roughness:.5,metalness:.3}),yel:M(0xffd36b,{roughness:.4}),rub:M(0x24282d,{roughness:.9})};
const VW=new THREE.CylinderGeometry(.24,.24,.2,16),VL=new THREE.CylinderGeometry(.11,.11,1,10);
function vtArac(ck,dk){const g=new THREE.Group(),b=(w,h,d,m,x,y,z)=>bx(w,h,d,m,x,y,z,g);
 const tek=(x,z,r)=>{const o=mesh(VW,VM.rub,x,.24,z,g);o.rotation.x=Math.PI/2;if(r)o.scale.set(r,1,r);const c=mesh(VW,GREY,x,.24,z+(z>0?.02:-.02),g);c.rotation.x=Math.PI/2;c.scale.set(.5,.2,.5)};
 const aks=(x,w)=>{tek(x,(w||.5)-.06);tek(x,-(w||.5)+.06)};
 // kasa gövdesi: tür, ön x, uzunluk
 function govde(t,x0,L){const cx=x0-L/2,y0=.62,H=1.18;
  b(L,.14,.72,DARK,cx,.5,0);
  if(t==='acik'){b(L,.12,1.04,VM.steel,cx,y0,0);for(let i=0;i<7;i++){const x=x0-.2-i*(L-.4)/6;b(.05,.42,.05,DARK,x,y0+.26,.5);b(.05,.42,.05,DARK,x,y0+.26,-.5)}
   for(let r=0;r<2;r++)for(let i=0;i<3-r;i++){const o=mesh(VL,VM.wood,cx,y0+.17+r*.19,(i-(2-r)/2)*.26,g);o.rotation.z=Math.PI/2;o.scale.set(.85,L-.3,.85);const e=mesh(VL,VM.woodE,cx-(L-.3)/2-.005,y0+.17+r*.19,(i-(2-r)/2)*.26,g);e.rotation.z=Math.PI/2;e.scale.set(.82,.01,.82)}}
  else{const yc=y0+H/2;if(t==='tente'){b(L,H,1.04,VM.tarp,cx,yc,0);for(let i=0;i<=8;i++)b(.03,H-.04,1.06,GREY,x0-.05-i*(L-.1)/8,yc,0);b(L+.01,.08,1.06,DARK,cx,y0+H-.02,0)}
   else{b(L,H,1.04,WHITE,cx,yc,0);if(t==='kapali')for(let i=0;i<=10;i++)b(.035,H-.06,1.065,SIDE,x0-.05-i*(L-.1)/10,yc,0);b(.02,H-.1,.02,GREY,x0-L-.01,yc,0)}
   b(L+.01,.1,1.05,t==='frigo'?VM.blue:REDM,cx,y0+.18,0);
   if(t==='frigo'){b(.18,.62,.82,DARK,x0+.09,y0+H-.38,0);for(let i=0;i<4;i++)b(.01,.06,.7,GREY,x0+.185,y0+H-.6+i*.13,0)}}
  return cx}
 function cekici(ck,x0){const H={eko:.78,std:.92,guc:1.06,ev:.92}[ck],cab=ck==='ev'?REDM:REDM,cx=x0-.48,y=.5;
  b(1.9,.16,.74,DARK,x0-.95,.4,0);b(.96,H,1.02,cab,cx,y+H/2,0);b(.02,H*.36,.88,GLASS,x0+.005,y+H*.68,0);b(.9,H*.3,.02,GLASS,cx,y+H*.66,.515);b(.9,H*.3,.02,GLASS,cx,y+H*.66,-.515);
  b(.02,.26,ck==='guc'?.72:.56,DARK,x0+.01,y+.24,0);b(.1,.14,1.06,GREY,x0+.03,.4,0);b(.02,.08,.14,VM.yel,x0+.02,y+.1,.38);b(.02,.08,.14,VM.yel,x0+.02,y+.1,-.38);
  if(ck!=='eko'){b(.5,ck==='guc'?.34:.22,.96,cab,cx-.18,y+H+(ck==='guc'?.17:.11),0)}
  if(ck==='guc'){for(const z of[.42,-.42]){const o=mesh(VL,GREY,x0-1.02,y+.75,z,g);o.scale.set(.5,1.55,.5)}}
  if(ck==='ev'){b(.97,.08,1.03,VM.green,cx,y+.16,0);for(const z of[.42,-.42]){b(.5,.36,.12,DARK,x0-1.0,.42,z);b(.48,.06,.13,VM.green,x0-1.0,.62,z)}}
  else b(.36,.3,.12,VM.steel,x0-1.25,.42,.44);
  b(.6,.05,.66,DARK,x0-1.55,.5,0);aks(x0-.45);aks(x0-1.45);if(ck==='guc')aks(x0-1.85)}
 if(ck==='kamyon'){const x0=1.8;b(3.5,.16,.74,DARK,x0-1.75,.4,0);b(.78,.86,1.0,REDM,x0-.39,.5+.43,0);b(.02,.32,.86,GLASS,x0+.005,.5+.62,0);b(.7,.26,.02,GLASS,x0-.39,1.1,.505);b(.7,.26,.02,GLASS,x0-.39,1.1,-.505);
  b(.1,.14,1.04,GREY,x0+.03,.4,0);b(.02,.08,.14,VM.yel,x0+.02,.6,.36);b(.02,.08,.14,VM.yel,x0+.02,.6,-.36);govde('kapali',x0-.84,2.6);aks(x0-.42);aks(x0-2.95)}
 else{const x0=2.2;cekici(ck,x0);
  if(dk==='cift'){govde('tente',x0-1.25,2.55);aks(x0-3.3);aks(x0-3.65);b(.7,.08,.12,DARK,x0-4.1,.42,0);aks(x0-4.65);govde('tente',x0-4.25,2.55);aks(x0-5.85);aks(x0-6.3)}
  else{govde(dk,x0-1.25,3.7);aks(x0-3.55);aks(x0-4.0);aks(x0-4.45);b(.05,.42,.05,GREY,x0-2.0,.25,.3);b(.05,.42,.05,GREY,x0-2.0,.25,-.3)}}
 const bb=new THREE.Box3().setFromObject(g),c=bb.getCenter(new THREE.Vector3());g.children.forEach(o=>{o.position.x-=c.x;o.position.z-=c.z});
 const P=new THREE.Group();P.add(g);P.userData.L=bb.max.x-bb.min.x;return P}
function vitrin(){const host=document.getElementById('mkv');if(!host||!window.THREE)return;
 if(!VT.r){const r=VT.r=new THREE.WebGLRenderer({antialias:true,alpha:true});r.outputEncoding=THREE.sRGBEncoding;r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;
  const sc=VT.sc=new THREE.Scene();VT.cam=new THREE.PerspectiveCamera(28,1.6,.1,200);sc.add(new THREE.HemisphereLight(0xffffff,0xcfd4d8,.72));
  const d=new THREE.DirectionalLight(0xffffff,.78);d.position.set(5,10,6);d.castShadow=true;d.shadow.mapSize.set(1024,1024);Object.assign(d.shadow.camera,{left:-6,right:6,top:6,bottom:-6,near:1,far:30});d.shadow.bias=-.0008;sc.add(d);
  const fl=new THREE.Mesh(new THREE.CircleGeometry(6.5,56),M(0xeef0f1,{roughness:1}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;sc.add(fl);
  const ring=new THREE.Mesh(new THREE.RingGeometry(6.5,6.62,56),M(RED,{roughness:.6}));ring.rotation.x=-Math.PI/2;ring.position.y=.002;sc.add(ring);
  const el=r.domElement;el.style.touchAction='none';let px=null;
  el.addEventListener('pointerdown',e=>{px=e.clientX;VT.hold=performance.now();try{el.setPointerCapture(e.pointerId)}catch(x){}});
  el.addEventListener('pointermove',e=>{if(px==null)return;VT.ang+=(e.clientX-px)*.012;px=e.clientX;VT.hold=performance.now()});
  el.addEventListener('pointerup',()=>{px=null});el.addEventListener('pointercancel',()=>{px=null})}
 host.appendChild(VT.r.domElement);const w=Math.max(1,host.clientWidth),h=Math.max(1,host.clientHeight);VT.r.setPixelRatio(Math.min(2,devicePixelRatio||1));VT.r.setSize(w,h,false);VT.cam.aspect=w/h;
 const key=host.dataset.k;{const[a,c]=key.split('/');MKS.ck=a;if(a!=='kamyon')MKS.dk=c}if(key!==VT.key){if(VT.g)VT.sc.remove(VT.g);const[ck,dk]=key.split('/');VT.g=vtArac(ck,dk);VT.sc.add(VT.g);VT.key=key}
 const L=VT.g.userData.L,dist=L*1.15+3.2;VT.cam.position.set(0,dist*.42,dist);VT.cam.lookAt(0,.55,0);VT.cam.updateProjectionMatrix();
 if(!VT.raf){const lp=()=>{if(!VT.r.domElement.isConnected||$('#scr').hidden){VT.raf=0;return}VT.raf=requestAnimationFrame(lp);if(performance.now()-VT.hold>1800)VT.ang+=.006;VT.g.rotation.y=VT.ang;VT.r.render(VT.sc,VT.cam)};VT.raf=requestAnimationFrame(lp)}}""")

# CSS
R(".cmp{display:grid;", r""".mk{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:12px;align-items:start}
.mkv{position:relative;aspect-ratio:16/11;border-radius:10px;background:linear-gradient(#fdfdfd,#e8eaec);overflow:hidden;border:1px solid var(--ln);margin-bottom:8px}
.mkv canvas{position:absolute;inset:0;width:100%!important;height:100%!important;display:block}
.mkv b{position:absolute;left:10px;top:7px;font-size:13px;z-index:1;pointer-events:none}.mkv i{position:absolute;right:10px;bottom:6px;font-size:10px;color:var(--mut);font-style:normal;z-index:1;pointer-events:none}
.mkch{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:0 18px}.mkc{display:flex;flex-wrap:wrap;gap:4px;align-items:center;margin:0 0 5px}.mkc span{font-size:11px;color:var(--mut);width:40px}
.mkc button{min-height:30px;padding:0 9px;border-radius:8px;border:1px solid var(--ln);background:#fff;font:500 12px Rubik,sans-serif;color:inherit;cursor:pointer}
.mkc button.on{background:var(--a);border-color:var(--a);color:#fff}.mkc button:disabled{opacity:.38;cursor:default}
.mk .pr{font-size:20px;font-weight:700}.mk .pr small{font-size:11px;font-weight:400;color:var(--mut);margin-left:6px}
.mkb{display:flex;flex-wrap:wrap;gap:0 6px}.mk .goal{list-style:none;margin:6px 0 0;padding:0;font-size:12px}.mk .goal .ok{color:#0f8a4f}
.tile .btn.sec{background:#fff;color:var(--a);border:1px solid var(--a)}.tile .btn:disabled{opacity:.5;cursor:default}
@media (max-height:430px){.mk{gap:8px}.mkc button{min-height:26px;font-size:11px;padding:0 7px}.mk .pr{font-size:16px}}
.cmp{display:grid;""")

# Şehir kartı: dönüş yüküne uygun aracı seç
R("const dt=sel&&CORE.donusTeklif(sel.k,km,CORE.teklif(sel.k,km).a);", "const dt=sel&&CORE.donusTeklif(sel.k,km,CORE.teklif(sel.k,km,1).a);")
R("function donusHTML(c,km,tk){const dt=CORE.donusTeklif(c.k,km,tk.a);", "function donusHTML(c,km,tk){const a=CORE.teklif(c.k,km,1).a,dt=CORE.donusTeklif(c.k,km,a);")
R("`+₺${fmt(dt.ucret)} · dönüşte yüklü", "`${a?a.ad+' · ':''}+₺${fmt(dt.ucret)} · dönüşte yüklü")

open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok12')
