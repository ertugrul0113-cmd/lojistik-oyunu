// Kayıt: oyun ilerler, sayfa kapanıp açılınca kaldığı yerden devam eder mi
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true});
const errs=[];
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
const log=(k,v)=>console.log(k,JSON.stringify(v));
const durum=p=>p.evaluate(()=>{const S=CORE.S();return{yeniEkran:!!document.querySelector('#yeni')&&!document.querySelector('#yeni').hidden&&getComputedStyle(document.querySelector('#yeni')).display!=='none',gun:S.gun,dk:S.dk,kasa:Math.round(S.kasa),depo:S.depo,tomruk:Math.round(S.tomruk),teslim:S.teslimSayisi,ad:S.sirket||S.ad,ciro:Math.round(S.ciro||0),siparis:S.siparisler.length,yolda:S.yolda.length}});
let p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2500);
// 10x hız ile gerçek oyun döngüsü: biraz oyna, bir sefer gönder
await p.evaluate(()=>{const S=CORE.S();const o=S.siparisler[0];if(o)CORE.sefer?.(o.k)});
await p.evaluate(()=>{const b=document.querySelector('#notBtn');b&&b.click()});await p.waitForTimeout(20000);
const once=await durum(p);log('kapatmadan önce',once);
await p.close();
p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(3500);
log('yeniden açınca',await durum(p));
log('ERRS',errs);await b.close()})();
