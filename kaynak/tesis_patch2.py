import re
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("let logQ=0;","let logQ=0,LOADERG=null;")
R("{// hammadde sahasında yükleyici\n const g=new THREE.Group();","{// hammadde sahasında yükleyici\n const g=new THREE.Group();LOADERG=g;")
R("addLabel(INS,'<b>2</b>Hammadde alanı<small id=\"li2\">","addLabel(INS,'<b>2</b>'+(P?'Besleme alanı':'Hammadde alanı')+'<small id=\"li2\">")
R("const n2=Math.round(Math.min(1,f*1.6)*insLogs.length);","const n2=Math.round((P?Math.min(1,P.S().besleme/P.AYAR.beslemeKap):Math.min(1,f*1.6))*insLogs.length);")
R("stockVis();resT=(resT||0)+1;","""if(P){const S=P.S(),D=P.durum(),bs=(Math.floor(S.besleme*10)/10).toLocaleString('tr-TR');const c2=g('li2');if(c2)c2.textContent=`${bs} / ${P.AYAR.beslemeKap} ton tomruk`;
  g('f1').textContent=`Dış ${Math.round(S.tomruk)} t · besleme ${bs} t`+(D.aktarim!==null?' · taşınıyor':'');}
 stockVis();resT=(resT||0)+1;""")
# kart düğmeleri
R("function tomrukBtn(){return P?","""function besHTML(){if(!P)return'';const S=P.S(),D=P.durum();return`<dl><dt>Besleme alanı</dt><dd>${(Math.floor(S.besleme*10)/10).toLocaleString('tr-TR')} / ${P.AYAR.beslemeKap} ton</dd><dt>Yükleyici</dt><dd>${D.aktarim!==null?'Taşıyor · '+P.sure(D.aktarim):'Sahada bekliyor'}</dd></dl><button class="go" id="tAkt">Banda tomruk aktar</button><button class="go sec" id="tOto">Otomatik besleme: ${S.otoBesle?'açık':'kapalı'}</button>`}
function tomrukBtn(){return P?""")
R("${i<=1?tomrukBtn():''}`;","${i<=1?besHTML()+tomrukBtn():''}`;const ta=card.querySelector('#tAkt');if(ta)ta.onclick=()=>{P.aktar();showCard(i)};const to=card.querySelector('#tOto');if(to)to.onclick=()=>{P.otoBesle(!P.S().otoBesle);showCard(i)};")
s=s.replace("#card .go{","#card .go.sec{background:#fff;color:#e3141b;border:1.5px solid #e3141b}\n#card .go{",1)
# kart açıkken canlı güncelle (dl'yi CARDS[sel] ile yeniliyor; besleme bölümünü de yenile)
R("if(sel>=0&&!card.hidden){const dl=card.querySelector('dl');if(dl)dl.innerHTML=CARDS[sel]()[2]}}",
  "if(sel>=0&&!card.hidden){const dl=card.querySelector('dl');if(dl)dl.innerHTML=CARDS[sel]()[2];if(P&&sel<=1){const dls=card.querySelectorAll('dl');if(dls[1]){const t=document.createElement('div');t.innerHTML=besHTML();dls[1].innerHTML=t.querySelector('dl').innerHTML}}}}")
# yükleyici hareketi
R("sim(dt);uiT+=dt;","sim(dt);yukleyici();uiT+=dt;")
R("function gorunur(){","""const LYOL=[[-49.8,-14],[-46,-4],[-36,-1],[-24.5,-7.2]];
function yukleyici(){if(!P||!LOADERG)return;const a=P.S().aktarim;let x=-49.8,z=-14,h=Math.PI/2;
 if(a){const e=Math.max(0,Math.min(1,(P.T()-a.t0)/a.dur));let u=e<.42?e/.42:e<.58?1:1-(e-.58)/.42;const seg=LYOL.length-1,q=Math.min(seg-1e-6,u*seg),i=Math.floor(q),k=q-i;
  const A=LYOL[i],B=LYOL[i+1];x=A[0]+(B[0]-A[0])*k;z=A[1]+(B[1]-A[1])*k;h=Math.atan2(B[0]-A[0],B[1]-A[1])+(e>=.58?Math.PI:0)}
 LOADERG.position.set(x,0,z);LOADERG.rotation.y=h}
function gorunur(){""")

# sevkiyat tırı = oyundaki sefer: önce yüklenir, yükleme bitince çıkar
R("{t:'wait',until:()=>P?(S.q>0&&S.load>=S.q):S.load>=10,tick:dt=>{if(P&&!S.q)return;if(P)S.state='Tır yükleniyor';C.acc=(C.acc||0)+dt;",
  "{t:'wait',until:()=>P?seferHazir(S):S.load>=10,tick:dt=>{if(P){seferYukle(S);return}C.acc=(C.acc||0)+dt;")
R("end:()=>{st.outDay+=S.load;S.load=0;S.q=0}},","end:()=>{st.outDay+=S.load;S.load=0;S.q=0;S.trip=null}},")
R("window.tesisOlay=(e,a)=>{if(!P)return;if(e==='tomruk')logQ++;if(e==='sefer'&&a){const S=(S1.q&&SHIP2)?S2:S1;S.q=(S.q||0)+Math.min(10,a.adet)}",
  "window.tesisOlay=(e,a)=>{if(!P)return;if(e==='tomruk')logQ++;if(e==='sefer'&&a)SKUYRUK.push(a.id);")
R("const S=P.S();for(const y of S.yolda){const e=(P.T()-y.t0)/y.dur;if(e<.05){S1.q=Math.min(10,y.adet)}}}",
  "const S=P.S();for(const y of S.yolda)if(P.T()<y.t0+3)SKUYRUK.push(y.id);for(const o of S.tomrukYolda)if(o.geldi)logQ++}")
R("const LYOL=","""const SKUYRUK=[];
const tripOf=S=>S.trip?P.S().yolda.find(x=>x.id===S.trip):null;
function seferYukle(S){if(!S.trip){const r=[S1,S2].map(x=>x.trip);while(SKUYRUK.length&&!S.trip){const id=SKUYRUK.shift();if(!r.includes(id)&&P.S().yolda.some(x=>x.id===id))S.trip=id}}
 const y=tripOf(S);if(!y){S.trip=null;S.q=0;S.load=0;S.state='Rampada · sefer bekliyor';return}const as=P.asama(y);S.q=y.adet;
 if(as.a==='yukleme'){S.load=as.n;S.state=`Yükleniyor → ${y.n} · ${P.sure(as.kalan)} sonra çıkış`}else{S.load=y.adet;S.state=`Yola çıktı → ${y.n}`}}
function seferHazir(S){const y=tripOf(S);return !!y&&P.T()>=y.t0}
const LYOL=""")
# raflar: yüklenmeyi bekleyen paletler hâlâ rafta
R("if(P){const S=P.S(),D=P.durum();st.logs=S.tomruk;st.depot=S.depo;","if(P){const S=P.S(),D=P.durum();st.logs=S.tomruk;st.depot=S.depo+S.yolda.reduce((a,y)=>{const as=P.asama(y);return a+(as.a==='yukleme'?y.adet-as.n:0)},0);")
R("rafGoster(S.depo);","rafGoster(st.depot);")
R("if(LOG.i===LOG.legs.length-1&&!logQ)st.logState=","if(LOG.i===LOG.legs.length-1&&!logQ)st.logState=D.bosaltma?'Tomruk tırı geliyor':")

s=s.replace('st.shipLoad}/10','st.shipLoad}/${P&&S1.q?S1.q:10}')

# tomruk tırı mal girişine değil hammadde sahasına boşaltır; içeri yükleyici taşır
R(""" {t:'c',c:[[-46.5,32.5],[-46.5,12],[-41,5],[-31,1.5],[-29.5,-2.2],[-33,-3.3]],v:8,start:()=>st.logState='Rampaya gidiyor'},
 {t:'r',a:[-33,-3.3],b:[-18.8,-3.3],start:()=>st.logState='Rampaya yanaşıyor'},
 {t:'wait',d:9,start:()=>st.logState='Boşaltılıyor',end:()=>{logLoad.visible=false;st.logs=Math.min(YCAP+8,st.logs+12);st.inDay++}},
 {t:'c',c:[[-18.8,-3.3],[-24,-3.3],[-33,-1],[-42,4],[-46.5,12],[-46.5,40],[-47.8,45.8],[-56,47],[-170,47]],v:11,start:()=>st.logState='Boş dönüyor'},""",
""" {t:'c',c:[[-46.5,32.5],[-46.5,20],[-46.6,12],[-47,4]],v:8,start:()=>st.logState='Hammadde sahasına gidiyor'},
 {t:'wait',d:9,start:()=>st.logState='Sahaya boşaltılıyor',end:()=>{logLoad.visible=false;st.logs=Math.min(YCAP+8,st.logs+12);st.inDay++}},
 {t:'r',a:[-47,4],b:[-46.5,16],start:()=>st.logState='Boş · sahadan çıkıyor'},
 {t:'c',c:[[-46.5,16],[-46.5,40],[-47.8,45.8],[-56,47],[-170,47]],v:11,start:()=>st.logState='Boş dönüyor'},""")
R("'Hammadde tırı binanın bu ucundan girer.'","P?'Tomruk tırı yükünü hammadde sahasına boşaltır. Sarı yükleyici tomruğu sahadan bu kapıdan içerideki besleme alanına taşır.':'Hammadde tırı binanın bu ucundan girer.'")
R("'Tomruk tırı yükü dış sahaya boşaltır, bant içerideki besleme alanından beslenir. Yığınlar stok kadar büyür ya da küçülür.'","'Tomruk tırı kantardan sonra yükünü buraya boşaltır. Bant içerideki besleme alanından çeker; oraya sarı yükleyici taşır. Yığınlar stok kadar büyür ya da küçülür.'")


# alt çubuk -> sağda kart: görünüm düğmeleri + araçlarım
R('<nav id="bar" class="pn"></nav>','<aside id="yan" class="pn"><h2>Görünüm</h2><nav id="bar"></nav><div id="arK" hidden><h2>Araçlarım</h2><div id="arL"></div></div></aside>')
s=s.replace("</style>","""#yan{right:max(10px,env(safe-area-inset-right));top:76px;width:196px;padding:8px;max-height:calc(100% - 150px);overflow:auto;z-index:4}
#yan h2{font-size:11px;font-weight:500;color:var(--mut);margin:2px 2px 5px}
#yan #bar{position:static;transform:none;display:grid;grid-template-columns:1fr 1fr;gap:4px;padding:0;max-width:none;margin-bottom:6px}
#yan #bar button{min-height:36px;padding:0 6px;font-size:13px;background:#f1f2f4;border-radius:8px}#yan #bar button.main{grid-column:1/-1;background:var(--a);color:var(--on)}
#arL .ar{display:block;width:100%;text-align:start;border:0;font:inherit;cursor:pointer;font-size:12px;line-height:1.3;padding:6px 8px;border-radius:8px;background:#f6f7f8;margin:0 0 4px;color:var(--ink)}
#arL .ar b{display:block;font-size:12px}#arL .ar span{color:var(--mut)}#arL .ar i{display:inline-block;width:7px;height:7px;border-radius:50%;margin-inline-end:5px;background:#22b573}#arL .ar i.y{background:#ffb400}#arL .ar i.r{background:#e3141b}
#card{right:calc(max(10px,env(safe-area-inset-right)) + 206px)!important}
@media (max-height:500px){#yan{top:64px;width:180px;max-height:calc(100% - 124px);padding:6px}#yan #bar button{min-height:32px;font-size:12px}#card{right:calc(max(10px,env(safe-area-inset-right)) + 190px)!important}}
@media (max-height:430px){#yan{top:38px;width:150px;padding:4px;max-height:calc(100% - 38px - 46px);border-radius:9px}#yan h2{font-size:8px;margin:0 2px 3px}#yan #bar button{min-height:24px;font-size:9px;border-radius:6px}#arL .ar,#arL .ar b{font-size:9px}#arL .ar{padding:4px 5px}#card{right:calc(max(6px,env(safe-area-inset-right)) + 156px)!important}}
@media (max-width:640px) and (orientation:portrait){#yan{top:auto;bottom:max(10px,env(safe-area-inset-bottom));left:10px;right:10px;width:auto;max-height:34%}#yan #bar{grid-template-columns:repeat(4,1fr)}#card{right:10px!important;bottom:calc(34% + 20px)!important;max-height:32%!important}}
</style>""",1)
R("[roofOpen?'Çatıyı kapat':'Çatıyı aç',()=>setRoof(!roofOpen)],","")
R("[['Genel',()=>{markFlow(-1);showCard(-1);fly(...VIEWS.out.genel,1.4)}],","[['Genel',()=>{markFlow(-1);showCard(-1);if(roofOpen)setRoof(false);fly(...VIEWS.out.genel,1.4)}],")
R("stockVis();resT=(resT||0)+1;","aracListe();stockVis();resT=(resT||0)+1;")
R("const LYOL=","""let arH='';
function aracListe(){if(!P)return;const k=$('#arK');k.hidden=mode!=='out';if(k.hidden)return;const S=P.S(),t=P.T();let h='';
 for(const a of S.araclar){const d=P.aracDurum(a),y=S.yolda.find(x=>x.arac===a.id);h+=`<button class="ar" data-y="${y?y.id:''}"><b><i class="${d.c||'r'}"></i>${a.ad}${a.kiralik?' · kiralık':''}</b><span>${d.t.replace(/^\\d\\/3 /,'')}</span></button>`}
 for(const o of S.tomrukYolda)h+=`<button class="ar" data-t="1"><b><i class="y"></i>Tomruk tırı · ${o.ton} ton</b><span>${o.geldi?'Tesiste · sahaya boşaltılıyor':'Yolda · varış '+P.sure(Math.max(0,o.t0+o.dur-t))}</span></button>`;
 if(h!==arH){arH=h;$('#arL').innerHTML=h}}
$('#arL').addEventListener('click',e=>{const b=e.target.closest('.ar');if(!b)return;if(b.dataset.t){goStep(1);return}const id=b.dataset.y;if(!id){goStep(5);return}const y=P.S().yolda.find(x=>String(x.id)===id);if(y&&P.T()<y.t0){goStep(5);return}parent.oyunEkran('kamyon:'+id)});
const LYOL=""")

open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
for i,x in enumerate(re.findall(r'<script>(.*?)</script>',s,re.S)):open(d+f'ts{i}.js','w').write(x)
print('ok')
