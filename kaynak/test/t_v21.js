// v1.3: tır ve dorse marketi: çekici + dorse, kilitler, yakıt/hız, dorse-yük eşleşmesi, bakım, kiralama, vitrin
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:2});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())});
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
// eski kayıt: v1.2 tırı (cekici/dorse alanı yok) yüklenebilmeli
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2000);
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});
 window.adv=dk=>{for(let i=0;i<dk;i+=5){Z.m+=5;if(Z.m>=1440){Z.m-=1440;Z.d++;CORE.yeniGun()}CORE.tick()}};CORE.tick()});
const log=(k,v)=>console.log(k,JSON.stringify(v));
log('kilitler',await p.evaluate(()=>['kamyon','eko','std','guc','ev'].map(k=>[k,CORE.aracKontrol(k,'tente').neden||'ok'])));
log('çift dorse standart çekiciyle',await p.evaluate(()=>{const S=CORE.S();S.teslimSayisi=99;S.ciro=9e6;S.alinan=5;S.kasa=2e6;return CORE.aracKontrol('std','cift').neden}));
log('al',await p.evaluate(()=>{const S=CORE.S(),k0=S.kasa;const r=[CORE.aracAl('kamyon','tente'),CORE.aracAl('eko','tente'),CORE.aracAl('guc','cift'),CORE.aracAl('std','kapali')];
 return{r,odenen:k0-S.kasa,araclar:S.araclar.map(a=>[a.ad,a.cekici||'-',a.dorse||'-',a.kap])}}));
log('frigo kilidi',await p.evaluate(()=>{const S=CORE.S();const a=CORE.aracKontrol('std','frigo');S.donusSayisi=5;return[a.neden,CORE.aracKontrol('std','frigo').neden||'ok']}));
log('ay kalemleri',await p.evaluate(()=>CORE.ayKalemler().filter(x=>/Şoför|bakım/.test(x[0]))));
// aynı sefer: araca göre yakıt ve süre
log('sefer karşılaştırması',await p.evaluate(()=>{const S=CORE.S();S.depo=60;return S.araclar.map(a=>{S.yolda=[];const diger=S.araclar.filter(x=>x!==a);diger.forEach(x=>S.yolda.push({arac:x.id,t0:1e12,tY:1e12,dur:1}));const t=CORE.teklif('ist',156);S.yolda=[];return[a.ad,t.a.id===a.id,t.adet,t.mazot,Math.round(t.dur)]})}));
// dönüş yükü: dorse eşleşmesi
log('dönüş eşleşme',await p.evaluate(()=>{const S=CORE.S();S.yolda=[];const r=[];for(const tur of['mobilya','gıda','seramik']){S.donusIlan=[{id:900+r.length,k:'ist',n:'İstanbul',adet:8,tur,fab:`İstanbul ${tur} fabrikası`,son:CORE.T()+3000}];
  const a=CORE.teklif('ist',156,1).a,dt=CORE.donusTeklif('ist',156,a);r.push([tur,a.ad,dt.ok,dt.neden])}
 S.donusIlan=[{id:990,k:'ist',n:'İstanbul',adet:8,fab:'İstanbul gıda fabrikası',son:CORE.T()+3000}];const dt=CORE.donusTeklif('ist',156,S.araclar[0]);r.push(['eski ilan',dt.ok,dt.neden]);return r}));
// gönder: dönüş yüküyle → uygun araç gider, sayaç artar
log('dönüşle gönder',await p.evaluate(()=>{const S=CORE.S();S.yolda=[];S.donusIlan=[{id:991,k:'ist',n:'İstanbul',adet:8,tur:'mobilya',fab:'İstanbul mobilya fabrikası',son:CORE.T()+3000}];const y=CORE.gonder('ist','İstanbul',156,true);return{arac:S.araclar.find(a=>a.id===y.arac).ad,donus:!!y.donus,sayac:S.donusSayisi}}));
// market ekranı
await p.evaluate(()=>goScr('market'));await p.waitForTimeout(1200);await p.screenshot({path:'mk_1.png'});
log('market',await p.evaluate(()=>({canvas:!!document.querySelector('#mkv canvas'),chips:[...document.querySelectorAll('.mkc button')].length,al:document.querySelector('[data-m^="al:"]')?.textContent,kir:[...document.querySelectorAll('[data-f^="kir:"]')].map(x=>x.textContent)})));
for(const [m,f] of [['c:guc','d:cift'],['c:ev','d:frigo'],['c:kamyon',null],['c:eko','d:acik']]){await p.click(`[data-m="${m}"]`);if(f)await p.click(`[data-m="${f}"]`);await p.waitForTimeout(900);await p.screenshot({path:`mk_${m.slice(2)}.png`})}
log('kamyon dorse kapalı',await p.evaluate(()=>[...document.querySelectorAll('[data-m^="d:"]')].every(x=>x.disabled)));
await p.click('[data-m="c:kamyon"]');await p.waitForTimeout(300);
log('kirala',await p.evaluate(()=>{const b=document.querySelector('[data-f="kir:trakya"]');b.click();return CORE.S().araclar.filter(a=>a.kiralik).map(a=>a.ad)}));
await p.evaluate(()=>document.getElementById('scrB').scrollTop=9999);await p.waitForTimeout(300);await p.screenshot({path:'mk_firmalar.png'});
await p.evaluate(()=>goScr('filo'));await p.waitForTimeout(500);await p.screenshot({path:'mk_filo.png'});
// eski kayıt: cekici/dorse yok, yine çalışır
log('eski kayıt',await p.evaluate(()=>{const S=CORE.S();const a={id:77,ad:'Tır 77',tur:'mazotlu tır',kiralik:false,kap:20,gunluk:0,sofor:'x',depoL:600};S.araclar.push(a);return[CORE.aracOz(a).ck,CORE.aracOz(a).dk]}));
log('ERRS',errs);await b.close()})();
