// v1.8: duyurulan olaylar (yol, fabrika, depo, müşteri, piyasa)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:2});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())});
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2000);
const log=(k,v)=>console.log(k,JSON.stringify(v));
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});
 window.adv=dk=>{for(let i=0;i<dk;i+=10){Z.m+=10;if(Z.m>=1440){Z.m-=1440;Z.d++;CORE.yeniGun()}CORE.tick()}};CORE.tick()});
log('kilit',await p.evaluate(()=>{const S=CORE.S();S.siparisler=[];CORE.siparisUret();const o=S.siparisler[0];return{gar:CORE.termGonder('gar',String(o.id)),acik:CORE.termAcik('gar')}}));
const r=await p.evaluate(()=>{const S=CORE.S();S.donem=1;S.kasa=2e6;S.depo=50;S.siparisler=[];let o;for(let i=0;i<40;i++){S.siparisler=[];o=CORE.siparisUret();if(o&&['ank','esk','kon','ist'].includes(o.k))break}
 o.adet=30;o.top=30;const tk=CORE.termTeklif('gar',o.id),k0=S.kasa;const ok=CORE.termGonder('gar',String(o.id));return{k:o.k,tk:{adet:tk.adet,ucret:tk.ucret,km:tk.km,kalk:tk.kalk-CORE.T(),yol:tk.varis-tk.kalk},ok,odenen:k0-S.kasa,depo:S.depo,kalan:CORE.sipKalan(o),term:S.term.length}});log('gar',r);
log('gar varış',await p.evaluate(()=>{const S=CORE.S(),ts=S.teslimSayisi;adv(3*1440);const o=S.siparisler[0];return{ts:S.teslimSayisi-ts,term:S.term.length,acik:S.siparisler.length,o:o&&{adet:o.adet,teslim:o.teslim}}}));
log('liman kilit',await p.evaluate(()=>CORE.termGonder('liman','DE')));
log('liman',await p.evaluate(()=>{const S=CORE.S();S.donem=3;S.depo=60;S.kasa=2e6;const k0=S.kasa,e0=(S.doviz||{}).eur||0;const a=CORE.termGonder('liman','GB');const b=CORE.termGonder('liman','GB');return{a,b,odenen:k0-S.kasa,depo:S.depo,e0}}));
log('liman varış',await p.evaluate(()=>{const S=CORE.S(),e0=(S.doviz||{}).eur||0;adv(16*1440);return{eur:((S.doviz||{}).eur||0)-e0,term:S.term.length}}));
log('hava',await p.evaluate(()=>{const S=CORE.S();S.depo=10;S.siparisler=[];let o;for(let i=0;i<40;i++){S.siparisler=[];o=CORE.siparisUret();if(o&&['ank','izm','ist','ant'].includes(o.k))break}const k0=S.kasa;const ok=CORE.termGonder('hava',String(o.id));const x=S.term[S.term.length-1];return{ok,adet:x&&x.adet,odenen:k0-S.kasa,sure:x&&x.varis-CORE.T()}}));
await p.evaluate(()=>goScr('terminal'));await p.waitForTimeout(700);await p.screenshot({path:'term.png'});
log('düğme',await p.evaluate(()=>{const b=document.querySelector('#scrB [data-t^="liman:"]:not([disabled])');const n=CORE.S().term.length;if(b)b.click();return{b:!!b,art:CORE.S().term.length-n}}));
log('ERRS',errs);await b.close()})();
