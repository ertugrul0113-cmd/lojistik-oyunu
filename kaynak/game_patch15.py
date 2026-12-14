# v1.6: gerçek dönemler (hedefle ilerleme, açılış bedeli, aylık ek gider, yeni şehirler), tomruk ithali (dolar, gümrük,
# kur riski; yerli tedarik aynı anda 2 tır), rakip tırları kaptıkları siparişe haritada gider, panelde itibar/kur/çek grafikleri
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# --- ayarlar ---
R("  // nakliye firmaları: şoförlü araç kiralama", r"""  // dönemler (v1.6): hedef + açılış bedeli; her dönem yeni şehirler açar ve kalıcı aylık ekip gideri ekler
  donemler:[{ad:'Esnaf'},
   {ad:'Bölge firması',hedef:{teslim:40,ciro:4000000,itibar:55},fiyat:250000,gider:['Bölge satış ofisi (2 satış elemanı)',90000]},
   {ad:'Ulusal firma',hedef:{teslim:120,ciro:15000000,itibar:65,tir:3},fiyat:900000,gider:['Ulusal satış ve planlama ekibi',220000]},
   {ad:'İhracatçı',hedef:{teslim:250,ciro:40000000,itibar:75},fiyat:2000000,gider:['Dış ticaret ve gümrük ekibi',350000]}],
  // tomruk ithali (v1.6, Bölge firması döneminde): dolarla, gümrük sabit, 3 günde gelir; yerli tedarikçi aynı anda en fazla 2 tır
  ithal:{ton:24,usdTon:55,gumruk:8000,sure:4320,donem:1,ulke:'Gürcistan'},yerliMax:2,
  // nakliye firmaları: şoförlü araç kiralama""")

# --- dönem çekirdeği ---
R(" const sipKalan=o=>", r""" const donemGider=()=>AYAR.donemler.slice(1,(S.donem||0)+1).map(x=>x.gider);
 const yerliYolda=()=>S.tomrukYolda.filter(x=>!x.ithal).length;
 const sipKalan=o=>""")
R("const ihracatAcik=()=>itb()>=AYAR.itibar.ihracatMin&&", "const ihracatAcik=()=>(S.donem||0)>=3&&itb()>=AYAR.itibar.ihracatMin&&")
R("'itibar '+I.ihracatMin+' + 15 teslimat'", "'İhracatçı dönemi, itibar '+I.ihracatMin+', 15 teslimat'")
R("`İhracat için itibar ${AYAR.itibar.ihracatMin} ve 15 teslimat gerekir (şimdi ${itb()} · ${S.teslimSayisi||0}).`", "`İhracat İhracatçı döneminde açılır (itibar ${AYAR.itibar.ihracatMin}, 15 teslimat).`")
R("if(n)pl('maas',-n*dm/(AYAR.ayGun*1440));", "if(n)pl('maas',-n*dm/(AYAR.ayGun*1440));{const dg=donemGider().reduce((a,x)=>a+x[1],0);if(dg)pl('ofis',-dg*dm/(AYAR.ayGun*1440))}")
R("...(bantMaas()?[[`Bant ekibi ek maaş (seviye ${S.bantSv})`,bantMaas()]]:[]),", "...(bantMaas()?[[`Bant ekibi ek maaş (seviye ${S.bantSv})`,bantMaas()]]:[]),...donemGider().map(x=>[x[0],x[1]]),")
R("KAT:{satis:'Kereste satışı',", "KAT:{satis:'Kereste satışı',ofis:'Satış ofisi ve ekipler',")
R("const KRENK={satis:'#5fd0a5',", "const KRENK={satis:'#5fd0a5',ofis:'#c3a6ff',")

# --- yerli tedarik sınırı, ithalat ---
R("  tomrukSiparis(oto){", "  tomrukSiparis(oto){if(yerliYolda()>=AYAR.yerliMax){if(!oto)msg(`Yerli tedarikçi aynı anda en fazla ${AYAR.yerliMax} tır gönderebiliyor. Fazlası için ithal tomruk.`);return false}")
R("if(S.tomruk+yol<AYAR.otoTomruk.esik&&", "if(yerliYolda()<AYAR.yerliMax&&S.tomruk+yol<AYAR.otoTomruk.esik&&")

R("  aracOz,itb,karbon,kur,\n", r"""  aracOz,itb,karbon,kur,
  donem:()=>S.donem||0,
  donemAtla(){const n=(S.donem||0)+1,D=AYAR.donemler[n];if(!D)return false;if(!hedefListe(D.hedef).tamam){msg(`${D.ad} dönemi için hedefler tamam değil`);return false}
   if(!api.harca(D.fiyat,`${D.ad} dönemine geçiş`))return false;S.donem=n;msg(`${D.ad} dönemi başladı · yeni şehirler açıldı · ${D.gider[0]}: ayda ₺${f(D.gider[1])}`);kaydet();ciz();emit('donem',n);return true},
  donemHTML(){const n=(S.donem||0),D=AYAR.donemler[n+1],cur=AYAR.donemler[n];if(!D)return`<b class="t">Dönem: ${cur.ad}</b><p>En son dönemdesin.</p>`;const h=hedefListe(D.hedef);
   return`<b class="t">Dönem: ${cur.ad} → ${D.ad}</b><dl>${h.r.map(x=>`<dt>${x.v>=x.h?'✓':'○'} ${x.ad}</dt><dd class="${x.v>=x.h?'up':''}">${x.h>=1e5?'%'+Math.floor(Math.min(1,x.v/x.h)*100):Math.min(Math.round(x.v),x.h)+'/'+x.h}</dd>`).join('')}<dt>Geçiş bedeli</dt><dd>₺${f(D.fiyat)}</dd><dt>${D.gider[0]}</dt><dd class="dn">₺${f(D.gider[1])} / ay</dd></dl><p>Yeni dönem yeni şehirler, uzun yollar ve büyük müşteriler açar; ekip gideri kalıcıdır.${n+1===1?' Tomruk ithali de açılır.':n+1===3?' İhracat açılır.':''}</p>${h.tamam?`<button class="go" data-donem="1" style="width:100%;margin-top:8px;border:0;border-radius:10px;background:#e3141b;color:#fff;font:600 13px Rubik,sans-serif;padding:10px">${D.ad} dönemine geç · ₺${f(D.fiyat)}</button>`:''}`},
  ithalTeklif(){const I=AYAR.ithal,usd=I.ton*I.usdTon,tl=Math.round(usd*kur('usd')*(1+AYAR.doviz.makas))+I.gumruk;return{ac:(S.donem||0)>=I.donem,usd,tl,ton:I.ton,tonTL:Math.round(tl/I.ton)}},
  ithalSiparis(){const I=AYAR.ithal,t=api.ithalTeklif();if(!t.ac){msg('Tomruk ithali Bölge firması döneminde açılır');return false}if(S.kasa<t.tl){msg(`Kasa yetmiyor: ₺${f(t.tl)} gerekli`);return false}
   const yol=S.tomrukYolda.reduce((a,x)=>a+x.ton,0);if(S.tomruk+yol+I.ton>AYAR.sahaKap){msg('Hammadde sahasında yer yok');return false}
   hareket(`İthal tomruk ${I.ton} ton ($${f(t.usd)}, kur ₺${kur('usd').toFixed(2).replace('.',',')})`,-(t.tl-I.gumruk),'tomruk');hareket('Gümrük ve ithalat masrafı',-I.gumruk,'tomruk');
   S.tomrukYolda.push({id:Date.now(),ton:I.ton,t0:T(),dur:I.sure,ithal:true});kaydet();ciz();emit('tomrukSiparis');msg(`İthal tomruk yola çıktı (${I.ulke}): ${I.ton} ton · ₺${f(t.tl)} · varış ${sure(I.sure)}`);return true},
""")

# --- kur/itibar geçmişi (panel grafikleri) ---
R("S.kurGec=[...(S.kurGec||[]),S.kur.eur].slice(-30)}", "S.kurGec=[...(S.kurGec||[]),S.kur.eur].slice(-30);S.usdGec=[...(S.usdGec||[]),S.kur.usd].slice(-30);S.itGec=[...(S.itGec||[]),itb()].slice(-30)}")

# --- rakip kaptığı siparişe tır gönderir ---
R("msg(`${o.rakip.ad} ${o.n} siparişini kaptı (${o.adet} palet): zamanında sefere başlamadık`);emit('siparis',null)}",
  "msg(`${o.rakip.ad} ${o.n} siparişini kaptı (${o.adet} palet): zamanında sefere başlamadık`);emit('rakip',{id:o.rakip.id,ad:o.rakip.ad,k:o.k,n:o.n});emit('siparis',null)}")

# --- arayüz: dönem düğmesi gerçek ---
R("<div id=\"era\"><span>Dönem önizleme</span><button data-e=\"0\" class=\"on\">Esnaf</button><button data-e=\"1\">Bölge firması</button><button data-e=\"2\">Ulusal</button><button data-e=\"3\">İhracatçı</button></div>",
  "<div id=\"era\"><span>Dönem</span><button data-e=\"0\" class=\"on\" id=\"eraB\">Esnaf</button></div>")
R("function setEra(e){era=e;if(typeof setEraWorld==='function')setEraWorld();$('#era').querySelectorAll('button').forEach(b=>b.classList.toggle('on',+b.dataset.e===e));",
  "function setEra(e){era=e;if(typeof setEraWorld==='function')setEraWorld();{const b=$('#eraB');if(b){b.textContent=eraName[e];b.dataset.e=e}}")
R("$('#era').addEventListener('click',e=>{const b=e.target.closest('button');if(b)setEra(+b.dataset.e)});",
  "$('#era').addEventListener('click',e=>{const b=e.target.closest('button');if(b&&CORE.hazir)showPop('donem',b)});")
R("$('#era').addEventListener('click',e=>{const b=e.target.closest('button');if(b&&SMALL.matches&&b.classList.contains('on')){e.stopImmediatePropagation();setEra((era+1)%4)}},true);", "")
R(" takvim:()=>CORE.takvimPop(),", " takvim:()=>CORE.takvimPop(),\n donem:()=>CORE.hazir?CORE.donemHTML():'',")
R("function showPop(k,btn){if(popK===k){closePop();return}popK=k;pop.innerHTML=POPS[k]();pop.hidden=false;",
  "function showPop(k,btn){if(popK===k){closePop();return}popK=k;pop.innerHTML=POPS[k]();pop.hidden=false;{const db=pop.querySelector('[data-donem]');if(db)db.onclick=()=>{if(CORE.donemAtla())closePop()}}")
R("setEra(0);updRoad();sehirListe();", "setEra(CORE.hazir?CORE.donem():0);updRoad();sehirListe();\nCORE.on.donem=e=>setEra(e);window.__harita={CITIES,vehicles};")
# rakip tırı haritada
R("CORE.on.teslim=y=>{", r"""CORE.on.rakip=r=>{const us=r.id==='a'?'bur':'ist',from=us===r.k?'tek':us;try{const v=addTruck(r.id,route(from,r.k).seq,{loop:false,oneway:true,sp:2.6});if(v){v.rakipMsg=`${r.ad} ${r.n} siparişini teslim etti`;v.g.visible=$('#rivals').classList.contains('on')}}catch(x){}notify({t:`${r.ad} siparişi kaptı`,s:`${r.n} · tırı yola çıktı`,go:git(r.k)})};
CORE.on.teslim=y=>{""")
R("else toast('Kamyon teslim etti');continue}", "else toast(v.rakipMsg||'Kamyon teslim etti');continue}")
# tesis kartı: ithal tomruk
R("<button class=\"go sec\" data-a=\"tomruk\">", "${(()=>{if(!CORE.hazir)return'';const t=CORE.ithalTeklif();return`<button class=\"go sec\" data-a=\"ithal\" ${t.ac?'':'disabled'}>${t.ac?`İthal tomruk · ${t.ton} ton · ₺${fmt(t.tl)} (₺${fmt(t.tonTL)}/ton, 3 gün)`:'İthal tomruk · Bölge firması döneminde'}</button>`})()}<button class=\"go sec\" data-a=\"tomruk\">")
R(" if(a==='ototomruk'){", " if(a==='ithal'){CORE.ithalSiparis();showCity(sel)}\n if(a==='ototomruk'){")
# panel: itibar, kur, çek grafikleri
R("  <div class=\"c w5\"><h3>Operasyon uyarıları<span class=\"r\">canlı</span></h3>${alHTML()}</div>",
  "  <div class=\"c w5\"><h3>Operasyon uyarıları<span class=\"r\">canlı</span></h3>${alHTML()}</div>\n  <div class=\"c w4\"><h3>İtibar<span class=\"r\">${C.itb()} / 100 · son 30 gün</span></h3>${ln((S.itGec&&S.itGec.length>1?S.itGec:[C.itb(),C.itb()]),[])}</div><div class=\"c w4\"><h3>€ ve $ kuru<span class=\"r\">€ ₺${nf(C.kur('eur'),2)} · $ ₺${nf(C.kur('usd'),2)}</span></h3>${(()=>{const v=(S.kurGec&&S.kurGec.length>1?S.kurGec:[C.kur('eur'),C.kur('eur')]);return ln(v,[],Math.floor(Math.min(...v)*.98))})()}<div class=\"mut\">Döviz hesabı €${nf((S.doviz||{}).eur||0)}</div></div><div class=\"c w4\"><h3>Çekler<span class=\"r\">${(S.cekler||[]).filter(c=>!c.son).length} açık</span></h3>${(S.cekler||[]).filter(c=>!c.son).length?(S.cekler||[]).filter(c=>!c.son).map(c=>hb(c.kim+(c.durum?' · karşılıksız':c.kirdi?' · kırdırıldı':''),Math.max(0,30*1440-(c.vade-C.T())),30*1440,tl(c.tutar),c.durum?'dn':'up')).join(''):'<div class=\"mut\">Elde çek yok.</div>'}</div>")
# ln() alt sınır alabilsin (kur grafiği düz görünmesin); popup ekran altına taşmasın
R("function ln(vals,labels){const W=300,H=100,mx=Math.max(1,...vals),n=vals.length,X=i=>n<2?0:i/(n-1)*W,Y=v=>H-6-(v/mx)*(H-18);",
  "function ln(vals,labels,lo){lo=lo||0;const W=300,H=100,mx=Math.max(lo?lo+.5:1,...vals),n=vals.length,X=i=>n<2?0:i/(n-1)*W,Y=v=>H-6-((v-lo)/(mx-lo))*(H-18);")
R("y1=\"${Y(mx*f)}\" y2=\"${Y(mx*f)}\"/><text x=\"${W+4}\" y=\"${Y(mx*f)+3}\">${nf(mx*f,mx<5?1:0)}</text>",
  "y1=\"${Y(lo+(mx-lo)*f)}\" y2=\"${Y(lo+(mx-lo)*f)}\"/><text x=\"${W+4}\" y=\"${Y(lo+(mx-lo)*f)+3}\">${nf(lo+(mx-lo)*f,lo||mx<5?1:0)}</text>")
R(" pop.style.top=r.bottom+6+'px';", " pop.style.top=(r.bottom+6+pop.offsetHeight>innerHeight-8?Math.max(8,r.top-6-pop.offsetHeight):r.bottom+6)+'px';")
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok15')
