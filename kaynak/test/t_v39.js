// v3.1 gıda hattı, rakip tırları şubelerden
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
log('kilit',await p.evaluate(()=>{const S=CORE.S();S.kasa=3e7;return{kur:CORE.gidaKur(),gida:!!S.gidaHat,kart:document.createElement('div').innerHTML=CORE.gidaHTML().slice(0,0)}}));
log('hedef açık, kur',await p.evaluate(()=>{const S=CORE.S();S.donem=2;S.ciro=13e6;const a=S.araclar[0];a.tur='mazotlu tır';a.cekici='std';a.dorse='frigo';a.kap=18;const k0=S.kasa;const r=CORE.gidaKur();return{r,hat:S.gidaHat,harcanan:k0-S.kasa}}));
log('üretim 1 gün',await p.evaluate(()=>{const S=CORE.S();S.depo=0;const k0=S.kasa;window.adv(24*60);return{gida:S.gida,bugunOnce:S.gidaB,kasaFark:Math.round(S.kasa-k0),boz:S.gidaBoz||0}}));
log('bozulma 3 gün durdurulmuş',await p.evaluate(()=>{const S=CORE.S();CORE.gidaDur();const g0=S.gida;window.adv(3*24*60);return{g0,g:S.gida,boz:S.gidaBoz}}));
log('gıda siparişi',await p.evaluate(()=>{const S=CORE.S();CORE.AYAR.gida.oran=1;CORE.AYAR.mobilya.oran=0;CORE.AYAR.rakipOlasilik=5;let o;for(let i=0;i<40;i++){S.siparisler=[];o=CORE.siparisUret();if(o&&o.urun==='gıda')break}
 return o&&{urun:o.urun,adet:o.adet,fiyat:o.fiyat,sure:Math.round((o.son-CORE.T())/60),rakip:!!o.rakip}}));
log('firma gıda taşımaz',await p.evaluate(()=>{const S=CORE.S();const o=S.siparisler[0];const sl=CORE.sehirListe().find(c=>c.k===o.k);return CORE.AYAR.firmalar.map(F=>CORE.firmaTeklif(o.k,sl.km,F.id).adet)}));
log('gönder (frigo)',await p.evaluate(()=>{const S=CORE.S();S.yolda=[];S.seri=[];const o=S.siparisler[0];const sl=CORE.sehirListe().find(c=>c.k===o.k);const r=CORE.gonder(o.k,o.n,sl.km,false);const y=S.yolda[0];return{r:!!r,adet:y&&y.adet,urun:o.urun,gida:S.gida}}));
log('liman ürünleri',await p.evaluate(()=>Object.keys(CORE.AYAR.terminal.liman.urun)));
await p.evaluate(()=>{goScr('yonetim')});await p.waitForTimeout(800);
log('yönetim kartı',await p.evaluate(()=>{const t=[...document.querySelectorAll('.tile h3')].find(h=>h.textContent.includes('Gıda'));return t?t.parentElement.innerText.slice(0,300):'yok'}));
await p.evaluate(()=>{goScr('harita')});await p.waitForTimeout(800);
log('rakip filo',await p.evaluate(()=>{const S=CORE.S();S.rakipD.a.sube.push('ank');S.rakipD.a.donem=1;return 1}));await p.waitForTimeout(3500);
log('etiketler',await p.evaluate(()=>[...document.querySelectorAll('.lbl small')].map(x=>x.innerText).filter(x=>/şube|merkez/.test(x))));
log('hatalar',errs);await b.close()})();
