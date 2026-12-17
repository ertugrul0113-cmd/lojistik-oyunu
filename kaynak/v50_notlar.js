/* v4.5 oyuncu notları: arayüz katmanı (game_patch50 ekler).
   - görev çubuğu çentikli telefonda sol menünün üstüne binmez; toast alta, kasa sayısının üstünden kalkar
   - renkler: ana vurgu mavi, menüde her bölümün kendi rengi; kırmızı yalnız uyarı ve rakipler için
   - ses: iPhone'da dokunuş tesis iframe'inde de sesi açar, sessiz düğmesi açıkken de çalsın diye ses oturumu 'playback'
   - Büyüt paneli: bütün üretim hatları (kilitli olanlar hedefleriyle), bant, depo, mazot tankı, rampa, ofisler,
     tasarruf yatırımları; hazır olanlar için menüde ve ekranda "+" rozeti
   - Terminal: "nasıl gönderilir" adımları, gar/havalimanı şehirleri ve sipariş durumu, göndermeye hazır yükler
   - ihale kartı: CORE.ihale(), teklif düğmeleri, geri sayım; küçültülünce sağ üstte çip */
(()=>{if(!window.CORE)return;
const C=CORE,f=n=>Math.round(n).toLocaleString('tr-TR'),tl=n=>'₺'+f(n),$=s=>document.querySelector(s),RMo=matchMedia('(prefers-reduced-motion: reduce)').matches;
const ses=k=>{try{window.oyunSes&&window.oyunSes(k)}catch(e){}};
const css=document.createElement('style');css.textContent=`
:root{--a:#2563eb}
#gorK{left:calc(var(--rail,64px) + 12px + env(safe-area-inset-left))}
body.tesis #gorK{left:calc(12px + env(safe-area-inset-left))}
#toast{top:auto!important;bottom:calc(max(32px,calc(env(safe-area-inset-bottom) + 26px)) + 66px);transform:translate(-50%,10px);background:#fff;color:#16191d;border-left:4px solid var(--a);box-shadow:0 8px 26px #0003;font-size:13px!important;padding:8px 14px!important;border-radius:12px;z-index:96!important;max-width:min(460px,calc(100vw - 40px));text-align:center}
#toast.on{transform:translate(-50%,0)}
@media (max-height:430px){#toast{bottom:calc(max(18px,calc(env(safe-area-inset-bottom) + 14px)) + 74px);font-size:12px!important}}
.nt.urg{background:#e3141b;border-color:#e3141b}
#rail button[data-s]{--c:var(--a)}
#rail button[data-s=harita]{--c:#0d9488}#rail button[data-s=tesis]{--c:#ea580c}#rail button[data-s=panel]{--c:#7c3aed}#rail button[data-s=filo]{--c:#2563eb}
#rail button[data-s=market]{--c:#db2777}#rail button[data-s=yonetim]{--c:#4f46e5}#rail button[data-s=terminal]{--c:#0891b2}#rail button[data-s=hedef]{--c:#d97706}
#rail button[data-s=banka]{--c:#16a34a}#rail button[data-s=ayarlar]{--c:#64748b}#rail button.buyR{--c:#059669}
#rail button[data-s] svg,#rail button.buyR svg{stroke:var(--c)}
#rail button[data-s].on,#rail button.buyR.on{background:var(--c);color:#fff}#rail button[data-s].on svg{stroke:#fff}
#zoom button.on{background:#0d9488!important;color:#fff}#eraB.on,#eraB{background:#d97706!important;color:#fff}#rivals.on{background:#e3141b!important}
#hizK button[aria-pressed=true]{background:#0d9488}#hizK .atla{background:#6d28d9}
.pUc.eksi{color:#d9480f}
#gorK>button b{color:#2563eb}#yolK h4{color:#d97706}#kutla h2{color:#6d28d9}
.muhB{display:flex;justify-content:space-between;margin:10px 0 2px;font-weight:700;font-size:13px}.muhB b{color:#c2410c}
.muhP{margin:0 0 4px}.muhP dt.alt,.muhP dd.alt{color:var(--mut);font-size:.92em}
#rail button.buyR{position:relative}
#rail .bR{position:absolute;top:2px;right:6px;min-width:16px;height:16px;border-radius:8px;background:#059669;color:#fff;font:700 10px/16px Rubik,sans-serif;padding:0 4px}
#buyC{position:fixed;z-index:59;right:max(10px,env(safe-area-inset-right));bottom:calc(max(32px,calc(env(safe-area-inset-bottom) + 26px)) + 112px);border:0;border-radius:999px;background:#059669;color:#fff;font:700 13px/1 Rubik,sans-serif;padding:9px 13px;box-shadow:0 6px 18px #05966955;cursor:pointer;animation:${RMo?'none':'bNab 2.4s ease-in-out infinite'}}
@keyframes bNab{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}
@media (max-height:430px){#buyC{bottom:calc(max(18px,calc(env(safe-area-inset-bottom) + 14px)) + 116px);font-size:12px;padding:7px 11px}}
#hizK #buyC,#hizK #ihC{position:static;min-width:0;padding:10px 12px;font:700 13px/1 Rubik,sans-serif;white-space:nowrap}#hizK #buyC{background:#059669}#hizK #ihC{background:#7c3aed}
@media (max-height:430px){#hizK #buyC,#hizK #ihC{padding:8px 10px;font-size:12px}}
#ihK .ihS{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:6px 0}#ihK .ihS div{background:#f5f3ff;border-radius:10px;padding:6px 8px;font-size:12px;color:#475569}#ihK .ihS b{display:block;color:#1e1b4b;font-size:14px}
#sesDurum{font-size:12px;color:#475569;margin:6px 0 0}
#buyP{position:fixed;inset:0;z-index:92;background:#0006;display:flex;justify-content:flex-end}
#buyP>div{width:min(560px,100vw);height:100%;background:#f6f7f9;overflow:auto;padding:max(12px,env(safe-area-inset-top)) max(14px,env(safe-area-inset-right)) 20px 14px;box-sizing:border-box;animation:${RMo?'none':'bpGir .25s ease-out'}}
@keyframes bpGir{from{transform:translateX(40px);opacity:0}}
#buyP h2{margin:0;font-size:18px;display:flex;justify-content:space-between;align-items:center}#buyP h2 button{border:0;background:#e5e7eb;border-radius:10px;width:34px;height:34px;font-size:18px;cursor:pointer}
#buyP h3{margin:16px 0 6px;font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:#475569}
#buyP .ip{margin:4px 0 0;font-size:12px;color:#64748b}
.byR{display:flex;gap:10px;align-items:flex-start;background:#fff;border-radius:14px;padding:10px 12px;margin:6px 0;border:1px solid #e5e7eb}
.byR.hz{border-color:#05966966;box-shadow:inset 4px 0 0 #059669}.byR.ok{opacity:.72}.byR.kl{background:#fbfbfc}
.byR .ic{flex:none;width:38px;height:38px;border-radius:10px;display:grid;place-items:center;font-size:20px;background:#f1f5f9}
.byR .md{flex:1;min-width:0}.byR b{font-size:14px}.byR p{margin:2px 0 0;font-size:12px;color:#475569;line-height:1.35}
.byR .ch{display:inline-block;font-size:11px;font-weight:700;border-radius:8px;padding:1px 7px;margin-left:6px;vertical-align:1px}
.ch.ok{background:#dcfce7;color:#166534}.ch.hz{background:#059669;color:#fff}.ch.kl{background:#fef3c7;color:#92400e}
.byR ul{list-style:none;margin:6px 0 0;padding:0}.byR li{font-size:12px;color:#334155;margin:3px 0}.byR li i{display:block;height:5px;border-radius:3px;background:#e2e8f0;margin-top:2px;overflow:hidden}.byR li i u{display:block;height:100%;background:#f59e0b}.byR li.ok{color:#15803d}.byR li.ok i u{background:#16a34a}
.byR .bt{display:flex;flex-direction:column;gap:5px;flex:none}.byR .bt button{border:0;border-radius:10px;padding:8px 10px;font:600 12px Rubik,sans-serif;cursor:pointer;background:#059669;color:#fff;white-space:nowrap}
.byR .bt button.s{background:#e2e8f0;color:#0f172a}.byR .bt button:disabled{opacity:.45}
.byA{display:flex;gap:8px;align-items:center;background:#fff;border-radius:12px;padding:8px 10px;margin:5px 0;font-size:13px}.byA i{width:9px;height:9px;border-radius:50%;flex:none;background:#f59e0b}.byA i.dn{background:#e3141b}.byA i.up{background:#16a34a}
.tile.vurgu{animation:${RMo?'none':'tVur 1.8s ease-out'};outline:3px solid #059669;outline-offset:2px}@keyframes tVur{0%{outline-color:#05966900}20%{outline-color:#059669}}
.trR{grid-column:1/-1;border:1px solid #bae6fd;background:#f0f9ff;border-radius:14px;padding:10px 12px;margin:0 0 10px}.trR summary{margin:0;font-size:14px;font-weight:700;color:#0c4a6e;cursor:pointer}.trR[open] summary{margin-bottom:6px}body:has(#scr:not([hidden])) #buyC,body:has(#buyP) #buyC{display:none}
.trR ol{margin:0 0 6px;padding-left:20px;font-size:12.5px;line-height:1.5;color:#0f172a}.trR .sh{display:flex;flex-wrap:wrap;gap:5px;margin:4px 0}
.trR .sh span{font-size:11.5px;border-radius:999px;padding:2px 9px;background:#fff;border:1px solid #cbd5e1;color:#334155}.trR .sh span.v{background:#0891b2;border-color:#0891b2;color:#fff;font-weight:600}
.trR .hz{display:flex;flex-direction:column;gap:6px;margin-top:6px}.trR .hz button{text-align:left;border:0;border-radius:10px;padding:9px 11px;background:#0891b2;color:#fff;font:600 13px Rubik,sans-serif;cursor:pointer}
.trR .hz button small{display:block;font-weight:400;opacity:.85;font-size:11.5px}.trR small.m{display:block;color:#64748b;font-size:11.5px;margin-top:4px}
#ihK{position:fixed;z-index:91;left:50%;bottom:max(14px,env(safe-area-inset-bottom));transform:translateX(-50%);width:min(540px,calc(100vw - 24px));background:#fff;border-radius:16px;box-shadow:0 14px 44px #0004;padding:12px 14px;animation:${RMo?'none':'yGir .3s ease-out'};border-top:5px solid #7c3aed}
#ihK h4{margin:0;font-size:13px;color:#6d28d9;display:flex;justify-content:space-between;gap:8px}#ihK h4 button{border:0;background:#f1f5f9;border-radius:8px;font:600 11px Rubik,sans-serif;padding:3px 8px;cursor:pointer}
#ihK p{margin:4px 0 8px;font-size:13px;color:#1e293b;line-height:1.4}#ihK .s{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
#ihK .s button{border:1px solid #ddd6fe;background:#f5f3ff;border-radius:12px;padding:7px 8px;text-align:left;font:inherit;font-size:12px;cursor:pointer;color:#1e1b4b}
#ihK .s button b{display:block;font-size:13px}#ihK .s button em{font-style:normal;color:#6d28d9;font-weight:700}
#ihK .z{height:4px;background:#eee;border-radius:2px;margin-top:8px;overflow:hidden}#ihK .z div{height:100%;background:#7c3aed}
#ihK small{display:block;color:#64748b;font-size:11px;margin-top:6px}
#ihC{position:fixed;z-index:58;right:max(10px,env(safe-area-inset-right));top:calc(max(10px,env(safe-area-inset-top)) + 64px);border:0;border-radius:999px;background:#7c3aed;color:#fff;font:700 12px/1 Rubik,sans-serif;padding:8px 12px;box-shadow:0 6px 18px #7c3aed55;cursor:pointer}
@media (max-height:430px){#ihK{padding:9px 11px}#ihK p{font-size:12px;margin-bottom:6px}#ihC{top:calc(max(8px,env(safe-area-inset-top)) + 52px)}}
`;document.head.appendChild(css);

/* ---------- ses: iPhone'da açılması (v4.7: her dokunuşta yeniden dener) ---------- */
// iOS 17+: ses oturumu 'playback' olursa sessiz düğmesi açıkken de çalar; AudioContext kurulmadan önce ayarlanmalı
try{if(navigator.audioSession)navigator.audioSession.type='playback'}catch(e){}
// 0,3 sn gerçek sessizlik (eski kısa dosyada hiç örnek yoktu, iOS çalmıyordu)
const SESSIZ=(()=>{try{const n=2400,b=new ArrayBuffer(44+n),v=new DataView(b),w=(o,t)=>{for(let i=0;i<t.length;i++)v.setUint8(o+i,t.charCodeAt(i))};
 w(0,'RIFF');v.setUint32(4,36+n,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,8000,true);v.setUint32(28,8000,true);v.setUint16(32,1,true);v.setUint16(34,8,true);w(36,'data');v.setUint32(40,n,true);
 for(let i=0;i<n;i++)v.setUint8(44+i,128);return URL.createObjectURL(new Blob([b],{type:'audio/wav'}))}catch(e){return null}})();
let sesEl=null,sesElOk=false;
function sesAc(){if(window.SET&&SET.ses===false)return;
 if(SESSIZ&&!sesElOk){try{if(!sesEl){sesEl=document.createElement('audio');sesEl.src=SESSIZ;sesEl.setAttribute('playsinline','');sesEl.preload='auto'}const pr=sesEl.play();if(pr&&pr.then)pr.then(()=>{sesElOk=true}).catch(()=>{});else sesElOk=true}catch(e){}}
 let AC=null;try{AC=window.__oyunAC&&window.__oyunAC()}catch(e){}if(!AC)return;
 if(AC.state!=='running'){try{const r=AC.resume();if(r&&r.catch)r.catch(()=>{})}catch(e){}
  // eski iOS kilidi: dokunuşun içinde boş bir tampon çal
  try{const b=AC.createBuffer(1,1,22050),sr=AC.createBufferSource();sr.buffer=b;sr.connect(AC.destination);sr.start(0)}catch(e){}}}
['touchstart','touchend','click','keydown','pointerup'].forEach(e=>addEventListener(e,sesAc,{passive:true,capture:true}));
// arka plandan dönünce ses yeniden açılmalı: sonraki dokunuş açar
document.addEventListener('visibilitychange',()=>{if(!document.hidden)sesElOk=false});
// tesis iframe'indeki dokunuşlar da sesi açsın (oyun tesiste başlıyor)
setInterval(()=>{const fr=document.getElementById('tesisF');try{const w=fr&&fr.contentWindow;if(w&&!w.__sesBag){w.__sesBag=1;['touchstart','touchend','click','pointerup'].forEach(e=>w.addEventListener(e,sesAc,{passive:true,capture:true}))}}catch(e){}},1000);
// Ayarlar > Sesi dene: sesi açar, çalar ve durumu yazar
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-f=sesDene]');if(!b)return;e.stopPropagation();sesAc();
 setTimeout(()=>{let AC=null;try{AC=window.__oyunAC&&window.__oyunAC()}catch(x){}const st=AC?AC.state:'yok';try{window.oyunSes&&window.oyunSes('kutla')}catch(x){}
  const d=document.getElementById('sesDurum');if(d)d.textContent=window.SET&&SET.ses===false?'Ses efektleri kapalı: yukarıdan aç.':st==='running'?'Ses motoru çalışıyor. Duymuyorsan telefonun ses seviyesini ve yandaki sessiz düğmesini kontrol et.':`Ses motoru açılamadı (${st}). Ekrana bir kez daha dokunup yeniden dene.`},250)},true);
window.oyunSesAc=sesAc;

/* ---------- Büyüt paneli ---------- */
const HAT=[['kereste','Kereste','Bant 1',null,null,null,'Kereste hattı'],['kereste','İkinci kereste bandı','Bant 1B','bant2','bant2','bant2Kur','İkinci kereste bandı'],['sunta','Sunta','Bant 2','sunta','suntaHat','suntaKur','Sunta hattı'],['mobilya','Mobilya','Bant 3','mobilya','mobHat','mobilyaKur','Mobilya hattı'],
 ['gıda','Gıda (süt ürünleri)','Bant 4','gida','gidaHat','gidaKur','Gıda hattı'],['tekstil','Tekstil','Bant 5','tekstil','tekHat','tekstilKur','Tekstil hattı'],['kimya','Kimya (boya, vernik)','Bant 6','kimya','kimHat','kimyaKur','Kimya hattı'],
 ['yapı','Yapı malzemesi','Bant 7','yapi','yapiHat','yapiKur','Yapı malzemesi hattı'],['metal','Metal (raf, profil)','Bant 8','metal','metHat','metalKur','Metal hattı']];
const hedefYaz=h=>`<ul>${h.r.map(x=>{const p=Math.min(1,x.h?x.v/x.h:1),ok=x.v>=x.h;return`<li class="${ok?'ok':''}">${ok?'✓':'○'} ${x.ad} <span style="color:#64748b">${x.h>=1e5?'%'+Math.floor(p*100):`${f(Math.min(x.v,x.h))}/${f(x.h)}`}</span><i><u style="width:${p*100}%"></u></i></li>`}).join('')}</ul>`;
function liste(){const S=C.S(),A=C.AYAR,HL=h=>C.hedefListe(h||{}),o=[];
 // dönem
 {const n=(S.donem||0)+1,D=A.donemler[n];if(D){const h=HL(D.hedef);o.push({g:'d',ic:'🏢',ad:`${D.ad} dönemi`,ac:`Yeni şehirler, terminal, yeni hatlar açılır. Geçiş ₺${f(D.fiyat)}, sonra ayda ₺${f(D.gider[1])} ofis gideri.`,h,fiyat:D.fiyat,ok:false,hazir:h.tamam,yap:()=>C.donemAtla(),git:()=>goScr('hedef')})}}
 for(const[u,ad,bn,k,fl,fn,bas]of HAT){if(!k){o.push({g:'h',u,ad,bn,ok:true,ac:`Vardiyada ${(A.bantSv[(S.bantSv||1)-1]||{}).palet||28} palet. Tomruktan kereste: oyunun temeli.`});continue}
  const U=A[k],h=HL(U.hedef);if(k==='mobilya'&&!S.suntaHat){h.r.unshift({ad:'Sunta hattı kurulu olsun',v:0,h:1});h.tamam=false}
  o.push({g:'h',u,ad,bn,ok:!!S[fl],h,fiyat:U.fiyat,hazir:h.tamam,yap:()=>C[fn](),bas,kr:k,ac:`Vardiyada ${U.palet} palet · kurulum ₺${f(U.fiyat)} · ekip ayda ₺${f(U.maas)}${U.kw?` · +${U.kw} kW`:''}`})}
 {const sv=S.bantSv||1,L=A.bantSv[sv];o.push({g:'t',ic:'⚙️',ad:L?`Üretim bandı seviye ${sv+1}`:`Üretim bandı seviye ${sv}`,ok:!L,h:L?HL(L.hedef):null,fiyat:L&&L.fiyat,hazir:L&&HL(L.hedef).tamam,yap:()=>C.bantYukselt(),bas:'Üretim bandı',ac:L?`Vardiyada ${A.bantSv[sv-1].palet} → ${L.palet} palet · ek maaş ayda ₺${f(L.maas)} · +${L.kw} kW`:'En yüksek seviyede'})}
 {const sv=S.depoSv||0,Cd=A.depoSv[sv],N=A.depoSv[sv+1];if(sv===0&&!S.depoRaf)o.push({g:'t',ic:'📦',ad:'Depoya ek raf sırası',ok:false,hazir:true,her:1,fiyat:Cd.raf.fiyat,yap:()=>C.depoRafKur(),bas:'Depo',ac:`+${Cd.raf.kap} palet · ayda ₺${f(Cd.raf.aylik)}`});
  o.push({g:'t',ic:'🏬',ad:N?`Depo: ${N.ad}`:`Depo: ${Cd.ad}`,ok:!N,h:N?HL(N.hedef):null,fiyat:N&&N.fiyat,hazir:N&&HL(N.hedef).tamam,yap:()=>C.depoBuyut(),bas:'Depo',ac:N?`${A.depoKap} → ${N.kap} palet · ayda ₺${f(N.aylik)} kira ve operatör`:'En büyük depo'})}
 {const t=C.tankBilgi();if(!t.var){const h=C.hedefDurum('tank');o.push({g:'t',ic:'⛽',ad:'Mazot tankı',ok:false,h,fiyat:A.yatirim.tank.fiyat,hazir:h.tamam,yap:()=>C.yatirimAl('tank'),git:()=>window.panelAc&&panelAc('gider'),ac:`${f(A.tankSv[0].kap)} L · toptan mazot %8 ucuz`})}
  else{const N=t.sonraki;o.push({g:'t',ic:'⛽',ad:N?`Mazot tankı: ${f(N.kap)} L`:`Mazot tankı ${f(t.kap)} L`,ok:!N,h:N?N.hedef:null,fiyat:N&&N.fiyat,hazir:N&&N.hedef.tamam,yap:()=>C.tankBuyut(),ac:N?`${f(t.kap)} → ${f(N.kap)} L · ayda ₺${f(N.aylik)} · zamdan önce doldurmak kazandırır`:'En büyük tank'})}}
 if((S.rampa||1)<2)o.push({g:'t',ic:'🚚',ad:'Mal çıkışı rampası 2',ok:false,hazir:true,her:1,fiyat:A.rampa2Fiyat,yap:()=>C.rampaKur(),ac:`İki araç aynı anda yüklenir · forklift operatörü ayda ₺${f(A.rampaMaas)}`});
 for(const k of['gunes','kuyu']){const Y=A.yatirim[k],h=C.hedefDurum(k);o.push({g:'t',ic:Y.ikon||'💡',ad:Y.ad,ok:!!S.yat[k],h,fiyat:Y.fiyat,hazir:h.tamam,yap:()=>C.yatirimAl(k),git:()=>window.panelAc&&panelAc('gider'),ac:k==='gunes'?`Tepe ${Y.kw} kW · fazlası ₺${String(Y.satis).replace('.',',')}/kWh satılır`:'Suyun çoğu kuyudan'})}
 for(const k in A.ofisler){const O=A.ofisler[k],h=HL({donem:O.donem});o.push({g:'o',ic:'🗂️',ad:O.ad+' ofisi',ok:!!(S.ofis||{})[k],h,fiyat:O.kur,hazir:h.tamam,yap:()=>C.ofisKur(k),bas:'Ofisler',ac:`${O.etki} Ayda ₺${f(O.maas)}.`})}
 return o}
const hazirSay=()=>{try{return liste().filter(x=>!x.ok&&x.hazir&&!x.her).length}catch(e){return 0}};
function satir(x,i){const S=C.S(),ic=x.u?(C.urunSvg?C.urunSvg(x.u,30):''):x.ic,durum=x.ok?'<span class="ch ok">kurulu</span>':x.hazir?'<span class="ch hz">＋ hazır</span>':'<span class="ch kl">🔒 kilitli</span>';
 const btn=x.ok?'':`<div class="bt">${x.hazir&&x.yap?`<button data-by="${i}" ${S.kasa>=(x.fiyat||0)?'':'disabled'}>${x.g==='d'?'Geç':'Kur'} · ${tl(x.fiyat||0)}</button>`:''}${x.bas||x.git?`<button class="s" data-bg="${i}">Göster</button>`:''}</div>`;
 return`<div class="byR ${x.ok?'ok':x.hazir?'hz':'kl'}"><div class="ic">${ic}</div><div class="md"><b>${x.bn?x.bn+' · ':''}${x.ad}</b>${durum}<p>${x.ac||''}</p>${!x.ok&&x.h&&!x.hazir?hedefYaz(x.h):''}${!x.ok&&x.hazir&&S.kasa<(x.fiyat||0)?`<p style="color:#b45309">Hedef tamam · kasada ₺${f((x.fiyat||0)-S.kasa)} eksik (Yönetim'de krediyle kurulabilir)</p>`:''}</div>${btn}</div>`}
let LS=[];
function panelCiz(){const P=$('#buyP');if(!P)return;const y=P.firstChild.scrollTop;LS=liste();const S=C.S();let ak=[];try{ak=C.aksakliklar()}catch(e){}
 const g=k=>LS.map((x,i)=>x.g===k?satir(x,i):'').join('');
 P.firstChild.innerHTML=`<h2>＋ Büyüt ve aç<button data-bk aria-label="Kapat">×</button></h2><p class="ip">Kasa ${tl(S.kasa)}. Hazır olanlar yeşil; kilitlilerin hedefi altında. Hepsi para ve aylık gider ister: zamanı sen seç.</p>
 ${ak.length?`<h3>Şimdi yapabileceklerin</h3>${ak.slice(0,5).map(([c,t])=>`<div class="byA"><i class="${c}"></i>${t}</div>`).join('')}`:''}
 ${LS.some(x=>x.g==='d')?`<h3>Sonraki dönem</h3>${g('d')}`:''}<h3>Üretim hatları · yeni ürünler</h3>${g('h')}<h3>Tesis</h3>${g('t')}<h3>Yönetim ofisleri</h3>${g('o')}`;
 P.firstChild.scrollTop=y}
function panelAcB(){if($('#buyP'))return;const P=document.createElement('div');P.id='buyP';P.innerHTML='<div role="dialog" aria-label="Büyüt"></div>';document.body.appendChild(P);panelCiz();
 P.addEventListener('click',e=>{if(e.target===P||e.target.closest('[data-bk]')){P.remove();return}const b=e.target.closest('[data-by],[data-bg]');if(!b)return;const x=LS[+(b.dataset.by??b.dataset.bg)];if(!x)return;
  if(b.dataset.by!=null){if(x.yap()){ses('kutla');try{window.oyunKutla&&window.oyunKutla('＋',x.ad,'Kuruldu. Aylık gideri ödeme listesine eklendi.')}catch(e){}}panelCiz();rozet();return}
  P.remove();if(x.git){x.git();return}goScr('yonetim');setTimeout(()=>{const t=[...document.querySelectorAll('#scrB .tile')].find(t=>{const h=t.querySelector('h3');return h&&h.textContent.startsWith(x.bas)});if(t){t.scrollIntoView({behavior:RMo?'auto':'smooth',block:'center'});t.classList.add('vurgu');setTimeout(()=>t.classList.remove('vurgu'),2000)}},RMo?50:500)})}
window.buyutAc=panelAcB;
// menüde düğme
{const r=$('#rail'),ref=r&&r.querySelector('button[data-s=terminal]');if(r&&ref){const b=document.createElement('button');b.className='buyR';b.type='button';b.innerHTML='<svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/><rect x="3" y="3" width="18" height="18" rx="5"/></svg>Büyüt<span class="bR" hidden></span>';b.onclick=panelAcB;r.insertBefore(b,ref)}}
const chip=document.createElement('button');chip.id='buyC';chip.type='button';chip.hidden=true;chip.onclick=panelAcB;document.body.appendChild(chip);
// v4.7: çipler sağdaki yazıların üstüne binmesin diye hız düğmelerinin soluna yerleşir
function yerles(el){const h=$('#hizK');if(h&&el&&el.parentNode!==h)h.insertBefore(el,h.firstChild);else if(!h&&el&&!el.parentNode)document.body.appendChild(el)}
let sonSay=-1;function rozet(){if(!C.hazir)return;const n=hazirSay(),r=$('#rail .bR');if(r){r.hidden=!n;r.textContent=n}
 chip.hidden=!n||!!$('#buyP')||!!$('#scr:not([hidden])');chip.textContent=`＋ ${n} Büyüt`;chip.title=`${n} büyütme hazır`;yerles(chip);
 if(sonSay>=0&&n>sonSay){try{window.toast&&toast('Yeni büyütme hazır: menüde ＋ Büyüt')}catch(e){}ses('gorev')}sonSay=n;if($('#buyP'))panelCiz()}
setInterval(rozet,2000);

/* ---------- Terminal rehberi ---------- */
if(C.termHTML){const eski=C.termHTML;C.termHTML=function(){let h=eski.apply(this,arguments);try{h=rehber()+h}catch(e){}return h}}
function rehber(){const S=C.S(),A=C.AYAR.terminal,SL=C.sehirListe(),ad=k=>(SL.find(x=>x.k===k)||{n:k}).n,t=C.T();
 const sip=k=>S.siparisler.find(o=>o.k===k&&!o.navlun&&C.sipKalan(o)>0);const ac=m=>C.termAcik(m);
 const sehir=m=>`<div class="sh">${A[m].sehir.map(k=>{const o=sip(k);return`<span class="${o?'v':''}">${ad(k)}${o?` · ${C.sipKalan(o)} palet`:''}</span>`}).join('')}</div>`;
 const hz=[];for(const m of['gar','hava'])if(ac(m))for(const k of A[m].sehir){const o=sip(k);if(!o)continue;const tk=C.termTeklif(m,o);hz.push(`<button data-t="${m}:${o.id}" ${tk.yetmez||S.kasa<tk.ucret?'disabled':''}>${m==='gar'?'🚆 Trenle':'✈️ Uçakla'} ${o.n} · ${tk.adet} palet<small>₺${f(tk.ucret)} ücret · varış ${C.sure(tk.varis-t)} · sipariş süresi ${C.sure(o.son-t)}${tk.yetmez?' · depoda yük yetmiyor':''}</small></button>`)}
 const kapali=['gar','hava','liman'].filter(m=>!ac(m)).map(m=>`${{gar:'Gar',hava:'Havalimanı',liman:'Liman'}[m]} ${C.AYAR.donemler[A[m].donem].ad} döneminde açılır`);
 return`<details class="trR" ${(S.term||[]).length?'':'open'}><summary>Terminalden nasıl mal gönderilir?</summary><ol><li><b>Tren ve uçak siparişe gider:</b> aşağıdaki şehirlerden birine sipariş gelince (haritada şehir kartı) burada "Gönder" düğmesi çıkar. Araç gerekmez, yük depodan alınır.</li><li><b>Gemi siparişsiz gider:</b> Liman kartında ürünü seç, depoda konteyner dolusu palet olsun, ülke seçip "Konteyner gönder"e bas. Ödeme varışta € olarak gelir.</li><li>Yük kalkış saatinde yola çıkar; yukarıdaki panoda ve aşağıda canlı izlenir.</li></ol>
 ${ac('gar')?`<b style="font-size:12.5px">🚆 Demiryolu şehirleri</b>${sehir('gar')}`:''}${ac('hava')?`<b style="font-size:12.5px">✈️ Havalimanlı şehirler</b>${sehir('hava')}`:''}
 ${hz.length?`<div class="hz">${hz.join('')}</div>`:ac('gar')||ac('hava')?`<small class="m">Şu an bu şehirlerde açık sipariş yok. Mavi olanlarda sipariş vardır.</small>`:''}
 ${kapali.length?`<small class="m">🔒 ${kapali.join(' · ')}</small>`:''}</details>`}

/* ---------- ihale kartı (v4.7: teklif verdikten sonra da açılır) ---------- */
let ihKuc=false,ihId=0,ihGor=false;
function ihChip(t){let Ch=$('#ihC');if(!Ch){Ch=document.createElement('button');Ch.id='ihC';Ch.type='button';Ch.onclick=()=>{ihKuc=false;ihGor=true;ihCiz()}}Ch.textContent=t;yerles(Ch);return Ch}
function ihKart(){let K=$('#ihK');if(K)return K;K=document.createElement('div');K.id='ihK';K.setAttribute('role','dialog');document.body.appendChild(K);
 K.addEventListener('click',e=>{const b=e.target.closest('[data-ih]');if(!b)return;e.preventDefault();const a=b.dataset.ih;
  if(a==='kuc'){ihKuc=true;ihGor=false;ihCiz();return}if(a==='gec'){C.ihaleGec();K.remove();return}if(C.ihaleTeklif(+a)){ses('para');ihGor=false;ihCiz()}});return K}
function ihCiz(){const x=C.hazir&&C.ihale?C.ihale():null;let K=$('#ihK'),Ch=$('#ihC');
 if(!x){K&&K.remove();Ch&&Ch.remove();return}
 if(x.id!==ihId){ihId=x.id;ihKuc=false;ihGor=false}
 const dk=Math.max(0,Math.ceil(x.kalan)),engel=$('#yolK')||$('#buyP');
 if(x.durum==='teklif'){
  if(!ihGor||engel){K&&K.remove();ihChip(`📋 Sonuç ${dk} dk`);return}
  Ch&&Ch.remove();K=ihKart();const s_=x.sec_[x.sec]||x.sec_[1],top=s_.fiyat*x.adet;
  K.innerHTML=`<h4><span>📋 İhale · ${x.kim}</span><button data-ih="kuc">Kapat</button></h4><p><b>${x.n}</b>: ${x.adet} palet kereste, teslim ${x.gun} gün içinde. Teklifin zarfta, sonuç <b>${dk} oyun dk</b> sonra açıklanır.</p>
  <div class="ihS"><div>Teklifin<b>${s_.ad}</b></div><div>Palet · toplam<b>₺${f(s_.fiyat)}</b>₺${f(top)}</div><div>Kazanma şansı<b>%${Math.round((x.sans!=null?x.sans:s_.sans)*100)}</b></div></div>
  <div class="z"><div style="width:${Math.min(100,dk/C.AYAR.ihale.sonuc*100)}%"></div></div><small>Kazanırsan %${Math.round(x.teminat*100)} kesin teminat (~₺${f(top*x.teminat)}) o an kasadan çekilir: kasada bulundur, yoksa ihale düşer ve itibar −2. Sipariş bitince teminat geri gelir. Dosya bedeli ₺${f(x.dosya)} ödendi.</small>`;return}
 if(ihKuc||engel){K&&K.remove();ihChip(`📋 İhale ${dk} dk`);return}
 Ch&&Ch.remove();K=ihKart();
 const tut=x.sec_[1].fiyat*x.adet;
 K.innerHTML=`<h4><span>📋 İhale · ${x.kim}</span><button data-ih="kuc">Sonra bak</button></h4><p><b>${x.n}</b>: ${x.adet} palet kereste, teslim ${x.gun} gün içinde. Kazanırsan sipariş olur; %${Math.round(x.teminat*100)} kesin teminat (~₺${f(tut*x.teminat)}) yatırılır, bitirirsen geri gelir, bitiremezsen yanar. Dosya bedeli ₺${f(x.dosya)}.</p>
 <div class="s">${x.sec_.map((s,i)=>`<button data-ih="${i}"><b>${s.ad}</b>palet ₺${f(s.fiyat)}<br>toplam ₺${f(s.fiyat*x.adet)}<br>kazanma <em>%${Math.round(s.sans*100)}</em></button>`).join('')}</div>
 <div class="z"><div style="width:${Math.min(100,dk/C.AYAR.ihale.karar*100)}%"></div></div><small>Teklif için ${dk} oyun dk · şans itibarına ve rakiplerin gücüne bağlı · <a href="#" data-ih="gec" style="color:#64748b">bu ihaleye girme</a></small>`}
setInterval(ihCiz,700);
C.dinle&&C.dinle((e,a)=>{if(e==='ihale'){ses('siparis');try{window.oyunAtlaBitir&&oyunAtlaBitir('yeni ihale: '+a.n)}catch(x){}ihKuc=false;ihCiz()}
 if(e==='ihaleSon'&&a){if(a.ok){ses('kutla');try{window.oyunKutla&&oyunKutla('📋','İhale kazanıldı!',`${a.x.kim} · ${a.x.n}: ${a.x.adet} palet, ${a.x.gun} gün süre. Teminat sipariş bitince geri gelir.`)}catch(x){}try{window.oyunAtlaBitir&&oyunAtlaBitir('ihale kazanıldı')}catch(x){}}
  else if(!a.gec){ses('rakip');try{window.toast&&toast(a.tem?'İhale kazanıldı ama teminat yatırılamadı':'İhaleyi kaybettin: '+a.x.n)}catch(x){}}ihCiz()}
 if(e==='haftaOdeme'){ses('gider')}});
})();
