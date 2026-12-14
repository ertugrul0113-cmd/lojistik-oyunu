const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
for(const [w,h] of [[844,390],[667,375]]){const c=await b.newContext({viewport:{width:w,height:h},isMobile:true,hasTouch:true,deviceScaleFactor:1});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2500);await p.evaluate(()=>goScr('harita'));await p.waitForTimeout(800);
console.log(w,await p.evaluate(()=>{const r=document.querySelector('#gmR button').getBoundingClientRect(),t=document.getElementById('tamB').getBoundingClientRect(),a=document.querySelector('[data-s=ayarlar]').getBoundingClientRect();return JSON.stringify({gmBtnBottom:Math.round(r.bottom),h:innerHeight,tam:[Math.round(t.top),Math.round(t.bottom)],ayar:[Math.round(a.top),Math.round(a.bottom)]})}));
await p.tap('#tamB');await p.waitForTimeout(800);console.log('fs',await p.evaluate(()=>!!document.fullscreenElement),await p.textContent('#tamB'));
await p.screenshot({path:`v10_${w}.png`});console.log('ERRS',JSON.stringify(errs));await c.close()}
await b.close()})();
