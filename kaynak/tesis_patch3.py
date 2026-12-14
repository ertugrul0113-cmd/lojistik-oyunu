import re
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
s=s.replace("</style>","""body.oyun #flow{display:none!important}
#yan #bar button{color:#16191d!important;background:#eceef1!important}#yan #bar button.main{color:#fff!important;background:#e3141b!important}
</style>""",1)
# --- görünüm düğmeleri: oyunda enerji/su/şarj yok (ileride satın alınır) ---
R("['Enerji',()=>goRes('en')],['Su',()=>goRes('su')],['Şarj',goSJ],","...(P?[['Hammadde',()=>goStep(1)],['Mal çıkışı',()=>goStep(5)]]:[['Enerji',()=>goRes('en')],['Su',()=>goRes('su')],['Şarj',goSJ]]),")
# --- raf sırası: depoya en yakın raftan, bölme bölme, alttan üste ---
R("const SLOTS=P?slots.slice().sort((a,b)=>a.l-b.l||b.x-a.x||a.b-b.b||a.z-b.z):slots;","const SLOTS=P?slots.slice().sort((a,b)=>a.x-b.x||a.b-b.b||a.l-b.l||Math.abs(a.z)-Math.abs(b.z)):slots;")
# --- forklift 2 süs hareketi oyunda yok; gerçek işler yapar ---
R("stepFL(dt);{const u=(T*.12)%2,","stepFL(dt);depoYonet(dt);if(!P){const u=(T*.12)%2,")
# --- dönüş: tır müşteriye gidip gerçekten dönene kadar tesise gelmez ---
R("end:()=>{st.outDay+=S.load;S.load=0;S.q=0;S.trip=null}},","end:()=>{st.outDay+=S.load;S.load=0;S.q=0;if(P)S.donus=S.trip;S.trip=null}},")
R("{t:'wait',d:5,start:()=>S.state='Yeni tır geliyor'},","{t:'wait',d:5,until:P?()=>donusHazir(S):null,tick:P?()=>donusYaz(S):null,start:()=>S.state=P?'Yolda':'Yeni tır geliyor'},")
R("{t:'r',a:[36,z],b:[18.8,z],start:()=>S.state='Rampaya yanaşıyor'}]);return C}","{t:'r',a:[36,z],b:[18.8,z],start:()=>S.state='Rampaya yanaşıyor',end:()=>{S.donus=null}}]);return C}")
# --- tesisOlay goster: depo yeniden eşitlenir ---
R("if(e==='goster'){camera.aspect=W()/H();","if(e==='goster'){rafN=-1;FK.forEach(F=>{F.j=[];F.yuk.visible=false;F.x=F.px;F.z=F.pz;F.cy=0});camera.aspect=W()/H();")
# --- başlangıç: oyunda kurulu olmayanlar ---
R("if(P){const b=$('#geri');b.hidden=false;","""if(P){document.body.classList.add('oyun');
 CFG.roofPV=false;CFG.fieldPV=false;CFG.wt=0;CFG.gen=0;CFG.bat=false;CFG.kuyu=false;CFG.golet=false;applyCFG();
 EN.children.forEach((c,i)=>{if(i>0)c.visible=false});[SU,SJ,FIELD,ROOFPV,...WT.map(w=>w.g)].forEach(o=>o.visible=false);
 ribbons.forEach(m=>{if(m.parent===OUT||(m.parent===INS&&m.position.x>13))m.visible=false});
 labels.forEach(L=>{if(/Tır şarjı|Mazot tankı|Ürün bulundu/.test(L.el.innerHTML))L.hide=true});[fBox,fEdge,fBeam,fRing].forEach(o=>o.visible=false);
 FL2.car.children.filter(c=>c.isGroup).forEach(c=>c.visible=false);
 forkHazirla(FL2,14.8,2.4,0);forkHazirla(FL3,17.4,2.4,0);
 const b=$('#geri');b.hidden=false;""")
R("const S=P.S();for(const y of S.yolda)if(P.T()<y.t0+3)SKUYRUK.push(y.id);","const S=P.S();for(const y of S.yolda)if(P.T()<y.t0+3)SKUYRUK.push(y.id);{const uz=S.yolda.find(y=>P.T()>=y.t0+3);if(uz){S1.donus=uz.id;SHIP.i=2;SHIP.t=0;shipT.position.set(170,0,47);SHIP.legs[2].start()}}")
# --- gece / gündüz (dış sahne) ---
R("OUT.add(new THREE.HemisphereLight(0xffffff,0xc9ccd0,.75));","const HEMO=new THREE.HemisphereLight(0xffffff,0xc9ccd0,.75);OUT.add(HEMO);")
R("aracListe();stockVis();","aracListe();gunGece();stockVis();")
R("const LYOL=","""const GDAY=new THREE.Color(0xeef1f3),GNGT=new THREE.Color(0x1b2433),GDUSK=new THREE.Color(0xffad6a),GWH=new THREE.Color(0xffffff);
function gunIsik(h){return h<5.5||h>=20.5?0:h<7.5?(h-5.5)/2:h<18.5?1:(20.5-h)/2}
function gunGece(){if(!P)return;const h=((P.T()%1440)+1440)%1440/60,f=gunIsik(h);OUT.background.lerpColors(GNGT,GDAY,f);OUT.fog.color.copy(OUT.background);
 HEMO.intensity=.22+.53*f;sun.intensity=.12+.63*f;sun.color.lerpColors(GDUSK,GWH,f<1&&f>0?f*f:1)}
function donusHazir(S){const y=S.donus&&P.S().yolda.find(x=>x.id===S.donus);return !y||P.T()>=y.t0+2*y.dur-4}
function donusYaz(S){const y=S.donus&&P.S().yolda.find(x=>x.id===S.donus);if(!y)return;const as=P.asama(y);S.state=as.a==='gidis'?`${y.n} yolunda · varış ${P.sure(as.kalan)}`:`Dönüyor · tesise ${P.sure(as.kalan)}`}
/* depo: raftaki palet sayısı = depodaki stok; forkliftler paleti gerçekten rafa koyar / raftan alır */
let rafN=-1;const FK=[];window.__dp={get rafN(){return rafN},FK,SHIP,S1,st};
const yukG=()=>{const p=new THREE.Group();bx(1.1,.14,1.1,palM,0,.07,0,p);bx(.96,.9,1.04,cartM,0,.6,0,p);p.position.set(0,.06,1.45);p.visible=false;return p};
function forkHazirla(F,x,z,h){Object.assign(F,{x,z,h,px:x,pz:z,cy:0,j:[],durum:'Bekliyor'});F.yuk=yukG();F.car.add(F.yuk);F.g.position.set(x,0,z);F.g.rotation.y=h;FK.push(F)}
function forkAdim(F,dt){const s=F.j[0];if(!s)return;if(s.s)F.durum=s.s;
 if(s.k==='mv'){const dx=s.x-F.x,dz=s.z-F.z,L=Math.hypot(dx,dz);if(L>.02){const hh=s.geri?Math.atan2(-dx,-dz):Math.atan2(dx,dz),d=ang(hh-F.h);if(Math.abs(d)>.03){F.h+=Math.sign(d)*Math.min(Math.abs(d),3*dt)}else{const sp=(s.geri?1.6:3)*dt;if(L<=sp){F.x=s.x;F.z=s.z;F.j.shift()}else{F.x+=dx/L*sp;F.z+=dz/L*sp}}}else F.j.shift()}
 else if(s.k==='don'){const d=ang(s.h-F.h),sp=3*dt;if(Math.abs(d)<=sp){F.h=s.h;F.j.shift()}else F.h+=Math.sign(d)*sp}
 else if(s.k==='kal'){const d=s.y-F.cy,sp=1.8*dt;if(Math.abs(d)<=sp){F.cy=s.y;F.j.shift()}else F.cy+=Math.sign(d)*sp}
 else if(s.k==='f'){s.f();F.j.shift()}
 F.g.position.set(F.x,0,F.z);F.g.rotation.y=F.h;F.car.position.y=F.cy}
function rafYol(s){const ax=AIS.map(a=>a[1]).reduce((p,c)=>Math.abs(c-s.x)<Math.abs(p-s.x)?c:p),sd=s.x>ax?1:-1;return{ax,fx:s.x-sd*1.45,hf:sd>0?Math.PI/2:-Math.PI/2}}
function koyIs(F,s){const{ax,fx,hf}=rafYol(s);F.j=[
 {k:'mv',x:12.4,z:1.2,s:'Palet almaya gidiyor'},{k:'don',h:Math.PI},{k:'mv',x:12.4,z:-.05},{k:'f',f:()=>{F.yuk.visible=true;if(dropped)dropped.visible=false}},
 {k:'mv',x:12.4,z:1.2,geri:1,s:'Paleti rafa götürüyor'},{k:'mv',x:ax,z:1.2},{k:'mv',x:ax,z:s.z},{k:'don',h:hf},{k:'kal',y:s.y,s:'Paleti kaldırıyor'},{k:'mv',x:fx,z:s.z,s:'Rafa yerleştiriyor'},
 {k:'f',f:()=>{F.yuk.visible=false;rafN++;rafGoster(rafN)}},{k:'mv',x:ax,z:s.z,geri:1,s:'Geri dönüyor'},{k:'kal',y:0},{k:'mv',x:ax,z:1.2},{k:'mv',x:F.px,z:F.pz},{k:'don',h:0,s:'Bekliyor'}]}
function alIs(F,s){const{ax,fx,hf}=rafYol(s);F.j=[
 {k:'mv',x:F.px,z:1.2,s:'Sevkiyat için palete gidiyor'},{k:'mv',x:ax,z:1.2},{k:'mv',x:ax,z:s.z},{k:'don',h:hf},{k:'kal',y:s.y,s:'Raftan alıyor'},{k:'mv',x:fx,z:s.z},
 {k:'f',f:()=>{F.yuk.visible=true;rafN--;rafGoster(rafN)}},{k:'mv',x:ax,z:s.z,geri:1},{k:'kal',y:0,s:'Mal çıkışına taşıyor'},{k:'mv',x:ax,z:1.2},{k:'mv',x:31.4,z:1.2},{k:'mv',x:31.4,z:-1.5},
 {k:'f',f:()=>{F.yuk.visible=false}},{k:'mv',x:31.4,z:1.2,geri:1,s:'Geri dönüyor'},{k:'mv',x:F.px,z:F.pz},{k:'don',h:0,s:'Bekliyor'}]}
function depoYonet(dt){if(!P||!FK.length)return;const hedef=Math.max(0,Math.min(RAFN,st.depot));
 if(rafN<0){rafN=hedef;rafGoster(rafN)}
 if(FK.every(F=>!F.j.length)){if(hedef-rafN>3){rafN=hedef-3;rafGoster(rafN)}if(rafN-hedef>3){rafN=hedef+3;rafGoster(rafN)}
  if(hedef>rafN)koyIs(FL2,SLOTS[rafN]);else if(hedef<rafN)alIs(FL3,SLOTS[rafN-1])}
 FK.forEach(F=>forkAdim(F,dt))}
const LYOL=""")
# ui: rafGoster artık depoYonet'te (animasyonla)
R("rafGoster(st.depot);","")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
for i,x in enumerate(re.findall(r'<script>(.*?)</script>',s,re.S)):open(d+f'ts{i}.js','w').write(x)
print('ok3')
