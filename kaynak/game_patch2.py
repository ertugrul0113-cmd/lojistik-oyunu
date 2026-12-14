import re
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# --- renkler: kırmızı sadece bizim ---
R("addTruck('us',['tek','ist'],{d:4});addTruck('us',['tek','ist','bur'],{d:20});addTruck('us',['tek','izm'],{d:8});",
  "addTruck('a',['tek','ist'],{d:4});addTruck('b',['tek','ist','bur'],{d:20});addTruck('b',['tek','izm'],{d:8});")
R("function ship(){const g=new THREE.Group();bx(.6,.3,3,REDM,","function ship(c=REDM){const g=new THREE.Group();bx(.6,.3,3,c,")
R("const shipV={g:ship(),","const shipV={g:ship(RBcab),")
R("const fly={g:plane(REDM,WHITE),","const fly={g:plane(WHITE,RBcab),")
R("bx(.32,.32,.9,REDM,0,.2,0,loco);","bx(.32,.32,.9,RAcab,0,.2,0,loco);")
R("M([0xfafafa,0xe3e5e6,RED,0xc9ced2][i%4])","M([0xfafafa,0xe3e5e6,0x274472,0xc9ced2][i%4])")
R("const sh=ship();sh.scale.setScalar(2.4);WS.add(sh);","const sh=ship(RBcab);sh.scale.setScalar(2.4);WS.add(sh);")
R("const tk=truck(OURcab,OURtr,WHITE);SC.remove(tk);tk.scale.setScalar(1.7);WS.add(tk);","const tk=truck(RAcab,RAtr,RAcab);SC.remove(tk);tk.scale.setScalar(1.7);WS.add(tk);")
R("const pl=plane(REDM,WHITE);pl.scale.setScalar(2.6);WS.add(pl);","const pl=plane(WHITE,RBcab);pl.scale.setScalar(2.6);WS.add(pl);")
# tesisin önündeki park kamyonları = tesiste bekleyen araçlarımız
R("for(const tx of[-1.3,-.06]){const t=truck(OURcab,OURtr,WHITE);hq.add(t);","for(const tx of[-1.3,-.06]){const t=truck(OURcab,OURtr,WHITE);hq.add(t);(window.HQT=window.HQT||[]).push(t);")
# --- hızlar: oyun saatine göre, bizim kamyonla aynı ölçek ---
R("for(const v of vehicles){if(v.done||v.ctl)continue;","const AMB=.047*CORE.carpan;\n for(const v of vehicles){if(v.done||v.ctl)continue;")
R("v.d+=v.dir*v.sp*tm*(slow?.55:1);","v.d+=v.dir*v.sp*tm*AMB*(slow?.55:1);")
R("t.d+=t.dir*t.sp*tm;","t.d+=t.dir*t.sp*tm*AMB;")
R("shipV.d+=shipV.dir*shipV.sp*tm;","shipV.d+=shipV.dir*shipV.sp*tm*AMB*.4;")
R("fly.t=(fly.t+tm*.045)%2;","fly.t=(fly.t+tm*.02*CORE.carpan)%2;")
R("wVeh.forEach(v=>moveAlong(v,tm));{const p=WX.pl;p.t=(p.t+tm*.06)%2;","wVeh.forEach(v=>moveAlong(v,tm*.3*CORE.carpan));{const p=WX.pl;p.t=(p.t+tm*.025*CORE.carpan)%2;")
# --- kamyona dokununca kart ---
R("const h=ray.intersectObjects(hits,false)[0];if(!h){card.hidden=true;sel=null;return}","{const tk=tripAt(e.clientX,e.clientY);if(tk){showTrip(tk);return}}\n const h=ray.intersectObjects(hits,false)[0];if(!h){card.hidden=true;sel=null;card._trip=null;return}")
R("function showCity(c){sel=c;","function showCity(c){sel=c;card._trip=null;")
R("function showFac(f){sel=null;","function showFac(f){sel=null;card._trip=null;")
R("function showCountry(c){selC=c;sel=null;card._f=null;","function showCountry(c){selC=c;sel=null;card._f=null;card._trip=null;")
R("if(b.classList.contains('x')){card.hidden=true;sel=null;","if(b.classList.contains('x')){card.hidden=true;sel=null;card._trip=null;takip=null;")
R("\n if(a==='tesis'){goScr('tesis')}","\n if(a==='tesis'){goScr('tesis')}\n if(a==='takip'&&card._trip){takip=takip===card._trip?null:card._trip;showTrip(card._trip,true)}\n if(a==='aktar'){if(CORE.aktar())gmEv('aktarim');showCity(sel)}\n if(a==='oto'){CORE.otoBesle(!CORE.S().otoBesle);showCity(sel)}")
R("const YOLT={};","""const YOLT={};let takip=null,tripT=0;const _tv=new THREE.Vector3();
function tripAt(x,y,rd=34){let best=null,bd=rd;for(const id in YOLT){_tv.copy(YOLT[id].g.position).project(camera);if(_tv.z>1)continue;const sx=(_tv.x+1)/2*W(),sy=(1-_tv.y)/2*H(),dd=Math.hypot(sx-x,sy-y);if(dd<bd){bd=dd;best=id}}return best}
function soforDurum(dk){const f=dk%315;return dk<20?'Dinlenmiş · yeni yola çıktı':f>=270||(dk>=270&&f<25)?'Sürüşte · az önce 45 dk zorunlu mola verdi':`Sürüşte · zorunlu molaya ${CORE.sure(270-f)}`}
function showTrip(id,yenile){const b=CORE.seferBilgi(id);if(!b){card.hidden=true;card._trip=null;return}sel=null;card._f=null;card._trip=id;const{y,a}=b;
 const govde=`<div class="ord"><b>${b.gid?`Tekirdağ → ${y.n}`:`${y.n} → Tekirdağ · dönüş`}</b><span>${b.gid?'Varışa':'Tesise varışa'} ${CORE.sure(b.kalan)} · ${fmt(b.kalanKm)} km kaldı</span></div>
 <h3>Sefer</h3><dl><dt>Durum</dt><dd>${b.gid?'Yüklü, müşteriye gidiyor':'Teslim etti, boş dönüyor'}</dd><dt>Mesafe</dt><dd>${fmt(y.km)} km tek yön</dd><dt>Kalan yol</dt><dd>${fmt(b.kalanKm)} km</dd><dt>Kalan süre</dt><dd>${CORE.sure(b.kalan)}</dd><dt>Yük</dt><dd>${b.gid?`${y.adet} palet kereste`:'Boş'}</dd><dt>${b.gid?'Teslimde gelir':'Kasaya giren'}</dt><dd class="up">+₺${fmt(y.gelir)}</dd><dt>Satış</dt><dd>${y.sip?'Sipariş · ₺'+fmt(y.fiyat)+' / palet':'Pazar · ₺'+fmt(y.fiyat)+' / palet'}</dd><dt>Mazot</dt><dd class="dn">−₺${fmt(y.mazot)} (ödendi)</dd></dl>
 <h3>Şoför</h3><dl><dt>Ad</dt><dd>${a.sofor||'—'}</dd><dt>Durum</dt><dd>${soforDurum(b.surus)}</dd><dt>Direksiyonda</dt><dd>${CORE.sure(b.surus)}<small style="display:block;color:var(--mut);font-size:11px">gerçek hayattaki süre · 4,5 saatte bir 45 dk mola</small></dd></dl>
 <h3>Araç</h3><dl><dt>Tür</dt><dd>Kamyon · ${a.kap} palet</dd><dt>Yakıt</dt><dd>%${b.yakit} · depo ${a.depoL||300} L</dd><dt>Durum</dt><dd>Sağlam · arıza yok</dd></dl>
`;const tb=card.querySelector('.tb');if(yenile&&tb){tb.innerHTML=govde;const bt=card.querySelector('[data-a=takip]');if(bt)bt.textContent=takip===id?'Takibi bırak':'Kamyonu takip et';return}
 card.innerHTML=`<div class="hd"><div><small>${a.firma?a.firma+' · kiralık, şoförlü':'Kendi aracımız'}</small><b>${a.ad}</b></div><button class="x" aria-label="Kapat">×</button></div><div class="tb">${govde}</div><button class="go" data-a="takip">${takip===id?'Takibi bırak':'Kamyonu takip et'}</button>`;card.hidden=false;card.scrollTop=0}""")
R("for(const id of Object.keys(YOLT))if(!ids.has(id)){const v=YOLT[id];v.done=true;SC.remove(v.g);delete YOLT[id];updRoad()}}",
  """for(const id of Object.keys(YOLT))if(!ids.has(id)){const v=YOLT[id];v.done=true;SC.remove(v.g);delete YOLT[id];updRoad();if(takip===id)takip=null;if(String(card._trip)===id){card.hidden=true;card._trip=null}}
 if(window.HQT){const bos=S.araclar.length-S.yolda.filter(y=>t>=y.t0).length;HQT.forEach((q,i)=>q.visible=i<bos)}
 if(takip&&YOLT[takip]&&!anim){const p=YOLT[takip].g.position,k=.08,dx=(p.x-controls.target.x)*k,dz=(p.z-controls.target.z)*k;controls.target.x+=dx;controls.target.z+=dz;camera.position.x+=dx;camera.position.z+=dz}
 const nw=performance.now();if(card._trip&&!card.hidden&&nw-tripT>1000){tripT=nw;showTrip(card._trip,true)}}""")
R("controls.addEventListener('start',()=>{anim=null});","controls.addEventListener('start',()=>{anim=null;try{takip=null}catch(e){}});")
# --- Tekirdağ kartı: besleme ---
R("<dt>Tomruk</dt><dd>${fmt(Math.floor(S.tomruk))} ton${D.tomrukYolda!==null?` · tır geliyor (${CORE.sure(D.tomrukYolda)})`:''}</dd>",
  "<dt>Dış saha</dt><dd>${fmt(Math.floor(S.tomruk))} ton tomruk${D.tomrukYolda!==null?` · tır geliyor (${CORE.sure(D.tomrukYolda)})`:''}</dd><dt>Besleme alanı</dt><dd>${(Math.floor(S.besleme*10)/10).toLocaleString('tr-TR')} / ${CORE.AYAR.beslemeKap} ton${D.aktarim!==null?` · yükleyici taşıyor (${CORE.sure(D.aktarim)})`:''}</dd>")
R("""'<button class="go" data-a="tesis">Tesise gir</button><button class="go sec" data-a="tomruk">Tomruk sipariş et · 12 ton · ₺30.000</button>'""",
  """`<button class="go" data-a="tesis">Tesise gir</button><button class="go sec" data-a="aktar">Banda tomruk aktar</button><button class="go sec" data-a="oto">Otomatik besleme: ${CORE.hazir&&CORE.S().otoBesle?'açık':'kapalı'}</button><button class="go sec" data-a="tomruk">Tomruk sipariş et · 12 ton · ₺30.000</button>`""")
# olaylar
R("CORE.on.bant=b=>{kartYenile();if(b==='tomruk'||b==='dolu')notify({t:'Bant 1 durdu',s:b==='tomruk'?'Tomruk bitti · tomruk sipariş et':'Depo dolu · kereste sat',u:1,go:git('tek')})};",
  "CORE.on.bant=b=>{kartYenile();if(b==='tomruk'||b==='dolu'||(b==='besleme'&&!CORE.S().aktarim))notify({t:'Bant 1 durdu',s:b==='tomruk'?'Tomruk bitti · tomruk sipariş et':b==='dolu'?'Depo dolu · kereste sat':'Besleme alanı boş · banda tomruk aktar',u:1,go:b==='besleme'?()=>goScr('tesis'):git('tek')})};CORE.on.aktarim=()=>{kartYenile();gmEv('aktarim')};CORE.on.besleme=kartYenile;")
# genel müdür: besleme adımı
R("Ekranı parmağınla kaydırarak gezebilirsin.',ok:'Anladım'},",
  "Ekranı parmağınla kaydırarak gezebilirsin.',ok:'Anladım'},\n  {t:'Bant tomruğu binanın içindeki <b>besleme alanından</b> çeker. Dış sahadaki tomruğu oraya sarı yükleyici taşır. Soldaki listeden <b>Hammadde sahası</b>na dokun ve <b>Banda tomruk aktar</b>a bas. İstersen otomatik beslemeyi de açabilirsin.',done:'aktarim'},")
R("for(const y of S.yolda){ids.add(String(y.id));let v=YOLT[y.id];","for(const y of S.yolda){ids.add(String(y.id));if(t<y.t0)continue;let v=YOLT[y.id];")
R("if(CORE.gonder(sel.k,sel.n,km)){syncTrips();showCity(sel)}","if(CORE.gonder(sel.k,sel.n,km)){syncTrips();showCity(sel);notify({t:'Kamyon tesiste yükleniyor',s:sel.n+' seferi · yükleme bitince yola çıkar · Filo ekranından izle',go:()=>goScr('filo')})}")
s=s.replace("CORE.on.besleme=kartYenile;","CORE.on.besleme=kartYenile;CORE.on.tomrukBosaldi=kartYenile;",1)
s=s.replace("CORE.on.tomruk=o=>{kartYenile();notify({t:'Tomruk geldi',s:`+${o.ton} ton · hammadde sahasında`,","CORE.on.tomruk=o=>{kartYenile();notify({t:'Tomruk tırı tesise geldi',s:`${o.ton} ton · kantarda, sonra boşaltılacak`,",1)

R("CITIES.forEach(c=>{const e=document.createElement('div');e.className='lbl';LBL.appendChild(e);c.el=e});",
  "CITIES.forEach(c=>{const e=document.createElement('div');e.className='lbl';e.style.pointerEvents='auto';e.style.cursor='pointer';e.addEventListener('click',ev=>{ev.stopPropagation();if(mode!=='w')showCity(c)});LBL.appendChild(e);c.el=e});")
R("son teslim ${CORE.sure(Math.max(0,o.son-CORE.T()))} içinde</span></div>","son teslim: <b style=\"display:inline;color:inherit\">${CORE.gercek(o.son-CORE.T())}</b> içinde (gerçek saat)</span></div>")
R("`${c.n}<small class=\"o\">Sipariş · ${o.adet} palet</small>`","`${c.n}<small class=\"o\">Sipariş · ${o.adet} palet · ${CORE.gercek(o.son-CORE.T())}</small>`")
R('<button class="go" data-a="send">Kamyon gönder</button>','${gonderBtn(km)}')
R("function tekHTML(c,km){","function gonderBtn(km){if(!CORE.hazir)return'<button class=\"go\" data-a=\"send\">Kamyon gönder</button>';const S=CORE.S(),bos=S.araclar.find(a=>!S.yolda.some(y=>y.arac===a.id));if(!bos){const a=S.araclar[0];return`<button class=\"go\" data-a=\"send\" disabled>Kamyon gönder</button><p class=\"hint\" style=\"color:var(--a)\">Gönderemezsin: araç meşgul · ${CORE.aracDurum(a).t.replace(/^\\d\\/3 /,'')}</p>`}if(S.depo<1)return`<button class=\"go\" data-a=\"send\" disabled>Kamyon gönder</button><p class=\"hint\" style=\"color:var(--a)\">Gönderemezsin: depoda kereste yok. Bant üretince gönderebilirsin.</p>`;return'<button class=\"go\" data-a=\"send\">Kamyon gönder</button>'}\nfunction tekHTML(c,km){")
s=s.replace("</style>","#card .go[disabled]{opacity:.45;cursor:not-allowed}\n</style>",1)


R("""function declutter(){LB.sort((a,b)=>b.pri-a.pri||a.d-b.d);const kept=[];LB.forEach((l,i)=>{const e=l.el;if(!e._w){e._w=e.offsetWidth;e._h=e.offsetHeight}
 const r=[l.x-e._w/2-2,l.y-e._h-2,l.x+e._w/2+2,l.y+2];const hit=kept.some(k=>r[0]<k[2]&&r[2]>k[0]&&r[1]<k[3]&&r[3]>k[1]);e.classList.toggle('dim',hit);e.style.zIndex=hit?1:200-i;if(!hit)kept.push(r)});LB=[]}""",
"""function declutter(){LB.sort((a,b)=>b.pri-a.pri||a.d-b.d);const kept=[];LB.forEach((l,i)=>{const e=l.el;if(!e._w){e._w=e.offsetWidth;e._h=e.offsetHeight}
 let hit=true,dy=0;for(const o of l.pri>=1?[0,-(e._h+4),-(2*e._h+8)]:[0]){const r=[l.x-e._w/2-2,l.y+o-e._h-2,l.x+e._w/2+2,l.y+o+2];if(!kept.some(k=>r[0]<k[2]&&r[2]>k[0]&&r[1]<k[3]&&r[3]>k[1])){hit=false;dy=o;kept.push(r);break}}
 if(dy)e.style.transform=`translate(${l.x}px,${l.y+dy}px) translate(-50%,-100%)`;e.classList.toggle('dim',hit);e.classList.toggle('kay',!!dy);e.style.zIndex=hit?1:200-i});LB=[]}""")
s=s.replace("</style>",".lbl.dim{pointer-events:none!important}.lbl.kay{box-shadow:0 3px 10px rgba(0,0,0,.18)}\n</style>",1)
R("e.addEventListener('click',ev=>{ev.stopPropagation();if(mode!=='w')showCity(c)});","e.addEventListener('click',ev=>{ev.stopPropagation();if(mode==='w')return;const tk=tripAt(ev.clientX,ev.clientY,c===HOME?34:20);if(tk){showTrip(tk);return}showCity(c)});")


R("window.oyunEkran=k=>{if(k==='harita')haritaDon()};","window.oyunEkran=k=>{if(k==='harita')haritaDon();if(k.startsWith('kamyon:')){const id=k.slice(7);haritaDon();setTimeout(()=>{if(!YOLT[id])return;takip=id;const p=YOLT[id].g.position;flyTo([p.x,p.z],1);setTimeout(()=>showTrip(id),RM?0:900)},450)}};")

open(d+'oyun/index.html','w',encoding='utf-8').write(s)
for i,x in enumerate(re.findall(r'<script>(.*?)</script>',s,re.S)):open(d+f'g{i}.js','w').write(x)
print('ok2')
