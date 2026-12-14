// v0.8: depo içi gerçek stok (kart, raf kodu, son konan palet); ekran görüntüsü scratchpad yerine dp1.png
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:2});let p=await c.newPage();
const errs=[];const izle=p=>{p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())})};izle(p);
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2000);
const log=(k,v)=>console.log(k,JSON.stringify(v));
await p.evaluate(()=>{CORE.S().depo=37;goScr('tesis')});await p.waitForTimeout(7000);
const w=()=>p.frames().find(f=>f.url().includes('tesis'));
await w().evaluate(()=>{const b=[...document.querySelectorAll('button')].find(b=>/Fabrikaya gir/.test(b.textContent));b&&b.click()});await p.waitForTimeout(4000);
await w().evaluate(()=>{const b=[...document.querySelectorAll('button')].find(b=>b.textContent.trim()==='Depo');b&&b.click()});await p.waitForTimeout(12000);
await p.screenshot({path:'dp1.png'});
log('kart',await w().evaluate(()=>{const c=document.getElementById('card');return c&&c.innerText}));log('ERRS',errs);await b.close()})();
