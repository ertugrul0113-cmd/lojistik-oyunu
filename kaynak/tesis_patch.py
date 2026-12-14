import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'tesis/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("'#top>div'","'#top>*'")
R('<div id="top">\n <div class="where">','<div id="top">\n <button id="geri" hidden aria-label="Haritaya dön">← Harita</button>\n <div class="where">')
s=s.replace('</style>','''#geri{pointer-events:auto;border:0;border-radius:12px;background:#e3141b;color:#fff;font:600 14px/1 inherit;padding:0 14px;min-height:40px;box-shadow:0 4px 14px #0003;cursor:pointer;align-self:stretch}
#card .go{display:block;width:100%;margin-top:8px;border:0;border-radius:10px;background:#e3141b;color:#fff;font:600 14px/1 inherit;padding:11px;cursor:pointer}
</style>''',1)
# bağlantı nesnesi: ilk script başına
R('<script>\n','''<script>
const P=(()=>{try{return parent!==window&&parent.CORE&&parent.CORE.hazir?parent.CORE:null}catch(e){return null}})();
let logQ=0;
''',1)
# tomruk tırı: oyunda sadece tomruk gelince gelir
R("{t:'wait',d:6,start:()=>st.logState='Tomruk tırı yolda'}]);\nLOG.legs[0].start();",
  "{t:'wait',d:6,until:P?()=>{if(logQ>0){logQ--;return true}return false}:null,start:()=>st.logState=P?'Tomruk siparişi bekleniyor':'Tomruk tırı yolda'}]);\nif(P){LOG.i=LOG.legs.length-1;logT.position.set(-170,0,47);LOG.legs[LOG.i].start()}else LOG.legs[0].start();")
# sevkiyat: oyunda sefer olunca yüklenir
R("{t:'wait',until:()=>S.load>=10,tick:dt=>{C.acc=(C.acc||0)+dt;if(C.acc>.8){C.acc=0;S.load++;st.depot=Math.max(0,st.depot-1)}},start:()=>S.state='Tır yükleniyor'},",
  "{t:'wait',until:()=>P?(S.q>0&&S.load>=S.q):S.load>=10,tick:dt=>{if(P&&!S.q)return;if(P)S.state='Tır yükleniyor';C.acc=(C.acc||0)+dt;if(C.acc>.8){C.acc=0;S.load++;st.depot=Math.max(0,st.depot-1)}},start:()=>S.state=P?'Rampada · sefer bekliyor':'Tır yükleniyor'},")
R("end:()=>{st.outDay+=S.load;S.load=0}},","end:()=>{st.outDay+=S.load;S.load=0;S.q=0}},")
R("function buildRamp2(){if(SHIP2||kasa<40000)return;kasa-=40000;","function buildRamp2(){if(SHIP2)return;if(P){if(!P.harca(40000,'Mal çıkışı rampası 2'))return}else{if(kasa<40000)return;kasa-=40000}")
# depo içi: oyunda raflardaki palet sayısı = depodaki palet (1:1)
R("for(const s of slots){if(s!==FOUND&&R()>.86)continue;occ++;","const SLOTS=P?slots.slice().sort((a,b)=>a.l-b.l||b.x-a.x||a.b-b.b||a.z-b.z):slots;\nfor(const s of SLOTS){if(!P&&s!==FOUND&&R()>.86)continue;occ++;")
R("inst(box,upM,ups);inst(box,beamM,bms);inst(box,palM,pls);","inst(box,upM,ups);inst(box,beamM,bms);const palI=inst(box,palM,pls);")
R("DCAP=slots.length;st.depot=occ;","DCAP=slots.length;st.depot=occ;const RAFN=crs.length;if(P)DCAP=P.AYAR.depoKap;\nfunction rafGoster(n){n=Math.max(0,Math.min(RAFN,n));palI.count=n;cartI.count=n}")
# kart: hammadde ve mal girişi kartına tomruk siparişi
R("let sel=-1;\nfunction showCard(i){","let sel=-1;\nfunction tomrukBtn(){return P?`<button class=\"go\" id=\"tSip\">Tomruk sipariş et · ${P.AYAR.tomrukTir} ton · ₺${(P.AYAR.tomrukTir*P.AYAR.tomrukTon).toLocaleString('tr-TR')}</button>`:''}\nfunction showCard(i){")
R("${a?`<a href=\"${a}\" target=\"_blank\" rel=\"noopener\">Depo içi deneme sahnesini aç</a>`:''}`;",
  "${a&&!P?`<a href=\"${a}\" target=\"_blank\" rel=\"noopener\">Depo içi deneme sahnesini aç</a>`:''}${i<=1?tomrukBtn():''}`;const tb=card.querySelector('#tSip');if(tb)tb.onclick=()=>{if(P.tomrukSiparis())showCard(i)};")
# ui: oyundaki gerçek değerler
R("function ui(){const g=x=>document.getElementById(x);\n",
  """function ui(){const g=x=>document.getElementById(x);
 if(P){const S=P.S(),D=P.durum();st.logs=S.tomruk;st.depot=S.depo;st.inDay=S.bugun.gelenTir;st.outDay=S.bugun.giden;rafGoster(S.depo);
  g('f2').textContent=D.bant;$('#kasa').textContent='₺'+Math.round(S.kasa).toLocaleString('tr-TR');
  if(LOG.i===LOG.legs.length-1&&!logQ)st.logState=D.tomrukYolda!==null?`Tomruk tırı yolda · ${P.sure(D.tomrukYolda)}`:'Tomruk siparişi yok';
  try{$('#clock').textContent=parent.document.getElementById('clock').textContent}catch(e){}}
""")
R("$('#clock').textContent=`Gün 12 · ${","if(!P)$('#clock').textContent=`Gün 12 · ${")
# bant: oyunda bant durunca durur
R("const bdt=powerOK()?dt:0;","const bdt=powerOK()&&(!P||P.S().bant==='calisiyor')?dt:0;")
# gizliyken çizme
R("function frame(){const dt=Math.min(clock.getDelta(),.05);","function frame(){const dt=Math.min(clock.getDelta(),.05);if(P&&!gorunur()){requestAnimationFrame(frame);return}")
R("addEventListener('resize',()=>{camera.aspect=W()/H();","""function gorunur(){try{const w=parent.document.getElementById('tesisW');return w&&!w.hidden}catch(e){return true}}
window.tesisOlay=(e,a)=>{if(!P)return;if(e==='tomruk')logQ++;if(e==='sefer'&&a){const S=(S1.q&&SHIP2)?S2:S1;S.q=(S.q||0)+Math.min(10,a.adet)}if(e==='goster'){camera.aspect=W()/H();camera.updateProjectionMatrix();renderer.setSize(W(),H())}};
if(P){const b=$('#geri');b.hidden=false;b.onclick=()=>parent.oyunEkran('harita');const n=$('#note');if(n)n.textContent=P.S().sirket+' · Tekirdağ tesisi';
 const S=P.S();for(const y of S.yolda){const e=(P.T()-y.t0)/y.dur;if(e<.05){S1.q=Math.min(10,y.adet)}}}
addEventListener('resize',()=>{camera.aspect=W()/H();""")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
import re
for i,x in enumerate(re.findall(r'<script>(.*?)</script>',s,re.S)):open(d+f'ts{i}.js','w').write(x)
print('ok')
