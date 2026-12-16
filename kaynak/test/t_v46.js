// v4.2 Terminal: kalkış panosu, sevkiyat planı, canlı takip, yolda karar, varış bildirimi
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:1});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());await c.route('**/tesis.html',r=>r.fulfill({body:'<html></html>',contentType:'text/html'}));
const log=(k,v)=>console.log(k,JSON.stringify(v));const SH=process.env.SHOT;
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(1500);await p.tap('#yeni button');await p.waitForTimeout(2500);
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});CORE.tick();const S=CORE.S();S.donem=3;S.kasa=5e6;S.depo=60;S.siparisler.forEach(o=>o.rakip=null);
 S.siparisler.push({id:9001,k:'ank',n:'Ankara',adet:30,top:30,fiyat:9000,son:CORE.T()+3000,birikim:0,teslim:0},{id:9002,k:'izm',n:'İzmir',adet:8,top:8,fiyat:9500,son:CORE.T()+400,birikim:0,teslim:0});goScr('terminal')});
await p.waitForTimeout(800);
log('pano',await p.evaluate(()=>{const e=document.querySelector('.tkPano');return e?e.innerText.replace(/\s+/g,' ').slice(0,300):'yok'}));
if(SH)await p.screenshot({path:SH+'/v46_pano.png'});
await p.evaluate(()=>document.querySelector('[data-t="gar:9001"]').click());await p.waitForTimeout(400);
log('plan kartı',await p.evaluate(()=>{const e=document.getElementById('plK');return e?e.innerText.replace(/\s+/g,' ').slice(0,500):'yok'}));
log('henüz gönderilmedi',await p.evaluate(()=>(CORE.S().term||[]).length));
if(SH)await p.screenshot({path:SH+'/v46_plan.png'});
await p.evaluate(()=>document.querySelector('#plK .ev').click());await p.waitForTimeout(500);
log('gönderildi',await p.evaluate(()=>CORE.S().term.map(x=>[x.mod,x.adet,!!x.varis0,x.ucret])));
// liman
await p.evaluate(()=>{const b=document.querySelector('[data-t^="liman:DE"]');b&&b.removeAttribute('disabled');b&&b.click()});await p.waitForTimeout(400);
log('liman planı',await p.evaluate(()=>{const e=document.getElementById('plK');return e?e.innerText.replace(/\s+/g,' ').slice(0,300):'yok'}));
await p.evaluate(()=>{const e=document.querySelector('#plK .ev');e&&e.click()});await p.waitForTimeout(500);
// kalkış sonrası, yolun ortası
await p.evaluate(()=>{const x=CORE.S().term.find(x=>x.mod==='gar');Z.m=Math.round(x.kalk+(x.varis0-x.kalk)*.3)%1440;Z.d=Math.floor((x.kalk+(x.varis0-x.kalk)*.3)/1440)+1;CORE.S().yolKararT=-999;const R=Math.random;Math.random=()=>0.01;window.RR=R;CORE.tick()});
await p.waitForTimeout(1200);await p.evaluate(()=>{Math.random=window.RR});
log('takip kartı',await p.evaluate(()=>{const e=document.querySelector('.tkK');return e?e.innerText.replace(/\s+/g,' ').slice(0,400):'yok'}));
log('karar',await p.evaluate(()=>{const e=document.getElementById('tmK');return e?e.innerText.replace(/\s+/g,' ').slice(0,200):'yok'}));
if(SH)await p.screenshot({path:SH+'/v46_takip.png'});
const v0=await p.evaluate(()=>CORE.S().term.find(x=>x.mod==='gar').varis);
await p.evaluate(()=>{const b=document.querySelector('#tmK [data-i="0"]');b&&b.click()});await p.waitForTimeout(300);
if(SH){await p.evaluate(()=>document.querySelector('.tkK').scrollIntoView());await p.waitForTimeout(600);await (await p.$('.tkK')).screenshot({path:SH+'/v46_kart.png'})}
log('karar sonrası gecikme',await p.evaluate(v=>{const x=CORE.S().term.find(x=>x.mod==='gar');return [x.varis-v,(x.log||[]).map(l=>l.m)]},v0));
// harita göstergesi
await p.evaluate(()=>goScr('harita'));await p.waitForTimeout(700);
log('harita göstergesi',await p.evaluate(()=>{const e=document.getElementById('tkChip');return e&&!e.hidden?e.textContent:'yok'}));
// varış
await p.evaluate(()=>{const x=CORE.S().term.find(x=>x.mod==='gar');Z.d=Math.floor(x.varis/1440)+1;Z.m=x.varis%1440+1;CORE.tick()});await p.waitForTimeout(600);
log('varış bildirimi',await p.evaluate(()=>[...document.querySelectorAll('.nt')].map(x=>x.innerText.replace(/\s+/g,' ')).filter(x=>/vardı/.test(x))));
log('hatalar',errs);await b.close()})();
