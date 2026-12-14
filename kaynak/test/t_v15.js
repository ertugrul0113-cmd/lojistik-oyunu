// v0.7: banka (kredi, mevduat, eksi bakiye, kredi notu, Merkez Bankası)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:2});let p=await c.newPage();
const errs=[];const izle=p=>{p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())})};izle(p);
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2000);
const log=(k,v)=>console.log(k,JSON.stringify(v));
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});
 window.gun=n=>{for(let i=0;i<n;i++){Z.d++;CORE.yeniGun()}};window.B=()=>CORE.S().banka});
log('ilk ay',await p.evaluate(()=>({lim:CORE.krediLimit(),ok:CORE.krediKullan(50000,6),faiz:CORE.krediFaiz(),not:B().not})));
await p.evaluate(()=>goScr('banka'));await p.waitForTimeout(500);await p.screenshot({path:'bk_ilk.png'});
log('ay sonu 1',await p.evaluate(()=>{const S=CORE.S();S.kasa=2e6;gun(30);return{gun:Z.d,not:B().not,kasa:S.kasa,mb:B().karar}}));
log('kredi',await p.evaluate(()=>{const S=CORE.S();S.ist[Z.d].gel.satis=1200000;const lim=CORE.krediLimit(),k0=S.kasa,ok=CORE.krediKullan(120000,6),k=B().kredi[0];
 return{lim,ok,fark:S.kasa-k0,k,fazla:CORE.krediKullan(500000,3),kal:CORE.ayKalemler().filter(x=>x[2]).map(x=>[x[0],x[1]])}}));
log('mevduat',await p.evaluate(()=>{const S=CORE.S(),k0=S.kasa,a=CORE.mevduat(100000),b=CORE.mevduat(-1e12),c=CORE.mevduat(150000);return{a,b,c,mev:B().mevduat,min:B().mevMin,fark:S.kasa-k0}}));
log('MB duyuru',await p.evaluate(()=>{gun(7);const k=B().karar,p0=B().politika;gun(7);return{gun:Z.d,duyuru:k,once:p0,sonra:B().politika,haber:CORE.mbHaber(),son:B().sonKarar}}));
log('ay sonu 2',await p.evaluate(()=>{const S=CORE.S();S.kasa=3e6;const g=CORE.gecmis?0:0;gun(61-Z.d);const k=B().kredi[0];return{gun:Z.d,kalanAy:k.kalanAy,kalan:k.kalan,odenen:S.gecmis.filter(x=>/Kredi|Mevduat/.test(x.t)).map(x=>[x.t,x.m]),not:B().not,min:B().mevMin}}));
log('ay sonu 3',await p.evaluate(()=>{gun(30);const S=CORE.S(),k=B().kredi[0];return{kalanAy:k.kalanAy,kalan:k.kalan,odenen:S.gecmis.filter(x=>/Kredi|Mevduat/.test(x.t)).slice(0,4).map(x=>[x.t,x.m])}}));
log('eksi bakiye',await p.evaluate(()=>{const S=CORE.S();S.kasa=-100000;const n0=B().not;gun(1);const g=S.gecmis.find(x=>/Eksi bakiye/.test(x.t));return{n0,not:B().not,faiz:g&&g.m}}));
log('ay sonu eksi',await p.evaluate(()=>{const S=CORE.S();S.kasa=0;const d=30-((Z.d-1)%30);const n0=B().not;gun(d);return{gun:Z.d,kasa:S.kasa,n0,not:B().not,harf:CORE.notHarf(B().not),lim:CORE.krediLimit()}}));
await p.evaluate(()=>{CORE.S().kasa=900000;goScr('banka')});await p.waitForTimeout(500);await p.screenshot({path:'bk_dolu.png',fullPage:true});
log('erken kapat',await p.evaluate(()=>{const S=CORE.S(),k=B().kredi[0],k0=S.kasa,m=k.kalan;const ok=CORE.krediKapat(k.id);return{ok,m,odenen:k0-S.kasa,kalan:B().kredi.length}}));
// arayüz düğmeleri
log('düğmeler',await p.evaluate(()=>{const S=CORE.S();S.ist[Z.d].gel.satis=2000000;B().not=70;goScr('banka');const q=s=>document.querySelector(`#scrB [data-b="${s}"]`);
 const t=[...document.querySelectorAll('#scrB [data-b^="sec:t:"]')];t[t.length-1].click();q('sec:v:12').click();const n0=B().kredi.length;q('kul').click();q('yat:25000').click();
 return{yeni:B().kredi.length-n0,k:B().kredi.slice(-1)[0],mev:B().mevduat}}));
// eski kayıt: banka alanı yok
const eski=await p.evaluate(()=>{const r=JSON.parse(JSON.stringify(CORE.S()));delete r.banka;return JSON.stringify(r)});await p.close();
const p2=await c.newPage();izle(p2);await p2.addInitScript(v=>{if(!sessionStorage.getItem('x')){sessionStorage.setItem('x',1);localStorage.setItem('lojistik_kayit',v)}},eski);
await p2.goto('http://localhost:8765/index.html');await p2.waitForTimeout(2500);
log('eski kayıt',await p2.evaluate(()=>{goScr('banka');return{b:CORE.S().banka,html:document.querySelector('#scrB').textContent.slice(0,60)}}));
log('ERRS',errs);await b.close()})();
