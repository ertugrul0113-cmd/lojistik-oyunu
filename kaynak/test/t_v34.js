// v2.5 yönetim ofisleri
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:2});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
const log=(k,v)=>console.log(k,JSON.stringify(v));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2500);
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});CORE.tick()});
log('kilitli',await p.evaluate(()=>CORE.ofisKur('sevkiyat')));
log('önce',await p.evaluate(()=>({yuk:CORE.AYAR.yuklemePalet,tomruk:CORE.AYAR.tomrukTon,cek:CORE.AYAR.cek.takipOran,beyan:CORE.AYAR.terminal.liman.beyan,makas:CORE.AYAR.doviz.makas})));
log('kur',await p.evaluate(()=>{const S=CORE.S();S.donem=3;S.kasa=1e6;const k0=S.kasa;const r=['sevkiyat','satinalma','teknik','hukuk','dis'].map(k=>CORE.ofisKur(k));return{r,odenen:k0-S.kasa}}));
log('sonra',await p.evaluate(()=>({yuk:CORE.AYAR.yuklemePalet,tomruk:CORE.AYAR.tomrukTon,cek:CORE.AYAR.cek.takipOran,beyan:CORE.AYAR.terminal.liman.beyan,makas:CORE.AYAR.doviz.makas,giderler:CORE.AYAR.ayGiderleri.filter(x=>/Ofis:/.test(x[0])).map(x=>x[1])})));
log('kapat',await p.evaluate(()=>{CORE.ofisKapat('dis');return{beyan:CORE.AYAR.terminal.liman.beyan,n:CORE.AYAR.ayGiderleri.filter(x=>/Ofis:/.test(x[0])).length}}));
await p.evaluate(()=>goScr('yonetim'));await p.waitForTimeout(800);
log('kart',await p.evaluate(()=>{const t=[...document.querySelectorAll('#scrB .tile')].find(x=>x.querySelector('h3')&&x.querySelector('h3').textContent==='Ofisler');t&&t.scrollIntoView();const bt=t&&t.querySelector('[data-y="ofis:dis"]');if(bt)bt.click();return{var:!!t,dis:CORE.S().ofis.dis?1:0}}));
await p.waitForTimeout(400);await p.screenshot({path:'/tmp/claude-0/s/352157143435/scratchpad/ofis.png'});
log('ERRS',errs);await b.close()})();
