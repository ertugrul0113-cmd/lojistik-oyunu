// v0.4: tasarruf yatırımları (güneş paneli, su kuyusu, mazot tankı)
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
// 1. gün: yatırımsız
const g1=await p.evaluate(()=>{adv(1440);const g=CORE.gunler(2)[0];return{kwh:g.kwh,seb:g.sebeke,su:g.su,el:g.gid.elektrik,suTL:g.gid.su}});
console.log('yatırımsız gün',JSON.stringify(g1));
await p.evaluate(()=>panelAc('gider'));await p.waitForTimeout(1500);await p.evaluate(()=>document.getElementById('pnlB').scrollTop=9999);await p.waitForTimeout(300);await p.screenshot({path:'yt_once.png'});
// kilitli: kurulamamalı
console.log('kilitli',JSON.stringify(await p.evaluate(()=>{const S=CORE.S();S.kasa+=400000;return{al:CORE.yatirimAl('gunes'),yat:S.yat,hedef:CORE.hedefDurum('gunes').r.map(x=>x.ad+' '+x.v+'/'+x.h),tahmin:['gunes','kuyu','tank'].map(k=>Math.round(CORE.tahmin(k).tas)),ay:CORE.ayAdi()}})));
await p.evaluate(()=>panelAc('gider'));await p.waitForTimeout(1200);await p.evaluate(()=>document.getElementById('pnlB').scrollTop=9999);await p.waitForTimeout(300);await p.screenshot({path:'yt_kilit.png'});
// hedefleri tamamla: 15 teslimat, ₺3 milyon satış, 2 ay geçsin
console.log('açılış',JSON.stringify(await p.evaluate(()=>{const S=CORE.S();S.teslimSayisi=15;S.ciro=3e6;Z.d+=60;S.sonT=null;CORE.tick();CORE.yeniGun();return{acilan:S.acilan,ay:CORE.ayAdi(),gunesBuAy:Math.round(CORE.tahmin('gunes').buAy)}})));
await p.evaluate(()=>{CORE.S().kasa=900000});await p.evaluate(()=>panelAc('gider'));await p.waitForTimeout(300);
// üçünü de al (panel düğmeleriyle)
for(const k of['gunes','kuyu','tank']){await p.evaluate(k=>document.querySelector(`#pnl [data-a="yat:${k}"]`).click(),k);await p.waitForTimeout(150)}

await p.evaluate(()=>document.querySelector('#pnl [data-a="tankDoldur"]').click());
const st=await p.evaluate(()=>{const S=CORE.S();return{yat:S.yat,tank:S.tankL,kasa:S.kasa}});console.log('alındı',JSON.stringify(st));
const g2=await p.evaluate(()=>{adv(1440);const g=CORE.gunler(2)[0];return g&&{kwh:g.kwh,seb:g.sebeke,pv:g.pv,sat:g.pvSat,su:g.su,kuyu:g.suKuyu,el:g.gid.elektrik,suTL:g.gid.su,gel:g.gel,tas:g.tas}});
console.log('yatırımlı gün',JSON.stringify(g2));
// sefer: tanktan mazot
const sf=await p.evaluate(()=>{const S=CORE.S(),k0=S.kasa,t0=S.tankL;const o=S.siparisler[0];const y=o&&CORE.gonder(o.k,o.n,250);return{gitti:!!y,kasaFark:S.kasa-k0,tank:t0+'→'+S.tankL,tahmin:['gunes','kuyu','tank'].map(k=>Math.round(CORE.tahmin(k).tas))}});
console.log('sefer',JSON.stringify(sf));
await p.evaluate(()=>{adv(600)});
console.log('ay kalemleri',JSON.stringify(await p.evaluate(()=>CORE.ayKalemler())));
await p.evaluate(()=>panelAc('gider'));await p.waitForTimeout(1500);await p.evaluate(()=>document.getElementById('pnlB').scrollTop=9999);await p.waitForTimeout(300);await p.screenshot({path:'yt_sonra.png'});

for(const k of['tank','kuyu','gunes']){await p.evaluate(()=>panelAc('gider'));await p.waitForTimeout(400);await p.evaluate(k=>document.querySelector(`#pnl [data-a="bak:${k}"]`).click(),k);await p.waitForTimeout(k==='tank'?9000:6000);await p.screenshot({path:`yt_tesis_${k}.png`})}
// eski kayıt (fatura.sat yok) yüklenebilmeli
await p.evaluate(()=>{window.kaydet0=1;const S=JSON.parse(localStorage.getItem('lojistik_kayit'));delete S.yat;delete S.tankL;delete S.tasToplam;S.fatura={kwh:5,su:1};window.ESKI=JSON.stringify(S)});
const eskiJ=await p.evaluate(()=>ESKI);await p.close();const p2=await c.newPage();p2.on('pageerror',e=>errs.push(e.message));await p2.addInitScript(j=>{if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('lojistik_kayit',j)}},eskiJ);
await p2.goto('http://localhost:8765/index.html');await p2.waitForTimeout(3000);await p2.evaluate(()=>panelAc('gider'));await p2.waitForTimeout(800);console.log('eski kayıt',await p2.evaluate(()=>JSON.stringify({yat:CORE.S().yat,f:CORE.S().fatura,ay:CORE.ayToplam()})));
console.log('ERRS',JSON.stringify(errs));await b.close()})();
