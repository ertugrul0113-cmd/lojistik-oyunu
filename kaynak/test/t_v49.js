// v4.5: haftalık ödeme, mazot tankı otomatik ve seviye, enerji dökümü, ihale masası, muhasebe kartı
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:1});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());await c.route('**/tesis.html',r=>r.fulfill({body:'<html></html>',contentType:'text/html'}));
const log=(k,v)=>console.log(k,JSON.stringify(v));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(1500);await p.tap('#yeni button');await p.waitForTimeout(2500);
await p.evaluate(()=>{const Z={m:10*60,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d})});
log('ödeme',await p.evaluate(()=>{const o=CORE.odemeY();return [o.gun,o.hafta,o.banka,o.bankaGun,CORE.haftaKalemler().length]}));
log('hafta öde',await p.evaluate(()=>{const S=CORE.S();S.kasa=1e6;const k0=S.kasa,h=CORE.haftaToplam();for(let i=0;i<7;i++){Z.d++;CORE.yeniGun()}return [S.gun,Math.round(k0-S.kasa),h,S.gecmis.filter(g=>/Hafta sonu/.test(g.t)).length]}));
log('tank',await p.evaluate(()=>{const S=CORE.S();S.yat.tank=1;S.tankL=100;S.kasa=50000;CORE.tankKontrol();const a=CORE.tankBilgi();S.kasa=3e6;CORE.tankKontrol();const b=CORE.tankBilgi();return [a.L,a.not.slice(0,30),b.L,b.kap]}));
log('tank büyüt',await p.evaluate(()=>{const S=CORE.S();S.teslimSayisi=50;S.paletTeslim=500;const ok=CORE.tankBuyut();return [ok,CORE.tankBilgi().kap,CORE.AYAR.yatirim.tank.esik,CORE.haftaKalemler().some(x=>/Mazot tankı/.test(x[0]))]}));
log('enerji',await p.evaluate(()=>{const e=CORE.enerjiAnlik();return [e.kw,e.L.length,e.pv]}));
log('ihale',await p.evaluate(()=>{const S=CORE.S();S.teslimSayisi=10;S.ihaleT=1;Z.m=600;const t=CORE.T();S.sonT=t-1;window.DBG=[t,t%1440,CORE.sehirListe().filter(c=>c.acik).length];
 // gündüze al
 CORE.tick();return [!!S.ihale,S.ihale&&S.ihale.adet,S.ihale&&CORE.ihale().sec_.map(x=>Math.round(x.sans*100))]}));
log('dbg',await p.evaluate(()=>window.DBG));log('teklif',await p.evaluate(()=>{const S=CORE.S();if(!S.ihale)return 'yok';const k0=S.kasa;const ok=CORE.ihaleTeklif(0);S.ihale.sans=1;S.ihale.sonucT=CORE.T();Z.m+=2;CORE.tick();const o=S.siparisler.find(x=>x.ihale);return [ok,k0-S.kasa,!!o,o&&o.ihale.teminat]}));
log('teminat süre dolar',await p.evaluate(()=>{const S=CORE.S(),o=S.siparisler.find(x=>x.ihale);if(!o)return'yok';o.son=CORE.T();Z.m+=2;CORE.tick();return [S.siparisler.includes(o),S.gecmis.slice(0,3).map(g=>g.t)]}));
await p.evaluate(()=>goScr('yonetim'));await p.waitForTimeout(600);
log('muhasebe',await p.evaluate(()=>{const t=document.querySelector('#scrB').innerText;return [/haftalık ödeme/.test(t),/SGK primleri/.test(t),/gelir vergisi/.test(t)]}));
log('kasaPop',await p.evaluate(()=>/Haftalık ödeme/.test(CORE.kasaPop())));
log('vergi',await p.evaluate(()=>{const S=CORE.S();S.kasa=5e6;const d=Z.d;S.ist[d]=S.ist[d]||{gel:{},gid:{}};S.ist[d].gel.satis=(S.ist[d].gel.satis||0)+400000;const k=CORE.bankaKalemleri().find(x=>x[2]==='vergi');
 let gun=d;while(gun%30!==0){gun++}const k0=S.kasa;Z.d=gun+1;CORE.yeniGun();const g=S.gecmis.find(x=>/Kurumlar vergisi/.test(x.t));return [!!k,k&&k[1],!!g,g&&g.m,S.vergiDevir||0]}));
log('zarar devri',await p.evaluate(()=>{const S=CORE.S();const d=Z.d;S.ist[d]=S.ist[d]||{gel:{},gid:{}};S.ist[d].gid.maas=(S.ist[d].gid.maas||0)+5e6;Z.d=d+30;CORE.yeniGun();return S.vergiDevir>0}));
log('hatalar',errs);await b.close()})();
