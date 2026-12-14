// v1.2: boş dönen araç %15 hızlı döner, dönüş yükü taşıyan normal hızda
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:2});let p=await c.newPage();
const errs=[];const izle=p=>{p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())})};izle(p);
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2000);
const log=(k,v)=>console.log(k,JSON.stringify(v));
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});
 window.adv=dk=>{for(let i=0;i<dk;i+=5){Z.m+=5;if(Z.m>=1440){Z.m-=1440;Z.d++;CORE.yeniGun()}CORE.tick()}};CORE.tick()});
log('ilan üretimi',await p.evaluate(()=>{const S=CORE.S();S.sonDonusT=-1e9;CORE.tick();return S.donusIlan.map(o=>[o.n,o.adet,o.fab])}));
// süre ölçümü: teslimden tesise dönüşe kadar geçen oyun dakikası
const olc=async donus=>p.evaluate(d=>{const S=CORE.S();S.yolda=[];S.depo=40;S.donusIlan=d?[{id:950+Math.random(),k:'ist',n:'İstanbul',adet:8,fab:'İstanbul mobilya fabrikası',son:CORE.T()+3000}]:[];
 const y=CORE.gonder('ist','İstanbul',156,d);let n=0;while(!y.teslim&&n<5000){adv(5);n++}const t1=CORE.T(),gidis=Math.round(t1-y.t0);
 const yari=[];let k=0;while(S.yolda.includes(y)&&k<5000){if(k===3)yari.push(CORE.aracDurum(S.araclar[0]).t,Math.round(CORE.asama(y).kalan),+CORE.ilerle(y,CORE.T()).toFixed(3));adv(5);k++}
 return{dur:Math.round(y.dur),gidis,donusVeBosalma:Math.round(CORE.T()-t1),yari}},donus);
log('boş dönüş',await olc(false));
log('yüklü dönüş',await olc(true));
log('eski kayıt',await p.evaluate(()=>{const S=CORE.S();S.yolda=[];S.depo=40;S.donusIlan=[];const y=CORE.gonder('ist','İstanbul',156,false);delete y.donus;CORE.kaydet&&CORE.kaydet();return typeof CORE.ilerle(y,CORE.T())}));
log('ERRS',errs);await b.close()})();
