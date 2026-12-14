const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:2});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())});
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2000);
// sahte saat ile 2,5 gün simüle et
const r=await p.evaluate(()=>{const Z={m:7*60+30,d:1};CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});const S=CORE.S();S.otoBesle=true;
 const adv=dk=>{for(let i=0;i<dk;i+=5){Z.m+=5;if(Z.m>=1440){Z.m-=1440;Z.d++;CORE.yeniGun()}CORE.tick()}};
 CORE.tick();adv(60);const o=S.siparisler[0];if(o)CORE.gonder(o.k,o.n,150);CORE.tomrukSiparis();adv(1440);
 const o2=S.siparisler[0];if(o2)CORE.gonder(o2.k,o2.n,300);adv(1500);
 const g=CORE.topla(CORE.gunler(30));return JSON.stringify({gun:Z.d,saat:Z.m,kasa:S.kasa,gel:g.gel,gid:g.gid,ur:g.ur,sevk:g.sevk,kwh:Math.round(g.kwh),su:g.su.toFixed(1),fat:S.fatura,ay:CORE.ayKalemler()})});
console.log(r);
for(const k of ['genel','akis','kar','gider','stok']){await p.evaluate(k=>panelAc(k),k);await p.waitForTimeout(1600);await p.screenshot({path:`pn_${k}.png`})}
await p.evaluate(()=>panelAc('kar'));await p.waitForTimeout(500);await p.evaluate(()=>{document.querySelector('#pnlPer [data-p="7"]').click()});await p.waitForTimeout(1500);await p.screenshot({path:'pn_kar7.png'});
// şema düğümüne dokun -> tesis
await p.evaluate(()=>panelAc('akis'));await p.waitForTimeout(800);await p.click('#pnlSema .nd[data-n=depo]');await p.waitForTimeout(4000);
console.log('pnl hidden',await p.evaluate(()=>document.getElementById('pnl').hidden),'tesis',await p.evaluate(()=>document.body.classList.contains('tesis')));
await p.screenshot({path:'pn_tesis.png',scale:'css'});
await p.evaluate(()=>oyunEkran('harita'));await p.waitForTimeout(800);await p.tap('#rail [data-s=panel]');await p.waitForTimeout(700);console.log('rail opens',await p.evaluate(()=>!document.getElementById('pnl').hidden));await p.evaluate(()=>panelKapat());await p.tap('#top [data-p=kasa]');await p.waitForTimeout(500);await p.screenshot({path:'pn_kasa.png'});
console.log('ERRS',JSON.stringify(errs));await b.close()})();
