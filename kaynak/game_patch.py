import re
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/v01.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:80],c);s=s.replace(a,b)
# 1) çekirdek değiştir
i=s.index('<style>\n#notBtn');j=s.index('return api})();\n</script>')+len('return api})();\n</script>')
s=s[:i]+open(d+'core2.html',encoding='utf-8').read()+s[j:]
R('<title>Lojistik oyunu · v0.1</title>','<title>Lojistik oyunu · v0.2</title>')
# 2) fiyatlar (palet başına, gerçeğe yakın)
R("const PROD=[['Kereste',520],['Sunta',410],['Mobilya',1450]];","const PROD=[['Kereste',6500],['Sunta',5200],['Mobilya',18000]];")
R('let last=performance.now(),gmin=8*60,dayN=1;','let last=performance.now(),gmin=8*60,dayN=1;CORE.zamanBagla(()=>({m:gmin,d:dayN}),(m,d)=>{gmin=m;dayN=d});')
# 3) saat + çekirdek + seferler, tesis açıkken harita çizilmez
R("gmin+=dt*CORE.HIZ*CORE.carpan;if(gmin>=1440){gmin-=1440;dayN++;CORE.yeniGun()}$('#clock').textContent=",
  "if(CORE.hazir){gmin+=dt*CORE.HIZ*CORE.carpan;if(gmin>=1440){gmin-=1440;dayN++;CORE.yeniGun()}CORE.tick();syncTrips()}if(tesisGizli()){requestAnimationFrame(frame);return}$('#clock').textContent=")
# 4) gönder
R("if(a==='send'&&sel){const r=route(HOME.k,sel.k);const km=Math.round(r.L*11.1*1.22);if(!CORE.gonderebilir(km))return;const v=addTruck('us',r.seq,{loop:false,oneway:true,sp:3});if(v){v.sefer=CORE.yolaCikti(sel.n,km);toast(`Kamyon yola çıktı: Tekirdağ → ${sel.n} · mazot −₺${fmt(v.sefer.mazot)}`);updRoad()}}",
  "if(a==='send'&&sel){const r=route(HOME.k,sel.k);const km=Math.round(r.L*11.1*1.22);if(CORE.gonder(sel.k,sel.n,km)){syncTrips();showCity(sel)}}\n if(a==='tesis'){goScr('tesis')}\n if(a==='tomruk'){if(CORE.tomrukSiparis()){showCity(sel);gmEv('tomruk')}}")
# 5) kontrollü araçlar normal hareketten muaf
R("for(const v of vehicles){if(v.done)continue;","for(const v of vehicles){if(v.done||v.ctl)continue;")
# 6) şehir kartı: sipariş kutusu, gerçek teklif, tesis kartı
R("${c===HOME?'':`<h3>Sefer önizlemesi · Tekirdağ'dan</h3>","${c===HOME?homeHTML():`${ordHTML(c)}<h3>Sefer önizlemesi · Tekirdağ'dan</h3>")
R("<dt>Mazot</dt><dd class=\"dn\">−₺${fmt(CORE.mazot(km))}</dd><dt>Teslimde gelir</dt><dd class=\"up\">+₺${fmt(CORE.gelir(km))}</dd><dt>Kâr</dt><dd><b>₺${fmt(CORE.gelir(km)-CORE.mazot(km))}</b></dd>",
  "${tekHTML(c,km)}")
R("""${c===HOME?'<button class="go" data-a="zoom">Tesise yakınlaş</button><a class="go sec" href="https://claude.ai/artifact/7hVdc8CUKHV8onEC18eEqx" target="_blank" rel="noopener">Tesis deneme sahnesini aç</a>':`<button class="go" data-a="send">Kamyon gönder</button><button class="go sec" data-a="zoom">Şehre yakınlaş</button>`}""",
  """${c===HOME?'<button class="go" data-a="tesis">Tesise gir</button><button class="go sec" data-a="tomruk">Tomruk sipariş et · 12 ton · ₺30.000</button>':`<button class="go" data-a="send">Kamyon gönder</button><button class="go sec" data-a="zoom">Şehre yakınlaş</button>`}""")
R("function showHQ(){showCity(HOME)}","""function showHQ(){showCity(HOME)}
function ordHTML(c){if(!CORE.hazir)return'';const o=CORE.siparis(c.k);return o?`<div class="ord"><b>Sipariş · ${o.adet} palet kereste</b><span>₺${fmt(o.fiyat)} / palet · son teslim ${CORE.sure(Math.max(0,o.son-CORE.T()))} içinde</span></div>`:'<p class="hint">Şu an sipariş yok. Kamyon gönderirsen pazar fiyatından satılır.</p>'}
function tekHTML(c,km){if(!CORE.hazir)return'';const tk=CORE.teklif(c.k,km);return`<dt>Yük</dt><dd>${tk.adet} palet${tk.a?` · ${tk.a.ad}`:' · araç yok'}</dd><dt>Fiyat</dt><dd>₺${fmt(tk.fiyat)} / palet${tk.o?' · sipariş':' · pazar'}</dd><dt>Teslimde gelir</dt><dd class="up">+₺${fmt(tk.gelir)}</dd><dt>Mazot (gidiş-dönüş)</dt><dd class="dn">−₺${fmt(tk.mazot)}</dd><dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot)}</b></dd>`}
function homeHTML(){if(!CORE.hazir)return'';const S=CORE.S(),D=CORE.durum();return`<h3>Tesis durumu</h3><dl><dt>Bant</dt><dd>${D.bant}</dd><dt>Tomruk</dt><dd>${fmt(Math.floor(S.tomruk))} ton${D.tomrukYolda!==null?` · tır geliyor (${CORE.sure(D.tomrukYolda)})`:''}</dd><dt>Depo</dt><dd>${S.depo} / ${CORE.AYAR.depoKap} palet kereste</dd><dt>Araçlar</dt><dd>${S.araclar.length-S.yolda.length} hazır · ${S.yolda.length} yolda</dd></dl>`}
const YOLT={};
function syncTrips(){if(!CORE.hazir)return;const S=CORE.S(),t=CORE.T(),ids=new Set();
 for(const y of S.yolda){ids.add(String(y.id));let v=YOLT[y.id];
  if(!v){const r=route(HOME.k,y.k);v=addTruck('us',r.seq,{loop:false,oneway:true,sp:0});if(!v)continue;v.ctl=true;YOLT[y.id]=v;updRoad()}
  const e=Math.max(0,(t-y.t0)/y.dur),L=v.cum[v.cum.length-1];if(e<1){v.dir=1;v.d=L*e}else{v.dir=-1;v.d=L*Math.max(0,2-e)}
  const[x,z,a]=at(v,v.d);const ang=v.dir>0?a:a+Math.PI;v.g.position.set(x+Math.cos(ang)*.16,RY,z-Math.sin(ang)*.16);v.g.rotation.y=ang}
 for(const id of Object.keys(YOLT))if(!ids.has(id)){const v=YOLT[id];v.done=true;SC.remove(v.g);delete YOLT[id];updRoad()}}
/* --- tesis: aynı oyunun içinde açılır --- */
let tesisAcik=false,tesisYuklu=false;
function tesisGizli(){return tesisAcik&&tesisYuklu&&$('#tesisW').classList.contains('on')}
function oyunTesis(){if(tesisAcik)return;try{closePop()}catch(e){}card.hidden=true;tesisAcik=true;CORE.tesisAcik=true;document.body.classList.add('tesis');flyTo([HOME.x,HOME.z],2);
 setTimeout(()=>{const w=$('#tesisW');w.hidden=false;void w.offsetWidth;w.classList.add('on');let f=$('#tesisF');
  if(!f){f=document.createElement('iframe');f.id='tesisF';f.title='Tesis';f.src='tesis.html';f.onload=()=>{tesisYuklu=true;$('#tesisL').hidden=true};w.appendChild(f)}
  else{try{f.contentWindow.tesisOlay('goster')}catch(e){}}},RM?0:700)}
function haritaDon(){const w=$('#tesisW');w.classList.remove('on');tesisAcik=false;CORE.tesisAcik=false;document.body.classList.remove('tesis');setTimeout(()=>{if(!tesisAcik)w.hidden=true},380);document.querySelectorAll('#rail button').forEach(b=>b.classList.toggle('on',b.dataset.s==='harita'));cur='harita';flyTo([HOME.x,HOME.z],1);gmEv('harita')}
function kartYenile(){if(card.hidden||!sel||mode==='w')return;const y=card.scrollTop,op=card.querySelector('details.pz')?.open;showCity(sel);if(op)card.querySelector('details.pz').open=true;card.scrollTop=y}
window.oyunEkran=k=>{if(k==='harita')haritaDon()};""")
# 7) şehir yazıları: sipariş
R("const show=lvl===0?(open?(c.sz>=2||c===HOME):c.sz>=3):true;","const o=open&&CORE.hazir?CORE.siparis(c.k):null;const show=o||(lvl===0?(open?(c.sz>=2||c===HOME):c.sz>=3):true);")
R("const html=!open?`${c.n}<small>kilitli</small>`:c===HOME?`${c.n}<small>Merkez tesis</small>`:","const html=!open?`${c.n}<small>kilitli</small>`:o?`${c.n}<small class=\"o\">Sipariş · ${o.adet} palet</small>`:c===HOME?`${c.n}<small>Merkez tesis</small>`:")
R("const cls='lbl'+(open?'':' lock')+(c===HOME?' hq':'');","const cls='lbl'+(open?'':' lock')+(c===HOME?' hq':'')+(o?' ord':'');")
R("place(c.el,c.x,LAND+c.sz*.55+3.2,c.z,c===HOME?5:c===sel?4:open?2:1)","place(c.el,c.x,LAND+c.sz*.55+3.2,c.z,c===HOME?5:c===sel?4:o?3:open?2:1)")
# 8) Filo: gerçek araç listesi
i=s.index("filo:['Filo','Araçlar ve seferler',()=>T('Kamyon 1 · kiralık'");j=s.index("tankTile()+filoBuy()],",i)
s=s[:i]+"filo:['Filo','Araçlar ve seferler',()=>CORE.filoHTML()+\n  "+s[j:]
R("const FL={own:CORE.S().alinan||0,sun:false,ev:CORE.S().ev||0,tank:6200}","const FL={own:0,sun:false,ev:0,tank:6200};CORE.on.basla=()=>{};")
# 9) tesis rail -> oyun içi tesis
R("function goScr(k){closePop();cur=k;","function goScr(k){closePop();if(k==='tesis'){oyunTesis();return}if(tesisAcik&&k!=='tesis'){const w=$('#tesisW');w.classList.remove('on');w.hidden=true;tesisAcik=false;CORE.tesisAcik=false;document.body.classList.remove('tesis')}cur=k;")
# 10) genel müdür adımları
i=s.index("const GM=[");j=s.index("last:1}];",i)+len("last:1}];")
s=s[:i]+"""const GM=[
  {t:()=>`Hoş geldin! Ben genel müdürün. <b>${CORE.S().sirket}</b> bugün işe başlıyor. Önce tesisimize bakalım: soldaki <b>Tesis</b>e dokun.`,hl:()=>q('#rail [data-s=tesis]'),done:'scr:tesis'},
  {t:'Burası kiralık tesisimiz. Bant 1 sabah 08:00 ile 16:00 arası çalışır, vardiyada 10 palet kereste üretir. Her palet 1,6 ton tomruk harcar. Ekranı parmağınla kaydırarak gezebilirsin.',ok:'Anladım'},
  {t:'Şimdi müşteri bulalım. Sol üstteki <b>← Harita</b> ile haritaya dön.',done:'harita'},
  {t:'Bursa\\'dan sipariş var. Siparişi olan şehirlerin üstünde kırmızı <b>Sipariş</b> yazar. <b>Bursa</b>\\'ya dokun.',show:()=>{if(tesisAcik)haritaDon();setTimeout(()=>flyTo([C.bur.x,C.bur.z],1),400)},done:'city:bur'},
  {t:'Kartta sipariş, yük, gelir, mazot ve kârı görüyorsun. Kamyonumuz Trakya Nakliyat\\'tan şoförüyle kiralık. <b>Kamyon gönder</b>e bas.',hl:sendBtn,show:()=>{const b=sendBtn();if(b)b.scrollIntoView({block:'nearest',behavior:'smooth'})},done:'send'},
  {t:'Kamyon yolda. Bu arada tomruk azalıyor; tomruk biterse bant durur. Tekirdağ\\'a dokun ve <b>Tomruk sipariş et</b>e bas.',show:()=>{flyTo([HOME.x,HOME.z],1);showCity(HOME)},done:'tomruk'},
  {t:'Tomruk tırı yaklaşık 4 oyun saatinde (gerçekte 10 dakika) gelir. Kamyon teslim edince para kasaya girer, sonra boş döner. Beklemek istemezsen <b>✎ Not al</b> panelindeki test hızı zamanı hızlandırır.',done:'deliver'},
  {t:'Teslim edildi, para kasada! Ay sonunda maaş, kira ve faturalar ödenir. Ne kadar tuttuğunu görmek için üstteki <b>Kasa</b>ya dokun.',hl:()=>q('#top [data-p=kasa]'),done:'pop:kasa'},
  {t:'İlk satışın tamam. Döngü bu: tomruk al, kereste üret, siparişleri taşı, ay sonunu öde. Yeni sipariş gelince haber veririm. Bana her zaman soldaki yuvarlak düğmeden ulaşabilirsin.',ok:'Teşekkürler',last:1}];"""+s[j:]
R("q('#gmT').innerHTML=st.t;","q('#gmT').innerHTML=typeof st.t==='function'?st.t():st.t;")
R("function gmNext(){gi++;gmMin=false;if(gi>=GM.length)gi=GM.length;gmShow()}","function gmNext(){gi++;if(GM[gi]&&GM[gi].done==='harita'&&!tesisAcik)gi++;gmMin=false;if(gi>=GM.length)gi=GM.length;if(CORE.hazir){CORE.S().gi=gi;CORE.kaydet()}gmShow()}")
R("setInterval(()=>{if(GM[gi]&&GM[gi].done==='deliver'&&vehicles.some(v=>v.owner==='us'&&v.oneway&&v.done)){gmEv('deliver')}},500);",
  "CORE.on.teslim=()=>gmEv('deliver');CORE.on.sefer=()=>{updRoad()};")
R("setTimeout(()=>gmStart(0),1200);","const gmBasla=()=>{const S=CORE.S();gmStart(S&&S.gi!=null?S.gi:0)};if(CORE.hazir)setTimeout(gmBasla,1200);else CORE.on.basla=()=>{sehirListe();setTimeout(gmBasla,600)};")
R("window.__t={city:k=>{showCity(C[k])}};","window.__t={city:k=>{showCity(C[k])},C,kamyonEkran:()=>{for(const id in YOLT){_tv.copy(YOLT[id].g.position).project(camera);return[(_tv.x+1)/2*W(),(1-_tv.y)/2*H()]}return null},get gi(){return gi},syncTrips,oyunTesis,haritaDon};")
# 11) şehir listesi çekirdeğe
R("setEra(0);updRoad();","function sehirListe(){CORE.sehirler(CITIES.filter(c=>c!==HOME).map(c=>({k:c.k,n:c.n,km:Math.round(route(HOME.k,c.k).L*11.1*1.22),fiyat:c.dem[0].price,acik:c.era<=era})))}\nsetEra(0);updRoad();sehirListe();")
R("const _era=setEra;setEra=function(e){const p=era;_era(e);","const _era=setEra;setEra=function(e){const p=era;_era(e);try{sehirListe()}catch(x){}")
R("setTimeout(function nx(){notify(NQ[nqi++%NQ.length]);setTimeout(nx,16000)},25000);","/* v0.2: deneme bildirimleri kapatıldı, artık oyundaki gerçek olaylar bildiriliyor */")
R("if(tesisGizli()){requestAnimationFrame(frame);return}$('#clock').textContent=`Gün ${dayN} · ${String(Math.floor(gmin/60)).padStart(2,'0')}:${String(Math.floor(gmin%60)).padStart(2,'0')}`;","$('#clock').textContent=`Gün ${dayN} · ${String(Math.floor(gmin/60)).padStart(2,'0')}:${String(Math.floor(gmin%60)).padStart(2,'0')}`;if(tesisGizli()){requestAnimationFrame(frame);return}")
# 12) tesis kabı ve stiller
R('<div id="toast"></div>','<div id="toast"></div>\n<div id="tesisW" hidden><div id="tesisL">Tesis hazırlanıyor…</div></div>')
s=s.replace("</style>","""#tesisW{position:fixed;inset:0;z-index:32;background:#eef1f3;opacity:0;transition:opacity .35s}#tesisW.on{opacity:1}#tesisW iframe{position:absolute;inset:0;width:100%;height:100%;border:0;display:block}
#tesisL{position:absolute;inset:0;display:grid;place-items:center;color:#6b737b;font-size:15px}
#toast{z-index:70}\nhtml body.tesis #notBtn{top:auto;bottom:max(64px,calc(env(safe-area-inset-bottom) + 58px));right:max(10px,env(safe-area-inset-right))}body.tesis #nots{display:none}\n@media (max-width:640px) and (orientation:portrait){#card{left:calc(var(--rail) + 16px)!important;top:118px!important;bottom:auto!important;max-height:calc(100% - 118px - 290px)!important}html body #notBtn{top:auto;bottom:max(44px,calc(env(safe-area-inset-bottom) + 40px));right:10px}}
.ord{border:1.5px solid #e3141b;background:#fff1f1;border-radius:10px;padding:8px 10px;margin:8px 0}.ord b{display:block;color:#e3141b}.ord span{font-size:12px;color:#555}
.lbl.ord{border-color:#e3141b!important}.lbl.ord small.o{color:#e3141b!important;font-weight:700}
</style>""",1)

R("${open?`<h3>Bu şehir her hafta ne almak istiyor?</h3>","${open?`<details class=\"pz\"><summary>Haftalık talep ve pazar payı</summary><h3>Bu şehir her hafta ne almak istiyor?</h3>")
R("Lacivert Nakliyat %${c.share[2]}</span></div>\n ${c===HOME?homeHTML()","Lacivert Nakliyat %${c.share[2]}</span></div></details>\n ${c===HOME?homeHTML()")
R("CORE.on.teslim=()=>gmEv('deliver');CORE.on.sefer=()=>{updRoad()};","CORE.on.teslim=()=>{gmEv('deliver');kartYenile()};CORE.on.sefer=()=>{updRoad();kartYenile()};['donus','siparis','tomruk','bant','tomrukSiparis'].forEach(e=>CORE.on[e]=kartYenile);const git=k=>()=>{if(tesisAcik)haritaDon();setTimeout(()=>{flyTo([C[k].x,C[k].z],1);showCity(C[k])},300)};CORE.on.siparis=o=>{kartYenile();if(o)notify({t:'Yeni sipariş: '+o.n,s:`${o.adet} palet kereste · ₺${fmt(o.fiyat)} / palet`,go:git(o.k)})};CORE.on.teslim=y=>{gmEv('deliver');kartYenile();notify({t:y.n+' teslim edildi',s:`${y.adet} palet · +₺${fmt(y.gelir)} kasaya girdi`,go:()=>showPop('kasa',q('#top [data-p=kasa]'))})};CORE.on.tomruk=o=>{kartYenile();notify({t:'Tomruk geldi',s:`+${o.ton} ton · hammadde sahasında`,go:()=>goScr('tesis')})};CORE.on.bant=b=>{kartYenile();if(b==='tomruk'||b==='dolu')notify({t:'Bant 1 durdu',s:b==='tomruk'?'Tomruk bitti · tomruk sipariş et':'Depo dolu · kereste sat',u:1,go:git('tek')})};")
s=s.replace("</style>","#card details.pz{margin:6px 0 2px}#card details.pz summary{cursor:pointer;font-size:12px;color:var(--mut);padding:4px 0}\n</style>",1)

open(d+'oyun/index.html','w',encoding='utf-8').write(s)
for i,x in enumerate(re.findall(r'<script>(.*?)</script>',s,re.S)):open(d+f'g{i}.js','w').write(x)
print('ok')
