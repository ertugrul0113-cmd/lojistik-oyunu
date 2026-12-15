// v2.2: kapalıyken sadece nakliye ilerler; tren 3 vagon, uçak 12 palet, gemide 5 konteyner ve fiyat doyması
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true});const errs=[];
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
const log=(k,v)=>console.log(k,JSON.stringify(v));
let p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2500);
// Bursa siparişine kamyon gönder, yükleme bitip yola çıkana kadar ilerlet
const y0=await p.evaluate(()=>{const S=CORE.S();const o=S.siparisler.find(x=>x.k==='bur')||S.siparisler[0];const r=CORE.gonder(o.k,o.n,250,false);return{k:o.k,r:!!r,yolda:S.yolda.length}});log('sefer',y0);
await p.evaluate(()=>{const b=document.querySelector('#notBtn');b&&b.click()});
await p.waitForFunction(()=>{const S=CORE.S(),y=S.yolda[0];return y&&CORE.T()>=y.t0+5},null,{timeout:90000});
await p.evaluate(()=>{const b=document.querySelector('#notBtn');b&&b.click()});
const once=await p.evaluate(()=>{const S=CORE.S(),y=S.yolda[0],t=CORE.T();return{gun:S.gun,t:Math.round(t),gecen:Math.round(t-y.t0),dur:y.dur,teslim:y.teslim,tomruk:Math.round(S.tomruk),depo:S.depo,uret:S.bugun.uretilen}});
await p.evaluate(()=>CORE.kaydet&&CORE.kaydet());await p.waitForTimeout(300);log('kapatmadan önce',once);
await p.close();
// 30 gerçek dakika önce kapanmış gibi yap (= 12 oyun saati nakliye)
p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{try{const r=JSON.parse(localStorage.getItem('lojistik_kayit'));if(r&&!sessionStorage.x){sessionStorage.x=1;r.kapanis=Date.now()-30*60000;localStorage.setItem('lojistik_kayit',JSON.stringify(r))}}catch(e){}});
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(3500);
log('açınca',await p.evaluate(()=>{const S=CORE.S(),y=S.yolda[0],t=CORE.T();return{gun:S.gun,t:Math.round(t),yolda:S.yolda.length,gecen:y?Math.round(t-y.t0):null,teslim:y?y.teslim:'bitti',teslimSay:S.teslimSayisi,kasa:Math.round(S.kasa),tomruk:Math.round(S.tomruk),depo:S.depo,kapali:S.kapaliSon}}));
// kapasiteler
await p.evaluate(()=>{const Z={m:7*60+30,d:5};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});window.adv=dk=>{for(let i=0;i<dk;i+=10){Z.m+=10;if(Z.m>=1440){Z.m-=1440;Z.d++;CORE.yeniGun()}CORE.tick()}};CORE.tick()});
log('tren',await p.evaluate(()=>{const S=CORE.S();S.donem=3;S.kasa=5e6;S.depo=300;S.term=[];S.siparisler=[];let o;for(let i=0;i<300;i++){S.siparisler=[];o=CORE.siparisUret();if(o&&['ank','esk','kon','ist'].includes(o.k)&&!o.urun)break}
 o.adet=o.top=150;const a=CORE.termTeklif('gar',o.id);const ok=CORE.termGonder('gar',String(o.id));const b2=CORE.termTeklif('gar',o.id);const ok2=CORE.termGonder('gar',String(o.id));
 return{a:{adet:a.adet,vagon:a.vagon,ucret:a.ucret,km:a.km},ok,b:{adet:b2.adet,vagon:b2.vagon,ucret:b2.ucret,ayniTren:b2.kalk===a.kalk},ok2,kalan:CORE.sipKalan(o),term:S.term.map(x=>x.adet)}}));
log('uçak',await p.evaluate(()=>{const S=CORE.S();S.term=[];S.siparisler=[];let o;for(let i=0;i<300;i++){S.siparisler=[];o=CORE.siparisUret();if(o&&['ank','izm','ist','ant'].includes(o.k)&&!o.urun)break}o.adet=o.top=30;const a=CORE.termTeklif('hava',o.id);CORE.termGonder('hava',String(o.id));const b2=CORE.termTeklif('hava',o.id);return{a:{adet:a.adet,ucret:a.ucret},b:{adet:b2.adet,sonraki:b2.kalk>a.kalk}}}));
log('gemi',await p.evaluate(()=>{const S=CORE.S();S.term=[];S.limanGec=[];S.depo=200;S.kasa=5e6;const r=[];for(let i=0;i<4;i++){const tk=CORE.limanTeklif('DE','kereste');r.push({eur:tk.eur,bos:tk.bos,ok:CORE.termGonder('liman','DE','kereste')})}
 for(const k of ['IT','RU'])r.push({k,bos:CORE.limanTeklif(k,'kereste').bos,ok:CORE.termGonder('liman',k,'kereste')});const ks=[...new Set(S.term.map(x=>x.kalk))].length;return{r,gemiSayisi:ks}}));
await p.evaluate(()=>goScr('terminal'));await p.waitForTimeout(600);await p.screenshot({path:'/tmp/claude-0/s/352157143435/scratchpad/term2.png'});
log('ERRS',errs);await b.close()})();
