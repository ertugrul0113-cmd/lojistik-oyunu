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
// yol çarpanı teklife girer: Zonguldak'a sis, sabah 07:30 kalkış
log('sis',await p.evaluate(()=>{const S=CORE.S(),d0=CORE.teklif('ist',156).dur;S.olaylar=[{id:900,k:'sis',bas:0,bit:9e6,duy:0,p:{},sec:null},{id:901,k:'yolCalisma',bas:0,bit:9e6,duy:0,p:{k:'ist'},sec:null}];
 return{once:+d0.toFixed(1),sonra:+CORE.teklif('ist',156).dur.toFixed(1),zon:CORE.yolC('zon').c,html:/Yol çalışması/.test(CORE.yolDurum('ist'))}}));
// karar: acil sipariş teklifi kabul
log('acil',await p.evaluate(()=>{const S=CORE.S();S.siparisler=[];const t=CORE.T();S.olaylar=[{id:902,k:'acil',bas:t,bit:t+60,son:t+60,duy:t,p:{k:'ist',adet:6,fiyat:10000},sec:null}];
 const ok=CORE.olaySec(902,'evet'),o=S.siparisler.find(x=>x.k==='ist');return{ok,adet:o&&o.adet,fiyat:o&&o.fiyat,acil:o&&o.acil,tekrar:CORE.olaySec(902,'evet')}}));
// hazırlık alımı ve itfaiye: sistem yoksa ek prim
log('itfaiye',await p.evaluate(()=>{const S=CORE.S();S.kasa=1e6;const t=CORE.T();S.olaylar=[{id:903,k:'itfaiye',bas:t+5,bit:t+5,duy:t,p:{},sec:null}];adv(20);const ek=CORE.ayKalemler().find(x=>/Yangın/.test(x[0]));const al=CORE.olayAl('yangin');return{ek:ek&&ek[1],al,sonra:!!CORE.ayKalemler().find(x=>/Yangın/.test(x[0]))}}));
// asgari ücret: maaş ve fiyat artar
log('asgari',await p.evaluate(()=>{const S=CORE.S(),m0=CORE.AYAR.ayGiderleri[0][1],t=CORE.T();S.olaylar=[{id:904,k:'asgari',bas:t+5,bit:t+5,duy:t,p:{},sec:null}];adv(20);return{m0,m1:CORE.AYAR.ayGiderleri[0][1],fc:S.fiyatC}}));
// üretim: usta önerisi kabul → 08-12 bant durur, sonra %5 hızlı
log('usta',await p.evaluate(()=>{const S=CORE.S();S.tomruk=300;S.depo=0;S.besleme=16;Z.m=0;Z.d++;CORE.yeniGun();const t=CORE.T();S.olaylar=[{id:905,k:'usta',bas:t,bit:t+1440,son:t+1,duy:t,p:{},sec:null}];CORE.olaySec(905,'evet');
 adv(12*60);const u12=S.bugun.uretilen;adv(12*60);return{u12,bonus:S.bantBonus}}));
// bir oyun yılı: çökme yok, olaylar çıkıyor
log('yil',await p.evaluate(()=>{const S=CORE.S();S.kasa=5e7;S.tomruk=300;S.olaylar=[];const k=new Set();for(let d=0;d<365;d++){adv(1440);for(const o of S.olaylar)k.add(o.k)}return{cesit:k.size,mazot:CORE.AYAR.mazotFiyat,maasC:S.maasC}}));
// eski kayıt (olay alanları yok) yüklenir
log('eski kayıt',await p.evaluate(()=>{const S=CORE.S(),x=JSON.parse(JSON.stringify(S));for(const k of ['olaylar','olaySon','maasC','fiyatC','mazotC','al','sigortaEk','yolKisa','bantBonus'])delete x[k];localStorage.setItem('lojistik_kayit',JSON.stringify(x));return true}));
await p.reload();await p.waitForTimeout(2500);
log('yüklendi',await p.evaluate(()=>({m:CORE.AYAR.mazotFiyat,y:CORE.olayHTML().length>50,h:CORE.olayHaber().length>=0})));
console.log('ERRS',JSON.stringify(errs));await b.close()})();
