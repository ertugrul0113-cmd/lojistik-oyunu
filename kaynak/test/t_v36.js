// v2.7 oyuncu notları: bant 4x, tomruk 24 t, rampada dolma, seri hatası, itibar, palet hedefleri, Hedefler, navlun, harita etiketi
const {chromium}=require('playwright');const fs=require('fs');const OUT=process.env.SHOT||'/tmp/';
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:1});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
const log=(k,v)=>console.log(k,JSON.stringify(v));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(3000);
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});
 window.adv=dk=>{for(let i=0;i<dk;i+=5){Z.m+=5;if(Z.m>=1440){Z.m-=1440;Z.d++;CORE.yeniGun()}CORE.tick()}};CORE.tick()});
log('sayılar',await p.evaluate(()=>({bant:CORE.AYAR.bantPaletVardiya,tir:CORE.AYAR.tomrukTir,tirTL:CORE.AYAR.tomrukTir*CORE.AYAR.tomrukTon,sv:CORE.AYAR.bantSv.map(x=>x.palet)})));
// 1) rampada dolma: depoda 4 palet, siparişsiz şehre gönder -> bekler
log('dolma',await p.evaluate(()=>{const S=CORE.S();S.siparisler=[];S.depo=4;S.kasa=1e6;const r=CORE.gonder('ist','İstanbul',160,false);const a=S.araclar[0];
 return{bekle:!!(r&&r.bekle),yolda:S.yolda.length,seri:S.seri.length,durum:CORE.aracDurum(a).t,bos:CORE.bosArac().length}}));
log('ikinci gönder (araç yok)',await p.evaluate(()=>{const S=CORE.S();const r=CORE.gonder('ank','Ankara',450,false);return{r:!!r,yolda:S.yolda.length,seri:S.seri.length}}));
log('dolunca çıkar',await p.evaluate(()=>{const S=CORE.S();S.depo=10;CORE.tick();window.adv(5);const y=S.yolda[0];return{yolda:S.yolda.length,adet:y&&y.adet,seri:S.seri.length}}));
// 2) sipariş serisi: 20 paletlik siparişte araç dönünce rampada bekler, şehir kartından ikinci araç çıkmaz
log('seri',await p.evaluate(()=>{const S=CORE.S();S.yolda=[];S.seri=[];S.depo=10;S.siparisler=[];const o={id:999,k:'bur',n:'Bursa',adet:20,top:20,fiyat:8000,son:CORE.T()+5000,birikim:0,teslim:0};S.siparisler.push(o);
 CORE.gonder('bur','Bursa',230,false);const y=S.yolda[0];return{adet:y.adet,kalan:CORE.sipKalan(o)}}));
log('seri dönüş',await p.evaluate(()=>{const S=CORE.S();S.depo=2;const y=S.yolda[0];for(let i=0;i<200&&S.yolda.length;i++)window.adv(5);
 const bk=CORE.bekleyen('bur');return{yolda:S.yolda.length,seri:S.seri.length,bek:bk&&{ih:bk.ih,stok:bk.stok},bos:CORE.bosArac().length,teslim:S.siparisler[0]&&S.siparisler[0].teslim}}));
log('ikinci gönderme denemesi',await p.evaluate(()=>{const S=CORE.S();const r=CORE.gonder('bur','Bursa',230,false);return{r:!!r,yolda:S.yolda.length,seri:S.seri.length}}));
// harita kartı
await p.evaluate(()=>{goScr('harita')});await p.waitForTimeout(1500);
log('şehir kartı',await p.evaluate(()=>{const c=window.CITIES?CITIES.find(x=>x.k==='bur'):null;if(c&&window.showCity)showCity(c);const k=document.querySelector('#card');return k?k.innerText.slice(0,400):'yok'}).catch(e=>'hata '+e.message));
await p.screenshot({path:OUT+'v36_kart.png'});
log('beklemeden gönder',await p.evaluate(()=>{const S=CORE.S();S.depo=6;const bk=CORE.bekleyen('bur');const y=CORE.seriHemen(bk.a.id);return{adet:y&&y.adet,seri:S.seri.length}}));
// 3) itibar: kabul edilmemiş sipariş süresi dolar
log('itibar',await p.evaluate(()=>{const S=CORE.S();const i0=S.itibar;S.siparisler.push({id:1001,k:'ank',n:'Ankara',adet:8,top:8,fiyat:8000,son:CORE.T()+10,birikim:0,teslim:0});window.adv(20);const i1=S.itibar;
 S.siparisler.push({id:1002,k:'izm',n:'İzmir',adet:8,top:8,fiyat:8000,son:CORE.T()+10,birikim:0,teslim:0,alindi:1});window.adv(20);return{i0,kabulsuz:i1,kabullu:S.itibar}}));
// 4) navlun rampaya girmez
log('navlun',await p.evaluate(()=>{const S=CORE.S();S.yolda=[];S.seri=[];S.siparisler=[{id:1003,k:'ist',n:'İstanbul',adet:8,top:8,fiyat:900,son:CORE.T()+3000,birikim:0,teslim:0,urun:'ambalaj',navlun:{tur:'ambalaj',fab:'Ergene Ambalaj'}}];const d0=S.depo;
 const y=CORE.gonder('ist','İstanbul',160,false);return{t0eq:y&&y.t0===CORE.T(),navlun:y&&y.navlun,depo:S.depo===d0,bilgi:CORE.aracBilgi(y.arac).yuk}}));
// 5) hedefler
log('hedef',await p.evaluate(()=>{const S=CORE.S();return CORE.donemHTML().replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').slice(0,200)}));
await p.evaluate(()=>goScr('hedef'));await p.waitForTimeout(800);
log('hedefler ekranı',await p.evaluate(()=>document.querySelector('#scrB').innerText.slice(0,300)));
await p.screenshot({path:OUT+'v36_hedef.png'});
// 6) harita etiketi
await p.evaluate(()=>goScr('harita'));await p.waitForTimeout(1500);
log('etiket',await p.evaluate(()=>[...document.querySelectorAll('.lbl small')].map(x=>x.textContent).slice(0,6)));
// kayıt
await p.evaluate(()=>CORE.kaydet());await p.reload();await p.waitForTimeout(3000);
log('kayıt',await p.evaluate(()=>({palet:CORE.S().paletTeslim,seri:CORE.S().seri})));
log('ERRS',errs);await b.close()})();
