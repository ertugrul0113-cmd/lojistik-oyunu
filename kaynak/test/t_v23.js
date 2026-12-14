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
// v1.5: denge, itibar, rakip, döviz, çek
log('denge',await p.evaluate(()=>({kamyon:CORE.aracFiyat('kamyon'),std:CORE.aracFiyat('std','tente'),ev:CORE.aracFiyat('ev','tente'),kira:CORE.AYAR.firmalar.map(F=>F.arac.gunluk)})));
log('itibar',await p.evaluate(()=>{const S=CORE.S();S.depo=60;S.kasa=1e6;const r=[CORE.itb()];S.siparisler=[{id:600,k:'ist',n:'İstanbul',adet:10,top:10,fiyat:9000,son:CORE.T()+3000,birikim:0,teslim:0}];CORE.gonder('ist','İstanbul',156,false);let n=0;while(S.siparisler.some(o=>o.id===600)&&n<3000){adv(5);n++}r.push(CORE.itb());
 S.siparisler=[{id:601,k:'bur',n:'Bursa',adet:10,top:10,fiyat:9000,son:CORE.T()+5,birikim:0,teslim:0}];adv(30);r.push(CORE.itb());return r}));
log('rakip',await p.evaluate(()=>{const S=CORE.S();S.yolda=[];S.seri=[];S.siparisler=[{id:602,k:'bur',n:'Bursa',adet:10,top:10,fiyat:9000,son:CORE.T()+3000,birikim:0,teslim:0,rakip:{id:'a',ad:'Akın Kereste',t:CORE.T()+30}}];adv(60);return{kalan:S.siparisler.filter(o=>o.id===602).length,aldi:S.rakipAldi}}));
log('üretim',await p.evaluate(()=>{const S=CORE.S();S.itibar=80;S.teslimSayisi=20;const say={ihr:0,cek:0,rakip:0,top:0};for(let i=0;i<60;i++){S.siparisler=[];S.sonSiparisT=-1e9;adv(5);for(const o of S.siparisler){say.top++;if(o.ihr)say.ihr++;if(o.cek)say.cek++;if(o.rakip)say.rakip++}}return say}));
log('ihracat ödeme',await p.evaluate(()=>{const S=CORE.S();S.yolda=[];S.seri=[];S.depo=60;S.siparisler=[{id:603,k:'ist',n:'İstanbul',adet:10,top:10,fiyat:12000,fiyatD:250,kur0:48,ihr:'Almanya',son:CORE.T()+3000,birikim:0,teslim:0}];const k0=S.kasa;CORE.gonder('ist','İstanbul',156,false);let n=0;while(S.siparisler.some(o=>o.id===603)&&n<3000){adv(5);n++}const e=S.doviz.eur,kasaFark=S.kasa-k0;adv(1440*3);const kur=CORE.kur('eur');const k1=S.kasa;CORE.dovizBoz(e);return{eur:e,kasaFark,kur,bozulan:S.kasa-k1}}));
log('çek',await p.evaluate(()=>{const S=CORE.S();S.yolda=[];S.seri=[];S.siparisler=[{id:604,k:'ist',n:'İstanbul',adet:10,top:10,fiyat:9000,cek:{vade:30,risk:1},son:CORE.T()+3000,birikim:0,teslim:0}];CORE.gonder('ist','İstanbul',156,false);let n=0;while(S.siparisler.some(o=>o.id===604)&&n<3000){adv(5);n++}const c=S.cekler[0];const k0=S.kasa;const kir=CORE.cekKirdir(c.id);const k1=S.kasa;c.vade=CORE.T();adv(10);return{tutar:c.tutar,kirdirma:k1-k0,durum:c.durum,rucu:S.kasa-k1}}));
await p.evaluate(()=>goScr('banka'));await p.waitForTimeout(500);await p.evaluate(()=>document.getElementById('scrB').scrollTop=9999);await p.waitForTimeout(300);await p.screenshot({path:'v15_banka.png'});
await p.evaluate(()=>{goScr('harita');document.querySelector('[data-p="itibar"]').click()});await p.waitForTimeout(500);await p.screenshot({path:'v15_itibar.png'});
log('ERRS',errs);await b.close()})();
