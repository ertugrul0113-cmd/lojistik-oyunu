// v1.4: sipariş serisi ve sonda ödeme, büyük sipariş, bant seviyesi, otomatik tedarik, başlangıç kasası, firma tırı rengi, tesis görselleri
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:2});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())});
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2000);
const log=(k,v)=>console.log(k,JSON.stringify(v));
log('başlangıç',await p.evaluate(()=>({kasa:CORE.S().kasa,oto:CORE.S().otoBesle,aktarSure:CORE.AYAR.aktarSure})));
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});
 window.adv=dk=>{for(let i=0;i<dk;i+=5){Z.m+=5;if(Z.m>=1440){Z.m-=1440;Z.d++;CORE.yeniGun()}CORE.tick()}};CORE.tick()});
// büyük sipariş: 40 palet İstanbul, tek kamyon; seri sürer, ödeme sonda
log('seri',await p.evaluate(()=>{const S=CORE.S();S.siparisler=[{id:500,k:'ist',n:'İstanbul',adet:40,top:40,fiyat:9000,son:CORE.T()+20*1440,birikim:0,teslim:0,buyuk:true}];S.depo=60;S.kasa=1e6;S.otoBesle=true;
 const k0=S.kasa,y=CORE.gonder('ist','İstanbul',156,false);const satis=()=>S.gecmis.filter(g=>g.kat==='satis').map(g=>g.m);const iz=[];let n=0;
 while(S.siparisler.length&&n<6000){adv(5);n++;if(n%60===0)iz.push([S.yolda.length,(S.seri||[]).length,S.siparisler[0]?.teslim])}
 return{bitti:!S.siparisler.length,satis:satis(),sure:Math.round(n*5),teslimSay:S.teslimSayisi,iz:iz.slice(0,8)}}));
// süresi dolan yarım sipariş: kesintili ödeme
log('yarım',await p.evaluate(()=>{const S=CORE.S();S.yolda=[];S.seri=[];S.siparisler=[{id:501,k:'bur',n:'Bursa',adet:20,top:30,fiyat:8000,son:CORE.T()+10,birikim:80000,teslim:10}];adv(30);return S.gecmis.slice(0,3).map(g=>[g.t,g.m])}));
// seriyi durdur
log('durdur',await p.evaluate(()=>{const S=CORE.S();S.siparisler=[{id:502,k:'ist',n:'İstanbul',adet:40,top:40,fiyat:9000,son:CORE.T()+20*1440,birikim:0,teslim:0}];S.depo=60;const y=CORE.gonder('ist','İstanbul',156,false);const r=CORE.seriDurdur(y.arac);let n=0;while(S.yolda.length&&n<3000){adv(5);n++}adv(60);return{r,yolda:S.yolda.length,seri:(S.seri||[]).length,kalan:S.siparisler[0]?.adet}}));
// büyük sipariş üretimi
log('büyük üretim',await p.evaluate(()=>{const S=CORE.S();S.siparisler=[];S.teslimSayisi=10;const r=[];for(let i=0;i<40;i++){S.sonSiparisT=-1e9;S.siparisler=S.siparisler.filter(o=>o.buyuk);adv(5);}const o=S.siparisler.find(x=>x.buyuk);return o?{adet:o.adet,gun:Math.round((o.son-CORE.T())/1440),fiyat:o.fiyat}:null}));
// bant seviyesi
log('bant',await p.evaluate(()=>{const S=CORE.S();S.kasa=3e6;const a=CORE.bantYukselt();S.teslimSayisi=30;const b=CORE.bantYukselt();return{a,b,sv:CORE.bantSeviye(),palet:CORE.AYAR.bantPaletVardiya,kw:CORE.AYAR.enerji.bantKW,ay:CORE.ayKalemler().filter(x=>/Bant/.test(x[0]))}}));
// otomatik tedarik
log('oto tedarik',await p.evaluate(()=>{const S=CORE.S();S.tomruk=10;S.tomrukYolda=[];CORE.otoTomrukAyar(true);const k0=S.kasa;adv(10);return{yolda:S.tomrukYolda.length,odenen:k0-S.kasa}}));
// şehir kartı
await p.evaluate(()=>{const S=CORE.S();S.yolda=[];S.seri=[];S.siparisler=[{id:503,k:'ank',n:'Ankara',adet:120,top:120,fiyat:9500,son:CORE.T()+17*1440,birikim:0,teslim:0,buyuk:true}];S.depo=40;goScr('harita')});await p.waitForTimeout(500);
await p.evaluate(()=>{const l=[...document.querySelectorAll('.lbl')].find(e=>/Ankara/.test(e.textContent));l&&l.click()});await p.waitForTimeout(800);await p.screenshot({path:'v14_kart.png'});
// yönetim bant kartı, market firma kartları
await p.evaluate(()=>goScr('yonetim'));await p.waitForTimeout(400);await p.evaluate(()=>document.getElementById('scrB').scrollTop=9999);await p.waitForTimeout(300);await p.screenshot({path:'v14_yonetim.png'});
await p.evaluate(()=>goScr('market'));await p.waitForTimeout(600);await p.evaluate(()=>document.getElementById('scrB').scrollTop=9999);await p.waitForTimeout(300);await p.screenshot({path:'v14_firma.png'});
// tesis: firma seferi rampada, dış arazi, depo rampası
await p.evaluate(()=>{const S=CORE.S();S.yolda=[];S.depo=30;CORE.firmaGonder('bur','Bursa',250,'trakya');goScr('tesis')});await p.waitForTimeout(9000);await p.screenshot({path:'v14_tesis.png'});
const w=()=>p.frames().find(f=>f.url().includes('tesis'));
log('rampa',await w().evaluate(()=>{const e=document.getElementById('f5');return e&&e.textContent}));
await w().evaluate(()=>{const b=[...document.querySelectorAll('button')].find(b=>/Fabrikaya gir/.test(b.textContent));b&&b.click()});await p.waitForTimeout(4000);
await w().evaluate(()=>{const b=[...document.querySelectorAll('button')].find(b=>b.textContent.trim()==='Depo');b&&b.click()});await p.waitForTimeout(8000);await p.screenshot({path:'v14_depo.png'});
log('ERRS',errs);await b.close()})();
