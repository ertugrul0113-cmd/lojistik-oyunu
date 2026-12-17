/* ===== v4.0 Sürükleyicilik: hız, ses, ödül, görevler, yol kararları, rakip patronu, miras borcu ===== */
(()=>{
const S_=()=>CORE.S(),f=n=>Math.round(n).toLocaleString('tr-TR'),RMo=matchMedia('(prefers-reduced-motion: reduce)').matches;
const css=document.createElement('style');css.textContent=`
#hizK{position:fixed;z-index:61;right:max(10px,env(safe-area-inset-right));bottom:calc(max(32px,calc(env(safe-area-inset-bottom) + 26px)) + 62px);display:flex;gap:6px}
#hizK button{border:0;border-radius:999px;background:#16191d;color:#fff;font:600 14px/1 inherit;padding:10px 0;min-width:50px;box-shadow:0 4px 14px #0003;cursor:pointer}
#hizK button[aria-pressed=true]{background:#e3141b}#hizK .atla{min-width:86px;background:#2a6df4}#hizK .atla[aria-pressed=true]{background:#f29d12}
body:not(.testHiz) #notBtn.hiz,body:not(.testHiz) #hiz20,body:not(.testHiz) #hiz30{display:none!important}
body.testHiz #hizK{bottom:calc(max(32px,calc(env(safe-area-inset-bottom) + 26px)) + 112px)}
@media (max-height:430px){#hizK{bottom:calc(max(18px,calc(env(safe-area-inset-bottom) + 14px)) + 34px)}#hizK button{padding:8px 0;min-width:40px;font-size:12px}#hizK .atla{min-width:70px}body.testHiz #hizK{bottom:calc(max(18px,calc(env(safe-area-inset-bottom) + 14px)) + 72px)}}
.pUc{position:fixed;z-index:95;pointer-events:none;font:700 18px/1 inherit;color:#13a36b;text-shadow:0 1px 0 #fff,0 0 8px #fff;white-space:nowrap;transform:translate(-50%,0);animation:pUc 1.6s ease-out forwards}
.pUc.eksi{color:#e3141b}.pUc.cek{color:#2a6df4}.pUc.buyuk{font-size:24px}
@keyframes pUc{0%{opacity:0;transform:translate(-50%,6px) scale(.8)}15%{opacity:1;transform:translate(-50%,0) scale(1.1)}100%{opacity:0;transform:translate(-50%,-46px) scale(1)}}
#kasa.nab{animation:nab .5s ease-out}@keyframes nab{40%{transform:scale(1.18);color:#13a36b}}
#kutla{position:fixed;inset:0;z-index:96;display:grid;place-items:center;background:#0006;animation:kGir .25s ease-out}
#kutla .k{position:relative;background:#fff;border-radius:20px;padding:22px 26px;text-align:center;max-width:min(420px,88vw);box-shadow:0 20px 60px #0005;animation:kZip .45s cubic-bezier(.2,1.6,.4,1)}
#kutla .r{font-size:44px;line-height:1}#kutla h2{margin:8px 0 4px;color:#e3141b;font-size:22px}#kutla p{margin:0;color:#444;font-size:14px;line-height:1.45}
#kutla small{display:block;margin-top:12px;color:#999;font-size:11px}
#kutla i{position:fixed;top:-10px;width:8px;height:14px;border-radius:2px;animation:kKon 2.4s linear forwards}
@keyframes kGir{from{opacity:0}}@keyframes kZip{from{transform:scale(.6);opacity:0}}
@keyframes kKon{to{transform:translate(var(--x),110vh) rotate(var(--r))}}
#gorK{position:fixed;z-index:58;left:calc(var(--rail,64px) + 12px);top:calc(max(10px,env(safe-area-inset-top)) + 62px);width:min(290px,42vw);background:#fffffff2;border-radius:14px;box-shadow:0 6px 22px #0002;font-size:12px;overflow:hidden}
body.tesis #gorK{left:max(12px,env(safe-area-inset-left));top:calc(max(10px,env(safe-area-inset-top)) + 64px)}
#gorK>button{all:unset;display:flex;gap:6px;align-items:center;width:100%;box-sizing:border-box;padding:8px 10px;cursor:pointer;font-weight:700;color:#16191d}
#gorK>button b{color:#e3141b}#gorK>button span{margin-left:auto;color:#888;font-weight:600}
#gorK ul{list-style:none;margin:0;padding:0 10px 8px}#gorK li{padding:6px 0;border-top:1px solid #eee}
#gorK li .a{display:flex;justify-content:space-between;gap:8px;font-weight:600;color:#222}#gorK li .a em{font-style:normal;color:#666;font-weight:500;white-space:nowrap}
#gorK li .c{height:5px;background:#eee;border-radius:3px;margin-top:4px;overflow:hidden}#gorK li .c div{height:100%;background:#13a36b;border-radius:3px;transition:width .4s}
#gorK li small{color:#888;display:block;margin-top:3px}#gorK ul{max-height:calc(100dvh - 150px);overflow:auto}#gorK li.mir .c div{background:#2a6df4}
#gorK.kapali ul{display:none}#gorK.kapali{width:auto;max-width:min(300px,46vw)}#gorK .oz i{font-style:normal;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0}#gorK .oz em{font-style:normal;background:#eee;border-radius:8px;padding:1px 6px;color:#555;font-size:11px}#gorK .oz b{white-space:nowrap}#gorK .ozc{height:3px;background:#eee}#gorK .ozc div{height:100%;background:#13a36b;transition:width .4s}
#gorK li.yeni{animation:gYeni .9s ease-out}@keyframes gYeni{0%{background:#fff3c4}100%{background:transparent}}
#yolK{position:fixed;z-index:90;left:50%;bottom:max(14px,env(safe-area-inset-bottom));transform:translateX(-50%);width:min(520px,calc(100vw - 24px));background:#fff;border-radius:16px;box-shadow:0 14px 44px #0004;padding:12px 14px;animation:yGir .3s ease-out}
@keyframes yGir{from{transform:translate(-50%,30px);opacity:0}}
#yolK h4{margin:0 0 2px;font-size:13px;color:#e3141b}#yolK p{margin:0 0 8px;font-size:13px;color:#222;line-height:1.4}
#yolK .s{display:grid;grid-template-columns:1fr 1fr;gap:8px}#yolK .s button{border:1px solid #ddd;background:#f7f7f8;border-radius:12px;padding:8px 10px;text-align:left;font:inherit;font-size:12px;cursor:pointer;color:#222}
#yolK .s button b{display:block;font-size:13px;margin-bottom:2px}#yolK .s button:first-child{border-color:#16191d33}
#yolK .z{height:4px;background:#eee;border-radius:2px;margin-top:8px;overflow:hidden}#yolK .z div{height:100%;background:#f29d12}
#yolK small{color:#888;font-size:11px}
#rkM{position:fixed;z-index:89;left:50%;top:calc(max(10px,env(safe-area-inset-top)) + 84px);transform:translateX(-50%);width:min(360px,calc(100vw - 24px));display:flex;gap:10px;align-items:flex-start;background:#16191d;color:#fff;border-radius:14px;padding:10px 12px;box-shadow:0 10px 30px #0005;animation:rGir .35s ease-out;cursor:pointer}
@keyframes rGir{from{transform:translate(-50%,-20px);opacity:0}}
#rkM .av{flex:none;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;font-weight:800;font-size:14px;background:#5b6470;border:2px solid #fff3}
#rkM .av.b{background:#26457a}#rkM b{font-size:12px;display:block;color:#ffb3b5}#rkM p{margin:2px 0 0;font-size:13px;line-height:1.35}
@media (max-height:430px){#gorK{font-size:11px;top:calc(max(8px,env(safe-area-inset-top)) + 52px)}#gorK li{padding:4px 0}#yolK{padding:9px 11px}#yolK p{font-size:12px;margin-bottom:6px}#rkM{top:calc(max(8px,env(safe-area-inset-top)) + 80px)}}
@media (prefers-reduced-motion: reduce){.pUc,#kutla,#kutla .k,#yolK,#rkM,#gorK li.yeni{animation:none}}`;
document.head.appendChild(css);

/* ---------- ses: WebAudio ile kodla üretilir, dosya yok ---------- */
let AC=null,MAS=null;
const sesAcik=()=>SET.ses!==false;
function acx(){if(AC)return AC;try{AC=new(window.AudioContext||window.webkitAudioContext)();MAS=AC.createGain();MAS.gain.value=.28;MAS.connect(AC.destination)}catch(e){AC=null}return AC}
addEventListener('pointerdown',()=>{const a=acx();if(a&&a.state==='suspended')a.resume()},{passive:true});
function ton(fr,t0,dur,tip,vol,fr2){const a=AC,o=a.createOscillator(),g=a.createGain();o.type=tip||'sine';o.frequency.setValueAtTime(fr,a.currentTime+t0);if(fr2)o.frequency.exponentialRampToValueAtTime(fr2,a.currentTime+t0+dur);
 g.gain.setValueAtTime(0,a.currentTime+t0);g.gain.linearRampToValueAtTime(vol||.5,a.currentTime+t0+.012);g.gain.exponentialRampToValueAtTime(.001,a.currentTime+t0+dur);o.connect(g);g.connect(MAS);o.start(a.currentTime+t0);o.stop(a.currentTime+t0+dur+.05)}
function gurultu(t0,dur,vol,fr,q){const a=AC,n=Math.floor(a.sampleRate*dur),b=a.createBuffer(1,n,a.sampleRate),d=b.getChannelData(0);let l=0;for(let i=0;i<n;i++){l=(l+.02*(Math.random()*2-1))/1.02;d[i]=l*3.5}
 const s=a.createBufferSource();s.buffer=b;const fl=a.createBiquadFilter();fl.type='lowpass';fl.frequency.value=fr||400;fl.Q.value=q||1;const g=a.createGain();g.gain.setValueAtTime(0,a.currentTime+t0);g.gain.linearRampToValueAtTime(vol||.6,a.currentTime+t0+.08);g.gain.exponentialRampToValueAtTime(.001,a.currentTime+t0+dur);s.connect(fl);fl.connect(g);g.connect(MAS);s.start(a.currentTime+t0)}
const SES={
 para(){ton(1318,0,.12,'triangle',.35);ton(1760,.07,.28,'triangle',.35)},
 paraBuyuk(){[1046,1318,1568,2093].forEach((x,i)=>ton(x,i*.06,.3,'triangle',.3))},
 gider(){ton(330,0,.18,'sine',.35,220)},
 korna(){ton(392,0,.32,'sawtooth',.12);ton(494,0,.32,'sawtooth',.1);ton(392,.4,.22,'sawtooth',.1);ton(494,.4,.22,'sawtooth',.08)},
 motor(){gurultu(0,1.1,.7,180,4)},
 bip(){ton(1000,0,.08,'square',.12);ton(1000,.16,.08,'square',.12)},
 teslim(){ton(784,0,.22,'sine',.4);ton(988,.15,.35,'sine',.4)},
 siparis(){ton(880,0,.1,'triangle',.35);ton(1175,.09,.2,'triangle',.35)},
 uyari(){ton(660,0,.16,'square',.12);ton(523,.18,.16,'square',.12);ton(660,.36,.16,'square',.12)},
 rakip(){ton(147,0,.4,'sawtooth',.14);ton(139,.35,.55,'sawtooth',.14)},
 fren(){gurultu(0,.5,.4,2600,.7)},
 telsiz(){gurultu(0,.12,.25,3000,1);ton(1400,.12,.07,'square',.08);ton(1400,.22,.07,'square',.08)},
 kutla(){[523,659,784,1046,784,1046].forEach((x,i)=>ton(x,i*.11,i>4?.6:.22,'triangle',.35))},
 gorev(){ton(988,0,.12,'triangle',.3);ton(1319,.1,.3,'triangle',.3)}};
function cal(k){if(!sesAcik())return;const a=acx();if(!a||a.state!=='running')return;try{SES[k]()}catch(e){}}
function tit(p){if(SET.tit&&navigator.vibrate)try{navigator.vibrate(p)}catch(e){}}
window.oyunSes=cal;

/* ---------- kasa sayacı ve uçan para ---------- */
window.kasaAnim=(k,v)=>{const s=k._v;k.style.color=v<0?'#ff6b70':'';if(s===undefined||document.hidden||RMo||Math.abs(v-s)<500){k._v=v;cancelAnimationFrame(k._r);k.textContent='₺'+f(v);return true}
 const t0=performance.now(),d=Math.min(900,300+Math.log10(Math.abs(v-s))*120),from=k._a!==undefined?k._a:s;k._v=v;cancelAnimationFrame(k._r);
 const ad=n=>{const e=Math.min(1,(n-t0)/d),x=from+(v-from)*(1-Math.pow(1-e,3));k._a=x;k.textContent='₺'+f(x);if(e<1)k._r=requestAnimationFrame(ad);else k._a=undefined};k._r=requestAnimationFrame(ad);return true};
const GELIR_DIS={kredi:1,mevduat:1,doviz:1};
let birik={a:0,e:0},birT=0;
function ucur(m,yazi){const k=document.getElementById('kasa');let x=innerWidth/2,y=70;if(k){const r=k.getBoundingClientRect();if(r.width&&!document.body.classList.contains('tesis')){x=r.left+r.width/2;y=r.bottom+4}}
 const d=document.createElement('div');d.className='pUc'+(m<0?' eksi':'')+(Math.abs(m)>=50000?' buyuk':'');d.textContent=yazi||((m<0?'−₺':'+₺')+f(Math.abs(m)));if(yazi)d.classList.add('cek');d.style.left=x+'px';d.style.top=y+'px';document.body.appendChild(d);setTimeout(()=>d.remove(),1700);
 if(m>0&&k){k.classList.remove('nab');void k.offsetWidth;k.classList.add('nab')}}
function paraOlay(a){if(!a||!a.m||GELIR_DIS[a.kat])return;if(a.m>0)birik.a+=a.m;else birik.e+=a.m;clearTimeout(birT);birT=setTimeout(()=>{const{a:ar,e:ek}=birik;birik={a:0,e:0};
  if(ar>=300){ucur(ar);cal(ar>=50000?'paraBuyuk':'para');tit(ar>=50000?[20,40,20]:15)}
  if(ek<=-20000){setTimeout(()=>{ucur(ek);cal('gider')},ar>=300?350:0)}},220)}

/* ---------- kutlama penceresi ---------- */
let kutlaQ=[];
function kutla(r,b,p,buyuk){kutlaQ.push([r,b,p,buyuk]);if(!document.getElementById('kutla'))kutlaGoster()}
function kutlaGoster(){const x=kutlaQ.shift();if(!x)return;const[r,b,p,buyuk]=x;const d=document.createElement('div');d.id='kutla';d.setAttribute('role','dialog');
 d.innerHTML=`<div class="k"><div class="r">${r}</div><h2>${b}</h2><p>${p}</p><small>Kapatmak için dokun</small></div>`;
 if(!RMo){const R=['#e3141b','#f29d12','#13a36b','#2a6df4','#ffd23f'];for(let i=0;i<(buyuk?70:34);i++){const c=document.createElement('i');c.style.left=Math.random()*100+'vw';c.style.background=R[i%R.length];c.style.setProperty('--x',(Math.random()*120-60)+'px');c.style.setProperty('--r',(Math.random()*900-450)+'deg');c.style.animationDelay=Math.random()*.6+'s';d.appendChild(c)}}
 document.body.appendChild(d);cal('kutla');tit([30,60,30,60,60]);const kapa=()=>{if(!d.isConnected)return;d.remove();setTimeout(kutlaGoster,250)};d.onclick=kapa;setTimeout(kapa,buyuk?6500:4200)}
window.oyunKutla=kutla;window.oyunUcur=ucur;

/* ---------- hız: 1×, 3× ve "sonraki olaya atla" ---------- */
const HZ={atla:null};
function hizKur(){if(document.getElementById('hizK'))return;const w=document.createElement('div');w.id='hizK';
 w.innerHTML=`<button data-h="1" aria-label="Normal hız">1×</button><button data-h="3" aria-label="Üç kat hız">3×</button><button class="atla" data-h="atla" aria-label="Sonraki olaya kadar hızlı ilerle">⏩ Atla</button>`;
 document.body.appendChild(w);w.onclick=e=>{const b=e.target.closest('button[data-h]');if(!b)return;const h=b.dataset.h;
  if(h==='atla'){if(HZ.atla)atlaBitir('durduruldu');else atlaBasla();return}
  atlaBitir();CORE.carpan=+h;SET.hiz=+h;saveSet();hizYaz();toast(h==='1'?'Normal hız':'Zaman 3 kat hızlı: giderler ve süreler de oyun saatine göre işler')};
 hizYaz();testHizGoster()}
function hizYaz(){const w=document.getElementById('hizK');if(!w)return;w.querySelectorAll('[data-h]').forEach(b=>{const h=b.dataset.h;
  b.setAttribute('aria-pressed',h==='atla'?!!HZ.atla:(!HZ.atla&&CORE.carpan===+h));if(h==='atla')b.textContent=HZ.atla?'⏸ Durdur':'⏩ Atla'})}
function beklenen(){const S=S_();return S.yolda.length+(S.tomrukYolda||[]).length+(S.sacYol||[]).length+(S.term||[]).length}
function atlaBasla(){const S=S_();if(!S)return;HZ.atla={onceki:CORE.carpan>=30?1:CORE.carpan,t0:CORE.T(),gun:Math.floor(CORE.T()/1440)};CORE.carpan=30;hizYaz();
 toast(beklenen()?'İleri sarılıyor: bir araç varınca, yeni sipariş gelince ya da bir karar gerekince durur':'Yolda araç yok: gün bitene ya da bir olay olana kadar ileri sarılıyor')}
function atlaBitir(neden){if(!HZ.atla)return;const o=HZ.atla.onceki;HZ.atla=null;CORE.carpan=o;hizYaz();if(neden&&neden!=='durduruldu')toast('Durdu: '+neden)}
window.oyunAtlaBitir=atlaBitir;window.testHizGoster=()=>document.body.classList.toggle('testHiz',!!SET.test);
setInterval(()=>{if(!HZ.atla||!CORE.hazir)return;const t=CORE.T();if(Math.floor(t/1440)!==HZ.atla.gun)atlaBitir('yeni gün başladı');else if(t-HZ.atla.t0>1440)atlaBitir('bir gün geçti');
 else if(CORE.carpan!==30){HZ.atla=null;hizYaz()}},250);
setInterval(()=>{const w=document.getElementById('hizK');if(w&&!HZ.atla){const a=w.querySelector('[aria-pressed=true]');if(!a||+a.dataset.h!==CORE.carpan)hizYaz()}},1000);

/* ---------- görevler: kısa hedefler, küçük ödüller (ZOR OYUN: para değil itibar) ---------- */
const GV=()=>{const S=S_();if(!S.gorev||!S.gorev.c)S.gorev=Object.assign({l:[],i:(S.teslimSayisi||0)>3?99:0,ok:0,c:{},sonT:0},S.gorev||{});const c=S.gorev.c;['sehir','palG','satG'].forEach(k=>c[k]=c[k]||{});return S.gorev};
const gun=()=>Math.floor(CORE.T()/1440)+1;
const OGRET=[
 {tip:'sefer',n:1,ad:'İlk seferi yola çıkar',ip:'Haritada siparişli şehre dokun, kartta Gönder'},
 {tip:'teslim',n:1,ad:'İlk teslimatı yap',ip:'Araç vardığında teslim olur; beklerken ⏩ Atla'},
 {tip:'tomruk',n:1,ad:'Tomruk siparişi ver',ip:'Tesis > Mal girişi ya da otomatik tedarik'},
 {tip:'tamam',n:1,ad:'Bir siparişi baştan sona bitir',ip:'Kalan paletler bitince ödeme tek seferde gelir'},
 {tip:'palet',n:40,ad:'40 palet teslim et',ip:'Bant vardiyada üretir, araçlar taşır'}];
function sayac(k){const c=GV().c;if(k==='palG')return c.palG[gun()]||0;return c[k]||0}
function gorevYap(){const G=GV(),S=S_(),t=CORE.T(),L=G.l;
 if(G.i<OGRET.length&&!L.some(x=>x.og)){const o=OGRET[G.i];L.unshift({og:1,tip:o.tip,n:o.n,ad:o.ad,ip:o.ip,b0:sayac(o.tip),odul:{it:1},yeni:1})}
 const yan=L.filter(x=>!x.og).length,hedefN=G.i<OGRET.length?1:3;
 if(yan<hedefN&&t-(G.sonT||0)>=60){const g=rastgeleGorev(L);if(g){g.yeni=1;L.push(g);G.sonT=t}else G.sonT=t}}
function rastgeleGorev(L){const S=S_(),t=CORE.T(),c=GV().c,var_=new Set(L.map(x=>x.tip)),A=[];const kap=S.araclar.reduce((a,x)=>a+(x.kap||10),0);
 const gunSon=Math.floor(t/1440)*1440+1440;
 if(!var_.has('palG')&&t%1440<900){const n=Math.max(10,Math.round(kap*1.2/5)*5);A.push({tip:'palG',n,ad:`Bugün ${n} palet teslim et`,b0:sayac('palG'),son:gunSon,odul:{it:1}})}
 const sip=S.siparisler.filter(o=>!o.navlun&&!L.some(x=>x.k===o.k));
 if(sip.length&&!var_.has('sehir')){const o=sip[Math.floor(Math.random()*sip.length)],n=Math.min(o.adet,Math.max(5,Math.round(kap/2)));A.push({tip:'sehir',k:o.k,n,ad:`${o.n} müşterisine ${n} palet götür`,b0:c.sehir[o.k]||0,son:t+2*1440,odul:{it:1}})}
 const rk=S.siparisler.find(o=>o.rakip&&t<o.rakip.t&&!(o.teslim>0));
 if(rk&&!var_.has('rakip'))A.push({tip:'rakip',k:rk.k,n:1,ad:`${rk.n} siparişini ${rk.rakip.ad}'ten önce kap`,ip:'Süre dolmadan bir araç yola çıksın',b0:c.rakip||0,son:rk.rakip.t,odul:{it:2}});
 if(!var_.has('seri')&&(S.teslimSayisi||0)>=3)A.push({tip:'seri',n:3,ad:'Üst üste 3 siparişli teslimatı zamanında yap',ip:'Geç kalan teslimat sayacı sıfırlar',b0:0,son:t+3*1440,odul:{it:1},seri0:c.seri||0});
 if(!var_.has('donusY')&&(S.donusIlan||[]).length)A.push({tip:'donusY',n:1,ad:'Bir dönüş yükü taşı',ip:'Şehir kartında “dönüş yükü al”',b0:c.donusY||0,son:t+2*1440,odul:{it:1}});
 if(!var_.has('itb')&&(S.itibar||50)<92){const n=Math.floor(S.itibar||50)+3;A.push({tip:'itb',n,ad:`İtibarı ${n}'e çıkar`,ip:'Zamanında teslim ve biten sipariş itibar getirir',b0:0,son:t+4*1440,odul:{tl:10000*((S.donem||0)+1)}})}
 if(!var_.has('satH')&&gun()>7){const s7=satis7();if(s7>0){const n=Math.round(s7*1.15/10000)*10000;A.push({tip:'satH',n,ad:`7 günde ₺${f(n)} satış yap`,ip:'Geçen 7 günün %15 fazlası',b0:0,bas:gun(),son:t+7*1440,odul:{it:2}})}}
 return A.length?A[Math.floor(Math.random()*A.length)]:null}
function satis7(b){const c=GV().c,g=gun();let s=0;for(let d=(b||g-7);d<(b?b+7:g);d++)s+=c.satG[d]||0;return s}
function ilerleme(x){const S=S_(),c=GV().c;switch(x.tip){
 case'seri':return (c.seri||0)>=x.seri0?(c.seri||0)-x.seri0:0;
 case'itb':return Math.floor(S.itibar||0);
 case'satH':{let s=0;for(let d=x.bas;d<x.bas+7;d++)s+=c.satG[d]||0;return s}
 case'sehir':return (c.sehir[x.k]||0)-x.b0;
 case'palG':return sayac('palG')-(x.gun===gun()?x.b0:(x.gun=gun(),x.b0=0));
 default:return sayac(x.tip)-x.b0}}
function gorevKontrol(){if(!CORE.hazir)return;const G=GV(),t=CORE.T();let deg=false;gorevYap();
 for(const x of G.l.slice()){const p=ilerleme(x);if(x.gun===undefined&&x.tip==='palG')x.gun=gun();
  if(p>=x.n){G.l=G.l.filter(z=>z!==x);G.ok++;if(x.og)G.i++;odulVer(x);deg=true}
  else if(x.son&&t>x.son){G.l=G.l.filter(z=>z!==x);deg=true;toast(`Görev süresi doldu: ${x.ad} (ceza yok)`)}}
 if(deg)gorevYap();gorevCiz()}
function odulVer(x){const S=S_(),o=x.odul||{};let y='';
 if(o.it){S.itibar=Math.min(100,+((S.itibar||50)+o.it).toFixed(2));S.itLog=[[gun(),o.it,'görev: '+x.ad],...(S.itLog||[])].slice(0,12);y=`itibar +${o.it}`}
 if(o.tl){CORE.odul(o.tl,`Görev ödülü: ${x.ad}`);y=`₺${f(o.tl)} müşteri primi`}
 cal('gorev');tit(25);toast(`✓ Görev tamam: ${x.ad} · ${y}`);
 if(x.og&&GV().i===OGRET.length)setTimeout(()=>kutla('🎓','Çıraklık bitti','İlk adımları tamamladın. Bundan sonra her an 3 görev açık: küçük hedefler, küçük ödüller. Asıl hedef dönem atlamak ve miras borcunu kapatmak.'),900)}
function gorevCiz(){const S=S_();if(!S)return;let w=document.getElementById('gorK');
 if(!w){w=document.createElement('div');w.id='gorK';if(!SET.gorAcik)w.classList.add('kapali');document.body.appendChild(w);w.addEventListener('click',e=>{if(e.target.closest('#gorK>button')){w.classList.toggle('kapali');SET.gorAcik=!w.classList.contains('kapali');saveSet();gorevCiz()}})}
 const G=GV(),t=CORE.T();const li=G.l.map(x=>{const p=Math.max(0,Math.min(x.n,ilerleme(x)));const top=x.tip==='satH'?`₺${f(p)} / ₺${f(x.n)}`:x.tip==='itb'?`${p}/${x.n}`:`${p}/${x.n}`;
  const od=x.odul.tl?`₺${f(x.odul.tl)}`:`itibar +${x.odul.it}`;const kal=x.son?` · ${CORE.sure(Math.max(0,x.son-t))} kaldı`:'';const yn=x.yeni?' class="yeni"':'';x.yeni=0;
  return`<li${yn}><div class="a">${x.og?'🎓 ':''}${x.ad}<em>${top}</em></div><div class="c"><div style="width:${Math.round(p/x.n*100)}%"></div></div><small>Ödül: ${od}${kal}${x.ip?' · '+x.ip:''}</small></li>`}).join('');
 const mk=(S.banka&&S.banka.kredi||[]).find(k=>k.miras);let mir='';
 if(mk){const od=mk.ana-mk.kalan;mir=`<li class="mir"><div class="a">🏚 Miras borcu<em>₺${f(mk.kalan)} kaldı</em></div><div class="c"><div style="width:${Math.round(od/mk.ana*100)}%"></div></div><small>Ay sonunda ₺${f(Math.min(mk.kalan,mk.taksit))} taksit · ${mk.vade-mk.kalanAy}/${mk.vade} ödendi</small></li>`}
 const ilk=G.l[0],kp=w.classList.contains('kapali'),ip=ilk?Math.max(0,Math.min(ilk.n,ilerleme(ilk))):0;
 const h=kp&&ilk?`<button aria-label="Görevleri aç" class="oz">🎯 <i>${ilk.ad}</i> <b>${ilk.tip==='satH'?Math.round(ip/ilk.n*100)+'%':ip+'/'+ilk.n}</b>${G.l.length>1?`<em>+${G.l.length-1}</em>`:''}<span>▾</span></button><div class="ozc"><div style="width:${Math.round(ip/ilk.n*100)}%"></div></div>`:`<button aria-label="Görevleri aç ya da kapat">🎯 Görevler <b>${G.l.length}</b><span>${kp?'▾':'▴'}</span></button><ul>${li}${mir}</ul>`;
 if(w._h!==h){w.innerHTML=h;w._h=h}
 const sc=document.getElementById('scr');w.hidden=!!(sc&&!sc.hidden&&!document.body.classList.contains('tesis'))}

/* ---------- yoldaki tır: karar olayları ---------- */
const yakit=(km)=>{const S=S_();return Math.round(km*.3*CORE.AYAR.mazotFiyat*(S.mazotC||1)/10)*10};
const YOL=[
 {k:'calisma',w:3,f:(y)=>({t:'Yol çalışması',s:'Önde tek şeride düşen yol çalışması var, kuyruk uzun.',o:[{b:'Kuyrukta bekle',d:45},{b:'Köy yolundan dolaş',d:15,tl:yakit(25),ne:'25 km fazla yol'}]})},
 {k:'yorgun',w:3,f:(y,a)=>({t:'Şoför yorgun',s:`${a&&a.sofor||'Şoför'} saatlerdir direksiyonda, molaya ihtiyacı var.`,o:[{b:'Mola versin',d:35},{b:'Devam etsin',d:0,risk:{p:.2,d:90,tl:9000+Math.round(Math.random()*9)*1000,it:-2,m:'Şoför uyuyakaldı, tır bariyere sürtündü'}}]})},
 {k:'kantar',w:2,f:()=>({t:'Kantar kontrolü',s:'Memur sevk irsaliyesinde eksik imza buldu.',o:[{b:'Belgeyi tesisten gönder',d:40},{b:'İdari para cezasını öde',d:5,tl:2800}]})},
 {k:'kestirme',w:2,f:(y)=>({t:'Kestirme yol',s:'Navigasyon dar bir köy yolundan kestirme öneriyor.',o:[{b:'Ana yoldan devam',d:0},{b:'Kestirmeden git',d:-20,risk:{p:.3,d:70,tl:4500,m:'Köy yolunda lastik patladı'}}]})},
 {k:'ucuz',w:2,ok:(y,a)=>!(a&&a.tur==='elektrikli tır'),f:(y)=>{const k=Math.max(200,Math.round((y.mazot||yakit(y.km*2))*.06/10)*10);return{t:'Ucuz mazot',s:'Yol üstünde mazotu %6 ucuz bir istasyon var.',o:[{b:'Durma, devam et',d:0},{b:'Depoyu burada doldur',d:15,tl:-k,ne:'tasarruf'}]}}},
 {k:'musteri',w:2,ok:(y)=>y.sip&&!y.navlun,f:(y)=>{const k=yakit(y.km*.2);return{t:'Müşteri aradı',s:`${y.n} müşterisinin rampası boşaldı, erken gelirsek memnun olacak.`,o:[{b:'Normal hızda git',d:0},{b:'Bas gaz',d:-25,tl:k,ne:'fazla yakıt',risk:{p:.2,tl:2200,m:'Radar cezası yendi'},iyi:{it:1,m:'Müşteri erken teslimden memnun'}}]}}},
 {k:'kaza',w:2,f:()=>({t:'Otoyol kapandı',s:'Önde zincirleme kaza var, otoyol iki yönde kapalı.',o:[{b:'Açılmasını bekle',d:60},{b:'Eski yoldan dolaş',d:20,tl:yakit(40),ne:'40 km fazla yol'}]})},
 {k:'yagmur',w:2,f:(y)=>({t:'Sağanak',s:'Bardaktan boşanırcasına yağmur başladı, yol kaygan.',o:[{b:'Yavaşla',d:20},{b:'Normal sür',d:0,risk:{p:.15,yuk:1,it:-1,m:'Frende yük kaydı, 1 palet hasarlı'}}]})}];
function secenekYaz(o,y){const p=[];if(o.d>0)p.push('+'+CORE.sure(o.d));else if(o.d<0)p.push('−'+CORE.sure(-o.d));else p.push('süre aynı');
 if(o.tl>0)p.push(`₺${f(o.tl)}${o.ne?' '+o.ne:''}`);if(o.tl<0)p.push(`₺${f(-o.tl)} ${o.ne||'kazanç'}`);
 if(o.risk){const r=o.risk,q=[];if(r.d)q.push('+'+CORE.sure(r.d));if(r.tl)q.push('₺'+f(r.tl));if(r.yuk)q.push(`1 palet (₺${f(y.fiyat||0)})`);if(r.it)q.push(`itibar ${r.it}`);p.push(`%${Math.round(r.p*100)} risk: ${q.join(', ')}`)}
 if(o.iyi)p.push(`itibar +${o.iyi.it}`);return p.join(' · ')}
let YK=null,yolSonT=0;
function yolKontrol(){if(!CORE.hazir)return;const S=S_(),t=CORE.T();
 const bek=S.yolda.find(y=>y.karar&&y.karar.sec===undefined);
 if(bek){if(t>=bek.karar.son){kararVer(bek,0,true)}else if(!YK||YK.y!==bek)kararGoster(bek);else kararSayac();return}
 if(YK){YK.el.remove();YK=null}
 if(t-(S.yolKararT||-999)<60)return;
 const n=S.araclar.length||1,sans=Math.min(.5,1.5/n);
 for(const y of S.yolda){if(y.firma||y.kd||y.karar||y.dur<40||t<y.t0)continue;const e=CORE.ilr(y,t);if(e<.35||e>.6)continue;y.kd=1;
  if(Math.random()>=sans)continue;const a=S.araclar.find(x=>x.id===y.arac);const L=YOL.filter(z=>!z.ok||z.ok(y,a));let r=Math.random()*L.reduce((s,z)=>s+z.w,0),Z=L[0];for(const z of L){r-=z.w;if(r<=0){Z=z;break}}
  const o=Z.f(y,a);const kal=(1-e)*y.dur;o.o.forEach(x=>{if(x.d<0&&-x.d>kal*.6)x.d=-Math.floor(kal*.6)});
  y.karar={k:Z.k,at:t,son:t+60,o};y.bek={at:t,d:1e7};S.yolKararT=t;CORE.kaydet();atlaBitir('yolda karar gerekiyor');cal('telsiz');tit([40,40,40]);kararGoster(y);return}}
function kararGoster(y){if(YK)YK.el.remove();const S=S_(),a=S.araclar.find(x=>x.id===y.arac),K=y.karar;const d=document.createElement('div');d.id='yolK';d.setAttribute('role','dialog');
 d.innerHTML=`<h4>📻 ${a?a.ad:'Araç'} · ${y.n} yolunda · ${K.o.t}</h4><p>${K.o.s} Tır yol kenarında senden haber bekliyor.</p><div class="s">${K.o.o.map((o,i)=>`<button data-i="${i}"><b>${o.b}</b>${secenekYaz(o,y)}</button>`).join('')}</div><div class="z"><div></div></div><small></small>`;
 document.body.appendChild(d);d.addEventListener('click',e=>{const b=e.target.closest('[data-i]');if(b)kararVer(y,+b.dataset.i)});YK={el:d,y};kararSayac()}
function kararSayac(){if(!YK)return;const K=YK.y.karar,t=CORE.T(),k=Math.max(0,K.son-t);YK.el.querySelector('.z div').style.width=(k/(K.son-K.at)*100)+'%';YK.el.querySelector('small').textContent=`Cevap vermezsen ${CORE.sure(k)} sonra şoför “${K.o.o[0].b}” yapar; o ana kadar beklediği süre de eklenir.`}
function kararVer(y,i,oto){const S=S_(),K=y.karar,o=K.o.o[i],t=CORE.T();K.sec=i;let d=o.d,ms=[o.b];
 if(o.tl)CORE.yolOde(o.tl,`${y.n} yolu: ${K.o.t.toLowerCase()} · ${o.b.toLowerCase()}`);
 if(o.risk&&Math.random()<o.risk.p){const r=o.risk;if(r.d)d+=r.d;if(r.tl)CORE.yolOde(r.tl,`${y.n} yolu: ${r.m.toLowerCase()}`);if(r.yuk&&y.fiyat){y.gelir=Math.max(0,(y.gelir||0)-y.fiyat);y.hasar=(y.hasar||0)+1}if(r.it)CORE.itibarDeg(r.it,r.m.toLowerCase());ms=['⚠ '+r.m+(r.d?` (+${CORE.sure(r.d)})`:'')+(r.tl?` · −₺${f(r.tl)}`:'')];cal('uyari');tit(200)}
 else if(o.iyi){CORE.itibarDeg(o.iyi.it,o.iyi.m.toLowerCase());ms.push(o.iyi.m)}
 const bekledi=t-K.at;y.bek={at:K.at,d:bekledi+d};
 if(oto)ms.unshift('Cevap gelmedi, şoför karar verdi:');toast(ms.join(' · '));cal(o.risk&&ms[0].startsWith('⚠')?'gider':'bip');
 if(YK){YK.el.remove();YK=null}CORE.kaydet()}

/* ---------- rakip patronları: Kenan Akın ve Selim Boğazlı ---------- */
const PATRON={a:{ad:'Kenan Akın',fir:'Akın Kereste',bas:'KA',
  kap:['{n} işi bizde. Kamyonun hâlâ rampada mı?','Müşteri beklemeyi sevmez. {n} siparişin için teşekkürler.','Babanın zamanında da böyleydi: hep bir adım geride.','{n}? Bizim tır çoktan yolda.'],
  kayb:['{n} bu sefer senin olsun. Bir dahakine o kadar hızlı olamazsın.','Şanslısın. {n} müşterisi beni arayacak, görürsün.'],
  sube:['{n}\'da şube açıyoruz. Oraya da gel bakalım.','{n} artık bizim bölgemiz.'],
  donem:['{d} mı olmuşsun? Tebrikler. Biz bir sonrakine bakıyoruz bile.'],
  satin:['Tesisi satmayı düşünürsen teklifim hazır. Babanın borcunu da üstlenirim.','Ay sonu zor geçti galiba. Kapım açık, tesise iyi fiyat veririm.']},
 b:{ad:'Selim Boğazlı',fir:'Boğaz Orman Ürünleri',bas:'SB',
  kap:['{n} siparişini biz üstlendik. Rekabet böyledir, kişisel değil.','Müşteri hız istiyor. {n} artık bizimle çalışıyor.'],
  kayb:['{n} sende kaldı. Tebrik ederim, iyi iş.'],
  sube:['{n} şubemiz yakında açılıyor. Pazar büyüyor, payımızı alacağız.'],
  donem:['{d} olmanız güzel. Pazarda büyük oyuncuyuz artık, ikimiz de.'],
  satin:['Zor bir ay. Bir ortaklık konuşmak isterseniz buradayım.']}};
let rkT=null;
function patron(id,tur,v){const P=PATRON[id]||PATRON.a,L=P[tur];if(!L)return;const S=S_(),t=CORE.T();S.patronT=S.patronT||{};if(tur!=='donem'&&t-(S.patronT[id]||-999)<90)return;S.patronT[id]=t;
 let m=L[Math.floor(Math.random()*L.length)];for(const k in v)m=m.split('{'+k+'}').join(v[k]);
 const old=document.getElementById('rkM');if(old)old.remove();clearTimeout(rkT);const d=document.createElement('div');d.id='rkM';d.setAttribute('role','status');
 d.innerHTML=`<div class="av ${id==='b'?'b':''}">${P.bas}</div><div><b>${P.ad} · ${P.fir}</b><p>${m}</p></div>`;document.body.appendChild(d);d.onclick=()=>d.remove();rkT=setTimeout(()=>d.remove(),7000);cal('rakip')}

/* ---------- olay dinleyici ---------- */
let mirasKalan=null,aySonuGun=-1;
CORE.dinle((e,a)=>{if(!CORE.hazir)return;const S=S_(),G=GV(),c=G.c;
 if(e==='para'){paraOlay(a);if(a&&a.m>0&&/satis|navlun|donus|cek|terminal|ihracat/.test(a.kat||''))c.satG[gun()]=(c.satG[gun()]||0)+a.m;
  if(a&&a.kat==='kredi'&&a.m<0){setTimeout(()=>{if(S.miras&&!S.mirasBitti&&!(S.banka.kredi||[]).some(k=>k.miras&&k.kalan>0)){S.mirasBitti=1;kutla('🏠','Miras borcu bitti!','Babandan kalan borcun son taksiti ödendi. Tesis artık tamamen senin. Kenan Akın\'ın satın alma teklifine gerek kalmadı.',1)}},800);
   if(S.kasa<60000&&aySonuGun!==gun()){aySonuGun=gun();setTimeout(()=>patron('a','satin',{}),2500)}}
  return}
 if(e==='sefer'&&a){c.sefer=(c.sefer||0)+1;const o=a.sip&&S.siparisler.find(x=>x.id===a.sip);if(o&&o.rakip&&CORE.T()<o.rakip.t&&!(o.teslim>0)){a.rk=o.rakip.id;c.rakip=(c.rakip||0)+1;setTimeout(()=>patron(o.rakip.id,'kayb',{n:o.n}),1500)}
  if(!a.firma){cal('korna');setTimeout(()=>cal('motor'),350)}}
 if(e==='teslim'&&a){c.teslim=(c.teslim||0)+1;c.palet=(c.palet||0)+(a.adet||0);c.palG[gun()]=(c.palG[gun()]||0)+(a.adet||0);c.sehir[a.k]=(c.sehir[a.k]||0)+(a.adet||0);if(a.sipOdendi)c.tamam=(c.tamam||0)+1;
  if(a.sip&&!a.navlun){if(a.gec)c.seri=0;else c.seri=(c.seri||0)+1}cal('teslim');atlaBitir(`${a.n} teslim edildi`);
  if((S.teslimSayisi||0)===1)setTimeout(()=>kutla('📦','İlk teslimat!',`${a.n} müşterisi ilk yükünü aldı. Her zamanında teslimat itibar getirir; itibar fiyatı ve sipariş sıklığını artırır.`),500)}
 if(e==='donus'&&a){if(a.donus&&a.donus.geldi)c.donusY=(c.donusY||0)+1;if(!a.firma){cal('korna');atlaBitir('araç tesise döndü')}}
 if(e==='cek'&&a){const C=CORE.AYAR.cek,gn=Math.round((a.vade-CORE.T())/1440),kir=Math.round(a.tutar*(1-C.kirdirAy*Math.max(0,gn/30)));
  setTimeout(()=>{ucur(a.tutar,`📄 ₺${f(a.tutar)} çek`);cal('siparis');
   notify({t:`Çek alındı: ${a.kim} · ₺${f(a.tutar)}`,s:`Para kasaya henüz girmedi. ${gn} gün vadeli, vadede (${CORE.sure(Math.max(0,a.vade-CORE.T()))} sonra) kasaya girer · karşılıksız riski %${Math.round(a.risk*100)} · beklemek istemezsen Banka'da hemen kırdır: +₺${f(kir)}`,u:1,go:()=>goScr('banka')})},700)}
 if(e==='cekSon'&&a){const c=a.c;if(a.ok){if(!c.kirdi){notify({t:`Çek tahsil edildi: ${c.kim}`,s:`+₺${f(c.tutar)} kasaya girdi`,go:()=>goScr('banka')})}}
  else{cal('uyari');notify({t:`Çek KARŞILIKSIZ: ${c.kim} · ₺${f(c.tutar)}`,s:`${c.kirdi?'Çek kırdırılmıştı: banka tutarı kasadan geri aldı. ':''}Avukata verildi, ${CORE.AYAR.cek.takipGun} gün sonra sonuç; %${Math.round(CORE.AYAR.cek.takipOran*100)} ihtimalle tahsil.`,u:1,go:()=>goScr('banka')})}}
 if(e==='tomrukSiparis')c.tomruk=(c.tomruk||0)+1;
 if(e==='tomruk'){cal('fren');atlaBitir('tomruk tırı geldi')}
 if(e==='siparis'&&a){cal('siparis');atlaBitir('yeni '+(a.navlun?'navlun ilanı':'sipariş')+': '+a.n)}
 if(e==='kilit'){cal('uyari');atlaBitir('acil uyarı')}
 if(e==='olay'&&a){atlaBitir('yeni duyuru')}
 if(e==='rakip'&&a){atlaBitir(`${a.ad} siparişi kaptı`);setTimeout(()=>patron(a.id,'kap',{n:a.n}),1200)}
 if(e==='rakipHaber'&&a){const p=(S.rakipPlan||[]).filter(x=>x.id===a.id).slice(-1)[0];const sh=p&&(CORE.sehirListe?CORE.sehirListe().find(x=>x.k===p.k):null);setTimeout(()=>patron(a.id,'sube',{n:sh?sh.n:'Yeni şehir'}),1500)}
 if(e==='donem'){const D=CORE.AYAR.donemler[a]||{};setTimeout(()=>kutla('🏆',`${D.ad||'Yeni dönem'} oldun!`,'Yeni şehirler, yeni yatırımlar açıldı. Giderler de büyüdü: ofis ve ekip her ay ödenecek.',1),300);setTimeout(()=>patron('a','donem',{d:D.ad||'Yeni dönem'}),7500)}
 if(e==='musteri'&&a)kutla('🤝',`${a.n} müşterisi büyüdü`,`Seviye ${a.sv}: siparişler daha büyük gelecek, ama palet fiyatında pazarlık da artar.`);
 if(e==='yatirim'){cal('kutla')}
 setTimeout(gorevKontrol,50)});

/* ---------- başlat ---------- */
function basla(){if(!CORE.hazir){setTimeout(basla,500);return}hizKur();if(SET.hiz===3&&CORE.carpan===1)CORE.carpan=3;hizYaz();gorevKontrol();
 setInterval(gorevKontrol,1000);setInterval(yolKontrol,250)}
if(document.readyState==='complete')basla();else addEventListener('load',basla);
})();
