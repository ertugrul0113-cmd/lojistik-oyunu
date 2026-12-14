// v0.5: nakliye firmaları, kiralama, iade, firmaya taşıma, geç teslim, tır satın alma, şoför maaşı
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:2});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())});
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2000);
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});CORE.S().otoBesle=true;
 window.adv=dk=>{for(let i=0;i<dk;i+=5){Z.m+=5;if(Z.m>=1440){Z.m-=1440;Z.d++;CORE.yeniGun()}CORE.tick()}};CORE.tick()});
const log=(k,v)=>console.log(k,JSON.stringify(v));
// kilitler
log('kilitler',await p.evaluate(()=>({marmara:CORE.firmaAcik('marmara'),tir:CORE.tirAl('dizel'),kirMarmara:CORE.kirala('marmara')})));
// Trakya'dan ikinci kamyon: 7 gün peşin
log('kirala',await p.evaluate(()=>{const S=CORE.S(),k0=S.kasa,ok=CORE.kirala('trakya'),k1=S.kasa,tekrar=CORE.kirala('trakya');return{ok,odenen:k0-k1,tekrar,araclar:S.araclar.map(a=>a.ad+'/'+a.firmaId+'/'+a.pesin)}}));
// peşin günlerde günlük kira kesilmez
log('günlük kira',await p.evaluate(()=>{const S=CORE.S(),a=S.araclar[1];const k0=S.kasa;adv(1440);const g=CORE.gunler(2)[0].gid.arac;return{gunArac:g,pesin:a.pesin,gun:Z.d}}));
// firmaya ver (Ergene), sefer kartı
await p.evaluate(()=>{CORE.S().depo=30});
log('firmaya ver',await p.evaluate(()=>{const S=CORE.S(),o=S.siparisler[0]||{k:'bur',n:'Bursa'};const k0=S.kasa;const y=CORE.firmaGonder(o.k,o.n,250,'ergene');const y2=CORE.firmaGonder(o.k,o.n,250,'ergene');return{ok:!!y,ucret:k0-S.kasa,ikinci:!!y2,adet:y&&y.adet,dur:y&&Math.round(y.dur),normal:y&&Math.round(y.durNormal)}}));
// haritada şehir kartı: Firmaya ver
await p.evaluate(()=>{goScr('harita')});await p.waitForTimeout(500);
await p.evaluate(()=>{const l=[...document.querySelectorAll('.lbl')].find(e=>/İstanbul/.test(e.textContent));l.click()});await p.waitForTimeout(300);await p.evaluate(()=>{const f=document.querySelector('#card .fv');if(f)f.open=true});await p.waitForTimeout(400);await p.evaluate(()=>{const c=document.getElementById('card');c.scrollTop=9999});await p.waitForTimeout(300);await p.screenshot({path:'nf_kart.png'});
// geç teslim: siparişin süresi geçmiş olsun
log('geç teslim',await p.evaluate(()=>{const S=CORE.S();const y=S.yolda.find(x=>x.firma);const o=S.siparisler.find(x=>x.id===y.sip);if(o)o.son=CORE.T();const g0=y.gelir;adv(Math.ceil(y.dur)+60);return{sip:!!o,gelir0:g0,gelir:y.gelir,kesinti:y.gec||0,firmaIs:S.firmaIs}}));
// iade: peşin gün yanar
log('iade',await p.evaluate(()=>{const S=CORE.S();const a=S.araclar.find(x=>x.firmaId==='trakya'&&x.id!==1);const r=CORE.iade(a.id);return{r,kalan:S.araclar.map(x=>x.ad)}}));
// hedefler: 20 teslimat + ₺1,5M ciro → mazotlu tır; şoför maaşı ay sonunda
log('tır',await p.evaluate(()=>{const S=CORE.S();S.teslimSayisi=20;S.ciro=1.6e6;S.kasa=500000;const ok=CORE.tirAl('dizel');return{ok,araclar:S.araclar.map(a=>a.ad+' '+a.kap+' '+a.sofor),ay:CORE.ayKalemler().filter(x=>/Şoför/.test(x[0])),marmara:CORE.firmaAcik('marmara')}}));
await p.evaluate(()=>goScr('filo'));await p.waitForTimeout(600);await p.screenshot({path:'nf_filo1.png'});
await p.evaluate(()=>document.getElementById('scrB').scrollTop=600);await p.waitForTimeout(300);await p.screenshot({path:'nf_filo2.png'});
await p.evaluate(()=>document.getElementById('scrB').scrollTop=9999);await p.waitForTimeout(300);await p.screenshot({path:'nf_filo3.png'});
// filo düğmesiyle Marmara'dan tır kirala
log('düğme',await p.evaluate(()=>{const b=document.querySelector('#scrB [data-f="kir:marmara"]');b&&b.click();return{var:!!b,araclar:CORE.S().araclar.map(a=>a.ad+'/'+(a.firmaId||'biz'))}}));
log('ERRS',errs);await b.close()})();
