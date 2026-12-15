// v2.9 bant %30 yavaş, rakiplerin anlatımı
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
log('bant',await p.evaluate(()=>({sv:CORE.AYAR.bantSv.map(x=>x.palet),v:CORE.AYAR.bantPaletVardiya})));
// rakip teklifli sipariş üret
log('sipariş',await p.evaluate(()=>{const S=CORE.S();CORE.AYAR.rakipOlasilik=5;let o=null;for(let i=0;i<80;i++){S.siparisler=[];o=CORE.siparisUret();if(o&&o.k==='bur'&&o.rakip)break}return o&&{k:o.k,rakip:o.rakip,bek:CORE.rakipBekliyor(o),anlat:S.rakipAnlat}}));
await p.waitForTimeout(500);
log('genel müdür',await p.evaluate(()=>{const g=document.querySelector('#gm');return g&&!g.hidden?document.querySelector('#gmT').innerText:'gizli'}));
log('durum',await p.evaluate(()=>{const S=CORE.S();return S.siparisler.map(o=>({k:o.k,r:!!o.rakip,b:CORE.rakipBekliyor(o)}))}));await p.evaluate(()=>{window.adv(5)});await p.waitForTimeout(800);await p.evaluate(()=>{const n=[...document.querySelectorAll('#nots .nt')].find(x=>x.innerText.includes('Bursa'));if(n)n.click();else{const l=document.querySelector('.lbl.ord');l&&l.click()}});await p.waitForTimeout(2000);
log('kart kutusu',await p.evaluate(()=>{const k=document.querySelector('#card .rkU');return k?k.innerText:'yok'}));
log('etiket',await p.evaluate(()=>[...document.querySelectorAll('.lbl.ord small')].map(x=>x.innerText)));
await p.screenshot({path:OUT+'v38_kart.png'});
await p.evaluate(()=>{const b=document.querySelector('#rakipBtn');b&&b.click()});await p.waitForTimeout(600);
log('pop',await p.evaluate(()=>{const d=document.querySelector('#pop .rkN');if(!d)return'yok';d.open=true;return d.innerText.slice(0,700)}));
await p.screenshot({path:OUT+'v38_pop.png'});
log('kapınca',await p.evaluate(()=>{const S=CORE.S();const o=S.siparisler.find(x=>x.rakip);o.rakip.t=CORE.T()-1;window.adv(5);return{kalan:S.siparisler.length,nt:[...document.querySelectorAll('#nots .nt b')].map(x=>x.innerText)}}));
log('hatalar',errs);await b.close()})();
