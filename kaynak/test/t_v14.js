// v0.6: rampa sırası, Rampa 2 kaydı ve operatör maaşı
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:2});let p=await c.newPage();
const errs=[];const izle=p=>{p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('c:'+m.text())})};izle(p);
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.tap('#yeni button');await p.waitForTimeout(2000);
const log=(k,v)=>console.log(k,JSON.stringify(v));
// gerçek saat; sadece mantık
log('tek rampa',await p.evaluate(()=>{const S=CORE.S();S.depo=40;CORE.kirala('trakya');const t=CORE.T();
 const y1=CORE.gonder('bur','Bursa',250),y2=CORE.gonder('ist','İstanbul',156);
 return{y1:[y1.tY-t,y1.t0-t],y2:[y2.tY-t,y2.t0-t],durum2:CORE.aracDurum(S.araclar[1]).t,bekle:Math.round(CORE.rampaBekle())}}));
log('firma da sırada',await p.evaluate(()=>{const t=CORE.T(),y=CORE.firmaGonder('esk','Eskişehir',330,'trakya');return y&&{tY:y.tY-t}}));
log('rampa 2',await p.evaluate(()=>{const S=CORE.S(),k0=S.kasa,t=CORE.T(),ok=CORE.rampaKur(),tekrar=CORE.rampaKur();return{ok,sira:S.yolda.map(y=>Math.round(y.tY-t)),odenen:k0-S.kasa,tekrar,rampa:S.rampa,ay:CORE.ayKalemler().filter(x=>/operatör/.test(x[0]))}}));
log('iki rampa',await p.evaluate(()=>{const S=CORE.S();CORE.tirAl;S.teslimSayisi=20;S.ciro=2e6;S.kasa+=200000;CORE.tirAl('dizel');const t=CORE.T(),y=CORE.gonder('bur','Bursa',250);return y&&{tY:Math.round(y.tY-t),not:'iki rampa: ilk iki yüklemeden biri bitince başlar'}}));
// tesis: Rampa 2 kayıttan kurulu gelmeli
await p.evaluate(()=>CORE.kaydet());await p.close();p=await c.newPage();izle(p);await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2500);
log('yeniden açılış',await p.evaluate(()=>({rampa:CORE.S().rampa,yolda:CORE.S().yolda.length})));
await p.evaluate(()=>goScr('tesis'));await p.waitForTimeout(7000);await p.evaluate(()=>{const w=document.getElementById('tesisF').contentWindow;w.tesisAdim(5)});await p.waitForTimeout(6000);
await p.screenshot({path:'rp_tesis.png'});
await p.evaluate(()=>{goScr('filo')});await p.waitForTimeout(600);await p.screenshot({path:'rp_filo.png'});
log('ERRS',errs);await b.close()})();
