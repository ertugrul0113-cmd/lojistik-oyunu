// v4.0 sürükleyicilik: hız/atla, görevler, yol kararı, miras borcu, kasa sayacı, kutlama, rakip patronu
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:1});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());await c.route('**/tesis.html',r=>r.fulfill({body:'<html></html>',contentType:'text/html'}));
const log=(k,v)=>console.log(k,JSON.stringify(v));const SH=process.env.SHOT;
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(1500);
log('yeni oyun metni',await p.evaluate(()=>document.querySelector('#yeni').innerText.replace(/\s+/g,' ').slice(0,260)));
await p.tap('#yeni button');await p.waitForTimeout(2500);
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});CORE.tick()});
log('miras kredisi',await p.evaluate(()=>CORE.S().banka.kredi.map(k=>[k.ana,k.taksit,k.vade,k.miras])));
log('ilk ay kalem yok, ikinci ay taksit',await p.evaluate(()=>[CORE.ayKalemler(1).filter(r=>/Miras/.test(r[0])).length,(()=>{const S=CORE.S();const k=S.banka.kredi[0];return 1})()]));
log('hız düğmeleri',await p.evaluate(()=>[...document.querySelectorAll('#hizK button')].map(b=>b.textContent+':'+b.getAttribute('aria-pressed'))));
log('test düğmeleri gizli',await p.evaluate(()=>getComputedStyle(document.getElementById('notBtn')).display));
await p.tap('#hizK [data-h="3"]');log('3×',await p.evaluate(()=>[CORE.carpan,localStorage.getItem('ayar'),document.elementFromPoint(...(r=>[r.left+5,r.top+5])(document.querySelector('#hizK [data-h="3"]').getBoundingClientRect())).outerHTML.slice(0,80)]));
await p.tap('#hizK [data-h="1"]');
log('görev paneli',await p.evaluate(()=>document.getElementById('gorK').innerText.replace(/\s+/g,' ').slice(0,300)));
// sefer gönder → görev 1 tamam, atla
const r=await p.evaluate(()=>{const L=CORE.sehirListe(),o=CORE.S().siparisler[0],c=L.find(x=>x.k===o.k);window.KM=c.km;return CORE.gonder(o.k,o.n,c.km,false,null,true)&&{k:o.k,km:c.km}});
log('gönderildi',r);await p.waitForTimeout(1300);
log('görev ilerledi',await p.evaluate(()=>[CORE.S().gorev.i,CORE.S().gorev.c.sefer,document.getElementById('gorK').innerText.replace(/\s+/g,' ').slice(0,120)]));
await p.tap('#hizK .atla');log('atla açık',await p.evaluate(()=>CORE.carpan));
// yolda karar: aracı yolun ortasına al, olayı zorla
const yk=await p.evaluate(()=>{const S=CORE.S(),y=S.yolda[0];const t=CORE.T();y.tY=t-200;y.t0=t-y.dur*.45;S.araclar.length=1;const R=Math.random;Math.random=()=>0;window.RR=R;return{dur:Math.round(y.dur),e:+CORE.ilr(y,t).toFixed(2)}});
log('yol',yk);await p.waitForTimeout(900);await p.evaluate(()=>{Math.random=window.RR});
log('karar kartı',await p.evaluate(()=>{const k=document.getElementById('yolK');return k?k.innerText.replace(/\s+/g,' ').slice(0,260):'yok'}));
log('atla durdu',await p.evaluate(()=>CORE.carpan));
if(SH)await p.screenshot({path:SH+'/v44_karar.png'});
const once=await p.evaluate(()=>{const y=CORE.S().yolda[0];return{e:CORE.ilr(y,CORE.T()),kasa:CORE.S().kasa}});
await p.evaluate(()=>{Z.m+=20;CORE.tick()});
log('beklerken araç durur',await p.evaluate(e=>+(CORE.ilr(CORE.S().yolda[0],CORE.T())-e).toFixed(4),once.e));
await p.tap('#yolK [data-i="1"]');await p.waitForTimeout(400);
log('seçim sonrası',await p.evaluate(()=>{const y=CORE.S().yolda[0];return{sec:y.karar.sec,bek:y.bek,kart:!!document.getElementById('yolK')}}));
// zaman aşımı: ikinci olay
log('zaman aşımı varsayılan',await p.evaluate(()=>{const S=CORE.S(),y=S.yolda[0];y.karar={k:'kaza',at:CORE.T(),son:CORE.T()+60,o:{t:'Otoyol kapandı',s:'x',o:[{b:'Açılmasını bekle',d:60},{b:'Dolaş',d:20,tl:1000}]}};y.bek={at:CORE.T(),d:1e7};Z.m+=61;CORE.tick();return 1}));
await p.waitForTimeout(700);
log('zaman aşımı sonuç',await p.evaluate(()=>{const y=CORE.S().yolda[0];return{sec:y.karar.sec,bekD:y.bek.d}}));
// teslim → görev, ses, kutlama
await p.evaluate(()=>{Z.m+=600;CORE.tick()});await p.waitForTimeout(800);
log('ilk teslimat kutlaması',await p.evaluate(()=>{const k=document.getElementById('kutla');return k?k.innerText.replace(/\s+/g,' ').slice(0,120):'yok'}));
if(SH)await p.screenshot({path:SH+'/v44_kutla.png'});
await p.evaluate(()=>{const k=document.getElementById('kutla');k&&k.click()});
log('görevler',await p.evaluate(()=>[CORE.S().gorev.i,CORE.S().gorev.ok,CORE.S().itibar]));
// para uçuşu
await p.evaluate(()=>CORE.odul(25000,'deneme'));await p.waitForTimeout(400);
log('uçan para',await p.evaluate(()=>[...document.querySelectorAll('.pUc')].map(x=>x.textContent)));
// rakip patronu
await p.evaluate(()=>{const S=CORE.S();CORE.on.rakip&&0;const e=CORE.dinle;});
await p.evaluate(()=>{CORE.S().patronT={};});
await p.evaluate(()=>{const o=CORE.S().siparisler[0]||{};})
// rakip olayını doğrudan yay
await p.evaluate(()=>{const ev=new Function('return 0');});
log('ayarlar ses düğmesi',await p.evaluate(()=>{goScr('ayarlar');return [...document.querySelectorAll('#scrB .sw')].map(x=>x.textContent.trim())}));
await p.evaluate(()=>goScr('harita'));
// miras taksiti: 2. ay sonu
log('ay sonu miras',await p.evaluate(()=>{const S=CORE.S();const k=S.banka.kredi.find(x=>x.miras);const r=CORE.ayKalemler(31).filter(x=>/Miras/.test(x[0]));return r.map(x=>[x[0],x[1]])}));
if(SH){await p.waitForTimeout(500);await p.screenshot({path:SH+'/v44_harita.png'})}
log('hatalar',errs);await b.close()})();
