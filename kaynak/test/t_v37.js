// v2.8 müşteri büyümesi: şehre teslim ettikçe sipariş büyür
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
// seviye 0: 200 sipariş üret, ortalama
const ort=async()=>p.evaluate(()=>{const S=CORE.S();const L=[];for(let i=0;i<300;i++){S.siparisler=[];CORE.AYAR.rakipOlasilik=0;const o=CORE.siparisUret();if(o&&o.k==='bur'&&!o.buyuk&&!o.ihr&&!o.urun)L.push(o)}
 const a=L.map(o=>o.adet);return{n:L.length,ort:+(a.reduce((x,y)=>x+y,0)/a.length).toFixed(1),min:Math.min(...a),max:Math.max(...a),fiyat:Math.round(L.reduce((x,o)=>x+o.fiyat,0)/L.length),sure:Math.round((L[0].son-CORE.T())/60)+' sa'}});
log('seviye 0',await ort());
// teslim et: Bursa'ya 20 paletlik sipariş, araç gidip gelsin
log('teslim',await p.evaluate(()=>{const S=CORE.S();S.siparisler=[];S.depo=40;S.kasa=1e7;S.musteri={bur:25};const o={id:999,k:'bur',n:'Bursa',adet:20,top:20,fiyat:8000,son:CORE.T()+5000,birikim:0,teslim:0};S.siparisler.push(o);
 CORE.gonder('bur','Bursa',230,false);for(let i=0;i<400&&S.yolda.length;i++)window.adv(5);return{musteri:S.musteri,sv:CORE.musSv('bur'),yazi:CORE.musYazi('bur'),son:S.mesajlar?S.mesajlar.slice(-3):null}}));
log('seviye 1',await ort());
await p.evaluate(()=>{CORE.S().musteri.bur=500});log('seviye 5',await ort());
// rakip kaparsa
log('rakip',await p.evaluate(()=>{const S=CORE.S();S.musteri.bur=90;S.siparisler=[{id:1002,k:'bur',n:'Bursa',adet:8,top:8,fiyat:8000,son:CORE.T()+5000,birikim:0,teslim:0,rakip:{id:CORE.AYAR.rakipler[0].id,ad:'Akın',t:CORE.T()-1}}];window.adv(5);return{musteri:S.musteri.bur,sv:CORE.musSv('bur'),sip:S.siparisler.length}}));
// kart
await p.evaluate(()=>{const S=CORE.S();S.siparisler=[];S.musteri.bur=100;S.yolda=[];S.seri=[];});await p.evaluate(()=>{const S=CORE.S();for(let i=0;i<50;i++){S.siparisler=[];const o=CORE.siparisUret();if(o&&o.k==='bur'&&!o.buyuk&&!o.ihr)break}});
await p.evaluate(()=>{goScr('harita')});await p.waitForTimeout(1500);
await p.getByText('Yeni sipariş: Bursa').last().click().catch(e=>console.log('tık',e.message));await p.waitForTimeout(2000);
log('kart',await p.evaluate(()=>{const k=document.querySelector('.ord');return k?k.innerText:'yok'}));
await p.screenshot({path:OUT+'v37_kart.png'});
log('hatalar',errs);await b.close()})();
