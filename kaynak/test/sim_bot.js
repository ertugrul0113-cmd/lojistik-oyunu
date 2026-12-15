// Denge botu (v3.4): bir yıl oynar, dönem günlerini ve ay sonu kasasını yazar.
// Dikkatli oyuncu gibi: yalnız yükü hazır olan siparişe gider, kalan keresteyi pazara satar, para varsa tır alır,
// dönem atlar, vardiya açar, hatları kurar, metal için sac bobini alır. Kullanım: node sim_bot.js [gün=365]
const {chromium}=require('playwright');const fs=require('fs');const GUN=+(process.argv[2]||365);
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:844,height:390}});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await c.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await c.route('**/OrbitControls.js',r=>r.fulfill({body:fs.readFileSync('t3/node_modules/three/examples/js/controls/OrbitControls.js'),contentType:'text/javascript'}));
await c.route('https://fonts.**',r=>r.abort());await c.route('**/tesis.html',r=>r.fulfill({body:'<html></html>',contentType:'text/html'}));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(2000);await p.click('#yeni button');await p.waitForTimeout(2000);
await p.evaluate(()=>{const Z={m:7*60+30,d:1};window.Z=Z;CORE.zamanBagla(()=>({m:Z.m,d:Z.d}),(m,d)=>{Z.m=m;Z.d=d});CORE.msg=()=>{};
 const S=()=>CORE.S(),A=CORE.AYAR;window.LOG=[];window.OLAY=[];CORE.otoTomrukAyar(1);
 const km=k=>(CORE.sehirListe().find(x=>x.k===k)||{}).km||999;
 const kalan=o=>o.adet-S().yolda.filter(y=>y.sip===o.id&&!y.teslim).reduce((a,y)=>a+y.adet,0);
 const filoMax=()=>[2,4,7,10][S().donem||0];
 window.bot=()=>{const s=S();
  for(const a of CORE.bosArac()){let en=null;
   for(const o of s.siparisler){if(o.navlun)continue;const kl=kalan(o);if(kl<1)continue;const tk=CORE.teklif(o.k,km(o.k),false,a.id);if(!tk.a||tk.a.id!==a.id||tk.adet<1||CORE.stokFor(o.k)<Math.min(a.kap,kl))continue;if(!en||km(o.k)<km(en.k))en=o}
   if(en){CORE.gonder(en.k,en.n,km(en.k),false,a.id,true);continue}
   if(s.depo>=a.kap*.8){const c=CORE.sehirListe().filter(x=>x.acik&&!s.siparisler.some(o=>o.k===x.k)).sort((x,y)=>x.km-y.km)[0];if(c)CORE.gonder(c.k,c.n,c.km,false,a.id,true)}}};
 window.gunluk=()=>{const s=S(),d=Z.d;
  if(CORE.donemAtla()){LOG.push(`gün ${d}: ${A.donemler[s.donem].ad} (kasa ₺${Math.round(s.kasa/1e6*10)/10}M, ciro ₺${Math.round(s.ciro/1e6)}M, itibar ${Math.round(s.itibar??50)})`)}
  const dn=s.donem||0;if(dn>=1&&(s.vardiyaN||1)<2&&s.kasa>1.5e6)CORE.vardiyaAyar(2);if(dn>=2&&(s.vardiyaN||1)<3&&s.kasa>4e6)CORE.vardiyaAyar(3);
  const hat=[['suntaKur','suntaHat',A.sunta.fiyat],['mobilyaKur','mobHat',A.mobilya.fiyat],['gidaKur','gidaHat',A.gida.fiyat],['tekstilKur','tekHat',A.tekstil.fiyat],['kimyaKur','kimHat',A.kimya.fiyat],['yapiKur','yapiHat',A.yapi.fiyat],['metalKur','metHat',A.metal.fiyat]];
  for(const [f,k,fy] of hat)if(!s[k]&&s.kasa>fy*1.4+2e6&&CORE[f]()){LOG.push(`gün ${d}: ${k} kuruldu`)}
  if(s.metHat&&(s.sac||0)+(s.sacYol||[]).reduce((a,x)=>a+x.ton,0)<40&&s.kasa>3e6)CORE.sacAl();
  {const L=A.bantSv[s.bantSv||1];if(L&&s.kasa>L.fiyat*1.5+1e6&&CORE.bantYukselt())LOG.push(`gün ${d}: bant seviye ${s.bantSv}`)}
  if(s.depo>=A.depoKap*.7&&s.kasa>3e6&&CORE.depoBuyut())LOG.push(`gün ${d}: depo ${s.depoSv}`);
  const n=s.araclar.filter(a=>!a.kiralik).length;if(n<filoMax()&&s.kasa>1.2e6){const dk=s.gidaHat&&!s.araclar.some(a=>a.dorse==='frigo')?'frigo':s.metHat&&!s.araclar.some(a=>a.dorse==='acik')?'acik':(s.mobHat||s.tekHat)&&!s.araclar.some(a=>a.dorse==='kapali')?'kapali':n%3===2?'kapali':'tente';if(CORE.aracAl('std',dk))LOG.push(`gün ${d}: tır ${n+1} (${dk})`)}
  if(!s.gidaHat&&dn>=2&&!s.araclar.some(a=>a.dorse==='frigo')&&s.kasa>1e6)CORE.aracAl('std','frigo');
  if(d>60&&(s.donusSayisi||0)<5)s.donusSayisi=5; // dönüş yükü taşıyan oyuncuyu taklit (frigo kilidi)
  if(s.kasa>2e6&&(!s.ikramiyeGun||d-s.ikramiyeGun>=30))CORE.ikramiye();
  if(d%30===0)LOG.push(`gün ${d}: kasa ₺${Math.round(s.kasa/1e5)/10}M · ciro ₺${Math.round(s.ciro/1e6)}M · itibar ${Math.round(s.itibar??50)} · palet ${s.paletTeslim||0} · tır ${s.araclar.length} · kredi ${(s.banka&&s.banka.krediler||[]).length}`)};
 window.adv=dk=>{for(let i=0;i<dk;i+=5){Z.m+=5;if(Z.m>=1440){Z.m-=1440;Z.d++;CORE.yeniGun();gunluk()}CORE.tick();if(++window.TK%6===0)bot()}};window.TK=0;CORE.tick()});
for(let g=0;g<GUN;g+=10){await p.evaluate(()=>window.adv(10*1440))}
const r=await p.evaluate(()=>({log:LOG,son:{kasa:Math.round(CORE.S().kasa),ciro:Math.round(CORE.S().ciro),itibar:CORE.S().itibar,donem:CORE.S().donem}}));
console.log(r.log.join('\n'));console.log(JSON.stringify(r.son));console.log('hatalar',errs.slice(0,5));await b.close()})();
