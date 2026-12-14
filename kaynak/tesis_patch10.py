# v1.7 tesis: canlı renkler (renkler sRGB'den doğru çevrilir), büyük sanayi kampüsü (komşu fabrikalar, yollar,
# tarlalar, ufukta dağlar), gece-gündüz görüşü (ışıklı pencereler, LED şeritler, direk ışıkları), dışarıdan
# üretim makinesine ve depoya kamera yaklaşımı, depo içinde arka rampalara kolay erişim, sadeleşmiş iç düğmeler,
# hızlı forkliftler, gerçek bant/vardiya kartı, otomatik beslemede elle aktarma düğmesi gizli
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# --- 1: renkler doğru (harita gibi sRGB -> lineer); sönük görünümün asıl sebebi buydu ---
R("const M=(c,o)=>new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.75,metalness:0},o));",
  "const M=(c,o)=>new THREE.MeshStandardMaterial(Object.assign({color:new THREE.Color(c).convertSRGBToLinear(),roughness:.75,metalness:0},o));")
R("let logQ=0,LOADERG=null;", "let logQ=0,LOADERG=null,LAMPS=[],GOR=(()=>{try{return localStorage.getItem('tesis_gorus')||'oto'}catch(e){return'oto'}})();const GORAD={oto:'Görüş: saate göre',gunduz:'Görüş: gündüz',gece:'Görüş: gece'};")

# --- 2: kamera: daha uzağı görür, kampüs büyük ---
R("const camera=new THREE.PerspectiveCamera(30,W()/H(),.3,300);", "const camera=new THREE.PerspectiveCamera(30,W()/H(),.3,900);")
R("b=mode==='ins'?[-9,18,-9,9]:[-75,75,-62,52]", "b=mode==='ins'?[-9,32,-12,12]:[-150,150,-125,110]")
R("controls.maxPolarAngle=1.25;controls.minDistance=8;controls.maxDistance=200;const v=VIEWS.out.genel;",
  "controls.maxPolarAngle=1.25;controls.minDistance=8;controls.maxDistance=280;const v=VIEWS.out.genel;")
R("controls.maxPolarAngle=1.25;controls.minDistance=8;controls.maxDistance=200;\n", "controls.maxPolarAngle=1.25;controls.minDistance=8;controls.maxDistance=280;\n")

# --- 3: gökyüzü, zemin, çim ve ağaç renkleri ---
R("const OUT=new THREE.Scene();SC=OUT;const BG=0xeef1f3;OUT.background=new THREE.Color(BG);OUT.fog=new THREE.Fog(BG,170,330);",
  "const OUT=new THREE.Scene();SC=OUT;const BG=0xb9e0f7;OUT.background=new THREE.Color(BG);OUT.fog=new THREE.Fog(BG,240,620);")
R("const HEMO=new THREE.HemisphereLight(0xffffff,0xc9ccd0,.75);OUT.add(HEMO);",
  r"""// gece ışıkları: pencere, LED şerit ve direk ışığı malzemeleri (gece-gündüz geçişinde rengi değişir)
const WIN=new THREE.MeshBasicMaterial({color:0x2d3a48}),LEDM=new THREE.MeshBasicMaterial({color:0x2a6fb8}),LHEAD=new THREE.MeshBasicMaterial({color:0xdfe3e6});
const WIN_D=new THREE.Color(0x2d3a48),WIN_N=new THREE.Color(0xffd27a),LED_D=new THREE.Color(0x2a6fb8),LED_N=new THREE.Color(0x5fd0ff),LH_D=new THREE.Color(0xdfe3e6),LH_N=new THREE.Color(0xfff1c4);
const HEMO=new THREE.HemisphereLight(0xffffff,0x8fae7a,.8);OUT.add(HEMO);""")
R("const gnd=new THREE.Mesh(new THREE.CircleGeometry(340,64),M(0xc6e0b4,{roughness:1}));", "const gnd=new THREE.Mesh(new THREE.CircleGeometry(900,64),M(0x7cbf5a,{roughness:1}));")
R("GRASS=M(0x9fd08a,{roughness:1});", "GRASS=M(0x67b84a,{roughness:1});")
R("ADA=M(0x8cc677,{roughness:1}),GOV=M(0x8a6a4a,{roughness:.9}),YAP=M(0x5fae55,{roughness:.9}),YAP2=M(0x76bf62,{roughness:.9});",
  "ADA=M(0x5cb443,{roughness:1}),GOV=M(0x7a5634,{roughness:.9}),YAP=M(0x3a9a3a,{roughness:.9}),YAP2=M(0x5cba3c,{roughness:.9});")
R(" inst(box,GOV,T);inst(box,YAP,Y);inst(box,YAP2,Y2)}",
  r""" inst(box,GOV,T);inst(box,YAP,Y);inst(box,YAP2,Y2);
 // yeşil adaların kenarında çiçek tarhları (kırmızı, sarı, mor, turuncu)
 const CI=[0xe3141b,0xffc21a,0x9b5de5,0xff7a1a];CI.forEach((c,j)=>{const L=[];A.forEach(([x,z,w,dd],ai)=>{for(let i=0;i<Math.floor(w/2);i++)if((i+ai)%4===j)L.push([x-w/2+1+i*2,.3,z+dd/2-.8,1.2,.18,.8])});inst(box,M(c,{roughness:.8}),L)})}""")

# --- 4: büyük sanayi kampüsü: komşu fabrikalar, yollar, otoparklar, tarlalar, ufukta dağlar ---
R("// fences + trees", r"""// komşu fabrikalar (organize sanayi bölgesi): videodaki gibi lacivert-beyaz binalar, ışıklı pencereler, LED çatı şeridi
const KOMSU=[[-40,-86,46,22,9,0x2f5fb3],[25,-92,34,20,7,0xe9edf1],[78,-84,30,26,11,0x3a6fc4],[-122,-62,28,40,8,0x2f5fb3],[-128,18,30,36,7,0xe9edf1],
 [122,-22,30,40,9,0x2f5fb3],[124,40,26,22,12,0xd8dde3],[-60,82,40,18,8,0x3a6fc4],[30,86,50,22,10,0x2f5fb3],[100,96,30,26,7,0xe9edf1],[-120,92,34,24,9,0xd8dde3]];
const nbIc=(x,z,p)=>KOMSU.some(([bx_,bz,w,dd])=>Math.abs(x-bx_)<w/2+(p||0)&&Math.abs(z-bz)<dd/2+(p||0));
{const RF=M(0x5b636b,{roughness:.9}),AC=M(0xc9ced3,{roughness:.6});
 KOMSU.forEach(([x,z,w,dd,h,c],i)=>{const g=new THREE.Group();g.position.set(x,0,z);OUT.add(g);const BM=M(c,{roughness:.6});
  bx(w,h,dd,BM,0,h/2,0,g);bx(w+.4,.5,dd+.4,RF,0,h+.25,0,g);
  for(const sd of[-1,1]){for(let k=0;k<Math.max(1,Math.floor(h/3));k++){const p=bx(w*.86,.7,.06,WIN,0,1.6+k*2.6,sd*(dd/2+.04),g);p.castShadow=false}
   const l=bx(w+.5,.16,.08,LEDM,0,h+.55,sd*(dd/2+.22),g);l.castShadow=false}
  for(const sd of[-1,1]){const l=bx(.08,.16,dd+.5,LEDM,sd*(w/2+.22),h+.55,0,g);l.castShadow=false}
  for(let k=0;k<3;k++)bx(2.2,1.2,1.8,AC,-w/3+k*w/3,h+1.1,0,g);
  // giriş saçağı ve önündeki otopark
  bx(6,.3,2.4,BM,0,3.2,dd/2+1.2,g);flat(Math.min(w,30),10,ASPH,0,dd/2+7.5,.012,g)});
 // yollar: doğu ve batıda kuzeye uzanan bağlantı yolları, kuzeyde çevre yolu
 flat(6,180,ROAD,-100,-40,.012);flat(6,180,ROAD,100,-40,.012);flat(206,6,ROAD,0,-112,.012);
 const dl2=[];for(let z=-128;z<48;z+=3){dl2.push([-100,.017,z,.14,1,1.4],[100,.017,z,.14,1,1.4])}for(let x=-100;x<100;x+=3)dl2.push([x,.017,-112,1.4,1,.14]);
 inst(new THREE.PlaneGeometry(1,1).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:0xffffff}),dl2,false)}
// ufukta dağlar ve tepeler (videodaki gibi siluet)
{const hg=new THREE.ConeGeometry(1,1,7),L1=[],L2=[],L3=[];sd=41;
 for(let i=0;i<46;i++){const a=i/46*Math.PI*2+R()*.1,r=380+R()*140,w=60+R()*80,h=24+R()*55;(i%3===0?L1:i%3===1?L2:L3).push([Math.cos(a)*r,h/2-1,Math.sin(a)*r,w,h,w*(.7+R()*.5),R()*3])}
 inst(hg,M(0x5e9e57,{roughness:1,flatShading:true}),L1);inst(hg,M(0x4f8a63,{roughness:1,flatShading:true}),L2);inst(hg,M(0x7aa86a,{roughness:1,flatShading:true}),L3);
 const tp=new THREE.SphereGeometry(1,8,5,0,Math.PI*2,0,Math.PI/2),T2=[];for(let i=0;i<40;i++){const a=R()*Math.PI*2,r=200+R()*150,w=20+R()*30;T2.push([Math.cos(a)*r,-1,Math.sin(a)*r,w,6+R()*9,w*.7,R()*3])}
 inst(tp,M(0x6fb44f,{roughness:1,flatShading:true}),T2)}
// fences + trees""")
R("for(let n=0;n<2500&&trunks.length<190;n++){const x=-150+R()*300,z=-115+R()*215;if((x>-73&&x<73&&z>-48&&z<47)||",
  "for(let n=0;n<5000&&trunks.length<420;n++){const x=-260+R()*520,z=-230+R()*430;if((x>-73&&x<73&&z>-48&&z<47)||nbIc(x,z,6)||Math.abs(x+100)<5||Math.abs(x-100)<5||Math.abs(z+112)<5||")
R("inst(new THREE.IcosahedronGeometry(.95,0),M(0x3fbf98,{flatShading:true}),cr1);", "inst(new THREE.IcosahedronGeometry(.95,0),M(0x3fae46,{flatShading:true}),cr1);")
R("inst(new THREE.ConeGeometry(.85,2.2,6),M(0x2fa987,{flatShading:true}),cr2);", "inst(new THREE.ConeGeometry(.85,2.2,6),M(0x237a46,{flatShading:true}),cr2);")
R("for(let n=0;n<300&&L.length<45;n++){const x=-140+R()*280,z=-100+R()*190;if((x>-73&&x<73&&z>-48&&z<47)||Math.abs(z-48)<5)continue;const s=3+R()*5;L.push([x,.008,z,s,1,s*.7])}inst(lg,M(0xdcebd2,{roughness:1}),L)}",
  "for(let n=0;n<900&&L.length<110;n++){const x=-280+R()*560,z=-250+R()*460;if((x>-73&&x<73&&z>-48&&z<47)||Math.abs(z-48)<5||nbIc(x,z,4))continue;const s=6+R()*12;L.push([x,.008,z,s,1,s*.7,R()*3])}[0xe6cf6a,0x9ed36a,0xc79a62,0x8fcf5a,0xd8b35a].forEach((c,j)=>inst(lg,M(c,{roughness:1}),L.filter((_,i)=>i%5===j)))}")

# --- 5: ofis ve güvenlik kulübesi pencereleri gece yanar; ana binaya pencere bandı ve LED şerit ---
R("for(let k=0;k<5;k++)bx(6.04,.75,4.64,GLASS,0,1.2+k*1.35,0,o);", "for(let k=0;k<5;k++)bx(6.04,.75,4.64,WIN,0,1.2+k*1.35,0,o);")
R("bx(4.04,.9,3.04,GLASS,0,1.9,0,g);bx(4.3,.3,3.3,BLUE,0,2.95,0,g);", "bx(4.04,.9,3.04,WIN,0,1.9,0,g);bx(4.3,.3,3.3,BLUE,0,2.95,0,g);")
R("bx(32,WH,.3,WALL,0,WH/2,-7,B);", "bx(32,WH,.3,WALL,0,WH/2,-7,B);{const w=bx(28,.55,.06,WIN,0,4.7,-7.18,B);w.castShadow=false;for(const z of[-7.25,7.25]){const l=bx(32.4,.14,.08,LEDM,0,WH+.05,z,B);l.castShadow=false}}")

# --- 6: direk ışıkları: gece yerde ışık havuzu ---
R(" inst(new THREE.CylinderGeometry(.1,.14,7,8),M(0x9aa1a8),P);inst(new THREE.BoxGeometry(.9,.18,.4),M(0x5b636b),H)}",
  " inst(new THREE.CylinderGeometry(.1,.14,7,8),M(0x9aa1a8),P);inst(new THREE.BoxGeometry(.9,.18,.4),M(0x5b636b),H);inst(new THREE.BoxGeometry(.7,.06,.3),LHEAD,H.map(h=>[h[0],h[1]-.12,h[2]]));LAMPS=H.map(h=>[h[0],h[2]])}")

# --- 7: gece-gündüz görüşü (otomatik saate göre, ya da elle gündüz / gece) ---
R("const GDAY=new THREE.Color(0xeef1f3),GNGT=new THREE.Color(0x1b2433),", "const GDAY=new THREE.Color(0xb9e0f7),GNGT=new THREE.Color(0x0b1830),")
R("function gunGece(){if(!P)return;const h=((P.T()%1440)+1440)%1440/60,f=gunIsik(h);OUT.background.lerpColors(GNGT,GDAY,f);OUT.fog.color.copy(OUT.background);\n HEMO.intensity=.22+.53*f;sun.intensity=.12+.63*f;",
  r"""let HAVUZ=null;
function gorDegis(){GOR=GOR==='oto'?'gunduz':GOR==='gunduz'?'gece':'oto';try{localStorage.setItem('tesis_gorus',GOR)}catch(e){}gunGece();buildBar()}
function gunGece(){const h=P?((P.T()%1440)+1440)%1440/60:12,f=GOR==='gunduz'?1:GOR==='gece'?0:P?gunIsik(h):1,n=1-f;OUT.background.lerpColors(GNGT,GDAY,f);OUT.fog.color.copy(OUT.background);
 WIN.color.lerpColors(WIN_D,WIN_N,Math.min(1,n*1.4));LEDM.color.lerpColors(LED_D,LED_N,n);LHEAD.color.lerpColors(LH_D,LH_N,n);
 if(!HAVUZ&&LAMPS.length){HAVUZ=new THREE.InstancedMesh(new THREE.CircleGeometry(5,20).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:0xffd9a0,transparent:true,opacity:0,depthWrite:false,blending:THREE.AdditiveBlending}),LAMPS.length);const o=new THREE.Object3D();LAMPS.forEach(([x,z],i)=>{o.position.set(x,.06,z);o.updateMatrix();HAVUZ.setMatrixAt(i,o.matrix)});HAVUZ.renderOrder=2;OUT.add(HAVUZ)}
 if(HAVUZ){HAVUZ.material.opacity=n*.42;HAVUZ.visible=n>.05}
 HEMO.intensity=.16+.7*f;sun.intensity=.1+.82*f;""")

# --- 8: dış düğmeler: üretim makinesine yaklaş, depoya gir, gece-gündüz; iç düğmeler: sadece depo ve dışarı çık ---
R(" :[['Genel',()=>{markFlow(-1);showCard(-1);fly(...VIEWS.ins.genel,1.3)}],['Depo',()=>goStep(4)],['Forklifti takip et',()=>{tw=null;follow=true;controls.enabled=false;markFlow(-1);showCard(4)}],['Dışarı çık',()=>{showCard(-1);markFlow(-1);switchTo('out')},'main']];",
  " :[depoBak?['Yükleme rampaları',rampaBak]:['Depo içine gir',()=>{depoBak=true;goStep(4);buildBar()}],['Dışarı çık',()=>{showCard(-1);markFlow(-1);switchTo('out')},'main']];")
R("['Fabrikaya gir',()=>{showCard(-1);markFlow(-1);fly([-6,9,14],[-8,1,0],1);setTimeout(()=>switchTo('ins'),RM?0:900)},'main']]",
  "['Üretim makinesi',makineyeGit],['Depo içine gir',()=>iceGir(()=>{depoBak=true;goStep(4);buildBar()})],[GORAD[GOR],gorDegis],['Fabrikaya gir',()=>iceGir(),'main']]")
R("function buildBar(){const bar=$('#bar');", r"""let depoBak=false;
// dışarıdan içeri: kamera binanın kapısına alçalır, sonra içeride istenen yere gider
function iceGir(sonra){showCard(-1);markFlow(-1);depoBak=false;if(roofOpen)setRoof(false);fly([-24,7,10],[-16,1.6,-1.5],1.1);setTimeout(()=>switchTo('ins',sonra),RM?0:1000)}
function makineyeGit(){iceGir(()=>{const p=saw.getWorldPosition(new THREE.Vector3());markFlow(2);showCard(2);fly([p.x+2.6,p.y+2.4,p.z+3.6],[p.x,p.y+.8,p.z],2.2)})}
// depo içinde arka duvardaki yükleme rampaları
function rampaBak(){depoBak=false;buildBar();markFlow(6);showCard(-1);fly([DX1-9.5,3,-.9],[DX1,2.6,-.9],1.4)}
function buildBar(){const bar=$('#bar');""")
R("if(m==='ins'){controls.maxPolarAngle=1.35;", "if(m!=='ins')depoBak=false;if(m==='ins'){controls.maxPolarAngle=1.35;")

# depo içinde rampa duvarına dokununca rampalara gider
R(":[FL.g,saw,lr,coldHit];", ":[FL.g,saw,lr,coldHit,dE];")
R(" if(o&&o.userData.k==='cold'){coldCard();return}", " if(o&&o.userData.k==='cold'){coldCard();return}\n if(o&&o.userData.k==='rampaIc'){rampaBak();return}")
R("dE=wallSet('x',DX1);", "dE=wallSet('x',DX1);dE.userData.k='rampaIc';")

# --- 9: forkliftler yaklaşık 2 kat hızlı (fabrika içi, depo) ---
R("const sp=(s.geri?1.6:3)*dt;", "const sp=(s.geri?3.4:6.4)*dt;")
R("F.h+=Math.sign(d)*Math.min(Math.abs(d),3*dt)}", "F.h+=Math.sign(d)*Math.min(Math.abs(d),6*dt)}")
R("else if(s.k==='don'){const d=ang(s.h-F.h),sp=3*dt;", "else if(s.k==='don'){const d=ang(s.h-F.h),sp=6*dt;")
R("else if(s.k==='kal'){const d=s.y-F.cy,sp=1.8*dt;", "else if(s.k==='kal'){const d=s.y-F.cy,sp=3.8*dt;")
R("L=Math.hypot(dx,dz),sp=2*dt;if(L<=sp){FL.x=s.x;", "L=Math.hypot(dx,dz),sp=4.5*dt;if(L<=sp){FL.x=s.x;")
R("else if(s.k==='turn'){const d=ang(s.h-FL.h),sp=2.4*dt;", "else if(s.k==='turn'){const d=ang(s.h-FL.h),sp=5*dt;")

# --- 10: üretim bandı kartı gerçek: seviye, vardiya düzeni, sonraki seviye ve düğme ---
R(" ()=>['Üretim bandı','Bant 1',`<dt>Ürün</dt><dd>Kereste</dd><dt>Hız</dt><dd>20 adet / saat</dd><dt>İşçi</dt><dd>3 · moral %81</dd><dt>Bant 2-3</dt><dd>Yer ayrılmış</dd>`,'Dışarıdan çatı açılınca da, içeriden de görünür.'],",
  " ()=>P?bantKart():['Üretim bandı','Bant 1',`<dt>Ürün</dt><dd>Kereste</dd><dt>Hız</dt><dd>20 adet / saat</dd><dt>İşçi</dt><dd>3 · moral %81</dd><dt>Bant 2-3</dt><dd>Yer ayrılmış</dd>`,'Dışarıdan çatı açılınca da, içeriden de görünür.'],")
R("let sel=-1;\nfunction besHTML(){", r"""function bantKart(){const A=P.AYAR,sv=P.bantSeviye(),V=P.vardiyaBilgi();
 return['Üretim bandı',`Bant 1 · seviye ${sv}`,`<dt>Durum</dt><dd>${P.durum().bant}</dd><dt>Seviye</dt><dd>${sv} / ${A.bantSv.length}</dd><dt>Vardiyada</dt><dd>${A.bantPaletVardiya} palet</dd><dt>Çalışma</dt><dd>${V.ad} · ${V.saat}</dd><dt>Günde</dt><dd>~${V.gunluk} palet</dd>`,P.bantSonraki()]}
let sel=-1;
function besHTML(){""")
R("function besHTML(){if(!P)return'';const S=P.S(),D=P.durum();return`<dl><dt>Besleme alanı</dt><dd>${(Math.floor(S.besleme*10)/10).toLocaleString('tr-TR')} / ${P.AYAR.beslemeKap} ton</dd><dt>Yükleyici</dt><dd>${D.aktarim!==null?'Taşıyor · '+P.sure(D.aktarim):'Sahada bekliyor'}</dd></dl><button class=\"go\" id=\"tAkt\">Banda tomruk aktar</button><button class=\"go sec\" id=\"tOto\">Otomatik besleme: ${S.otoBesle?'açık':'kapalı'}</button>`}",
  "function besHTML(){if(!P)return'';const S=P.S(),D=P.durum();return`<dl><dt>Besleme alanı</dt><dd>${(Math.floor(S.besleme*10)/10).toLocaleString('tr-TR')} / ${P.AYAR.beslemeKap} ton</dd><dt>Yükleyici</dt><dd>${D.aktarim!==null?'Taşıyor · '+P.sure(D.aktarim):S.otoBesle?'Otomatik · yer açılınca taşır':'Sahada bekliyor'}</dd><dt>Üretim bandı</dt><dd>seviye ${P.bantSeviye()} · vardiyada ${P.AYAR.bantPaletVardiya} palet</dd></dl>${S.otoBesle?'':'<button class=\"go\" id=\"tAkt\">Banda tomruk aktar</button>'}<button class=\"go sec\" id=\"tOto\">Otomatik besleme: ${S.otoBesle?'açık':'kapalı'}</button>`}")
R("const tb=card.querySelector('#tSip');if(tb)tb.onclick=()=>{if(P.tomrukSiparis())showCard(i)};",
  "const tb=card.querySelector('#tSip');if(tb)tb.onclick=()=>{if(P.tomrukSiparis())showCard(i)};const bu=card.querySelector('#tBant');if(bu)bu.onclick=()=>{if(P.bantYukselt())showCard(i)};")
R("${i<=1?besHTML()+tomrukBtn():''}", "${i<=1?besHTML()+tomrukBtn():''}${i===2&&P?P.bantDugme():''}")

open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch10 tamam')
