// v2.1: Bursa rakip dengesi, gar ücreti, rakip özeti kartı, limandan kereste/sunta/mobilya ihracatı
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:2});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())});
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2500);
const log=(k,v)=>console.log(k,JSON.stringify(v));
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});
 window.adv=dk=>{for(let i=0;i<dk;i+=10){Z.m+=10;if(Z.m>=1440){Z.m-=1440;Z.d++;CORE.yeniGun()}CORE.tick()}};CORE.tick()});
// Bursa'da rakip teklif oranı (Esnaf dönemi)
log('bursa rakip oranı',await p.evaluate(()=>{const S=CORE.S();let n=0,r=0;for(let i=0;i<3000;i++){S.siparisler=[];const o=CORE.siparisUret();if(o&&o.k==='bur'&&!o.ihracat&&!o.buyuk){n++;if(o.rakip)r++}}S.siparisler=[];return{n,oran:+(r/n).toFixed(2)}}));
log('gar paletKm',await p.evaluate(()=>CORE.AYAR?CORE.AYAR.terminal.gar.paletKm:null));
// rakip özeti
await p.evaluate(()=>{const S=CORE.S();S.siparisler=[];for(let i=0;i<200&&!S.siparisler.some(o=>o.rakip);i++){S.siparisler=[];CORE.siparisUret()}});
await p.waitForTimeout(1700);
log('rakip düğmesi',await p.evaluate(()=>document.getElementById('rakipB').textContent));
const fr=p.frames().find(f=>f.url().includes('tesis.html'));await fr.waitForTimeout(1700);
log('tesis kutusu',await fr.evaluate(()=>document.getElementById('rkB').textContent));
await fr.evaluate(()=>document.getElementById('rkC').click());await p.waitForTimeout(400);
log('tesis kartı',await fr.evaluate(()=>{const e=document.getElementById('rkP');return{acik:!e.hidden,metin:e.innerText.slice(0,200)}}));
await p.screenshot({path:'/tmp/claude-0/s/352157143435/scratchpad/rakip_tesis.png'});
await fr.evaluate(()=>document.querySelector('#rkP button').click());await p.waitForFunction(()=>!document.getElementById('scr').hidden,null,{timeout:20000});
log('yönetime geçti',await p.evaluate(()=>({scr:!document.getElementById('scr').hidden,t:document.getElementById('scrT').textContent})));
await p.evaluate(()=>{document.getElementById('back').click()});await p.waitForTimeout(1500);
await p.tap('#rakipBtn');await p.waitForTimeout(400);
log('rakip kartı',await p.evaluate(()=>{const e=document.getElementById('pop');return{acik:!e.hidden,metin:e.innerText.slice(0,300)}}));
await p.screenshot({path:'/tmp/claude-0/s/352157143435/scratchpad/rakip_harita.png'});
await p.evaluate(()=>closePop());
// liman: ürünler
log('liman',await p.evaluate(()=>{const S=CORE.S();S.donem=3;S.kasa=3e6;S.depo=40;S.suntaHat=1;S.sunta=25;S.mobHat=1;S.mob=13;S.siparisler=[];
 const ur=CORE.limanUrunler();const tk=['kereste','sunta','mobilya'].map(u=>{const t=CORE.limanTeklif('DE',u);return{u,eur:t.eur,kont:t.kont,tc:t.tc}});
 const a=CORE.termGonder('liman','DE','mobilya');const mob=S.mob;const bb=CORE.termGonder('liman','DE','mobilya');
 const cc=CORE.termGonder('liman','RU','sunta');return{ur,tk,a,mob,ikinciMobilya:bb,sunta:cc,suntaKalan:S.sunta,term:S.term.map(x=>x.urun+':'+x.adet)}}));
await p.evaluate(()=>goScr('terminal'));await p.waitForTimeout(700);
await p.evaluate(()=>{const b=document.querySelector('[data-lu="mobilya"]');b&&b.click()});await p.waitForTimeout(300);
log('liman ekran',await p.evaluate(()=>({sec:(document.querySelector('.luS .on')||{}).textContent,btn:[...document.querySelectorAll('#scrB [data-t^="liman:"]')].slice(0,2).map(b=>b.dataset.t+' '+b.disabled+' '+b.textContent)})));
await p.evaluate(()=>{const t=document.querySelector('.luS');t&&t.scrollIntoView()});await p.waitForTimeout(300);
await p.screenshot({path:'/tmp/claude-0/s/352157143435/scratchpad/liman.png'});
log('varış',await p.evaluate(()=>{const S=CORE.S(),e0=(S.doviz||{}).eur||0;adv(16*1440);return{eur:Math.round(((S.doviz||{}).eur||0)-e0),term:S.term.length,g:S.gecmis.filter(x=>/Konteyner/.test(x.t)).map(x=>x.t).slice(0,3)}}));
// eski kayıt: limanUrun yokken
log('ERRS',errs);await b.close()})();
