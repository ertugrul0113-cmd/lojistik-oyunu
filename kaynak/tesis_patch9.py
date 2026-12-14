# v1.4 tesis: nakliye firması tırı turuncu ve rampada görünür yüklenir, depo içinde yükleme rampası kapıları,
# dış arazi daha belirgin (çim, kaldırım, yeşil adalar, ağaçlar)
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("let SHIP2=null,shipT2=null,kasa=184250;", "let SHIP2=null,shipT2=null,kasa=125000;")
R("<b id=\"kasa\">₺184.250</b>", "<b id=\"kasa\">₺125.000</b>")

# --- 1: firma tırı turuncu; kuyrukta yüklenecek sefer varsa rampa tırı beklemeden yanaşır ---
R("function seferHazir(S){", r"""const ORNG=M(0xf28a17,{roughness:.5});
function tirRenk(T,f){if(!T)return;const c=T.children;c[0].material=f?ORNG:BLUE;if(c[4])c[4].material=f?WHITE:BLUE;if(c[5])c[5].material=f?ORNG:WHITE;if(c[6])c[6].material=f?ORNG:WHITE}
function kuyrukBekliyor(){const S=P.S();return SKUYRUK.some(id=>{const y=S.yolda.find(x=>x.id===id);return y&&P.T()<y.t0})}
function seferHazir(S){""")
R(" const y=tripOf(S);if(!y){S.trip=null;S.q=0;S.load=0;S.state='Rampada · sefer bekliyor';return}const as=P.asama(y);S.q=y.adet;",
  " const y=tripOf(S);tirRenk(S===S1?shipT:shipT2,y&&y.firma);if(!y){S.trip=null;S.q=0;S.load=0;S.state='Rampada · sefer bekliyor';return}const as=P.asama(y);S.q=y.adet;if(y.firma)S.firmaAd=P.firma(y.firma).ad;")
R("if(as.a==='sira'){S.load=0;S.state=`Sırada → ${y.n}",
  "const fa=y.firma?P.firma(y.firma).ad+' tırı · ':'';if(as.a==='sira'){S.load=0;S.state=`${fa}Sırada → ${y.n}")
R("else if(as.a==='yukleme'){S.load=as.n;S.state=`Yükleniyor → ${y.n}", "else if(as.a==='yukleme'){S.load=as.n;S.state=`${fa}Yükleniyor → ${y.n}")
R("if(!y)return true;const as=P.asama(y);return as.a==='donus'&&as.kalan<=4}", "if(!y||kuyrukBekliyor())return true;const as=P.asama(y);return as.a==='donus'&&as.kalan<=4}")

# --- 2: depo içinde mal çıkışı rampası kapıları (doğu duvarı, dış rampalarla aynı hizada) ---
R("// ışık: tavan armatürleri + ışıklar", r"""// mal çıkışı rampaları: seksiyonel kapı, sarı-siyah tampon, rampa köprüsü, sinyal lambası, palet hazırlık alanı
{const kap=std({color:0xd4d9de,roughness:.55,metalness:.2}),cer=std({color:0x2b3036,roughness:.6}),kop=std({color:0x8d949b,roughness:.4,metalness:.5}),hz=std({map:hatch,roughness:.6}),
  yes=new THREE.MeshBasicMaterial({color:0x22d07a}),kir=new THREE.MeshBasicMaterial({color:0xff3b30});
 [[-3.3,'RAMPA 1'],[1.5,'RAMPA 2']].forEach(([z,t],i)=>{
  bx(.2,3.6,3.1,cer,DX1-.18,1.8,z,dE);bx(.12,3.2,2.7,kap,DX1-.3,1.75,z,dE);for(let k=0;k<6;k++)bx(.14,.04,2.7,cer,DX1-.31,.4+k*.55,z,dE);
  bx(.16,.5,2.9,hz,DX1-.32,.25,z,dE);bx(.1,.25,.25,i?kir:yes,DX1-.35,3.85,z+1.1,dE);
  const tp=textPlane(t,2.2,.5,'#ffffff','#e3141b',96);tp.position.set(DX1-.36,4.35,z);tp.rotation.y=-Math.PI/2;dE.add(tp);
  bx(1.8,.06,2.5,kop,DX1-1.2,.03,z);flat(1.8,.12,yM2,DX1-1.2,z-1.32,.02);flat(1.8,.12,yM2,DX1-1.2,z+1.32,.02);
  zone(DX1-6.4,z-1.3,DX1-2.4,z+1.3,i?0xff7a1a:0x22d07a)})}
// ışık: tavan armatürleri + ışıklar""")
R("const lampM=new THREE.MeshBasicMaterial({color:0xffffff}),", "const yM2=new THREE.MeshBasicMaterial({color:0xffc21a});const lampM=new THREE.MeshBasicMaterial({color:0xffffff}),")

# --- 5: dış arazi: belirgin renkler ve üç boyutlu kenarlar ---
R("const gnd=new THREE.Mesh(new THREE.CircleGeometry(340,64),M(0xf3f4f2,{roughness:1}));", "const gnd=new THREE.Mesh(new THREE.CircleGeometry(340,64),M(0xc6e0b4,{roughness:1}));")
R("const GRAV=M(0xebece8,{roughness:1}),ASPH=M(0xb3b8be,{roughness:.95}),APR=M(0xdde0e3,{roughness:.9}),GRASS=M(0xd3e8cb,{roughness:1});",
  "const GRAV=M(0xe8e1d1,{roughness:1}),ASPH=M(0x8f979f,{roughness:.95}),APR=M(0xd9dcdf,{roughness:.9}),GRASS=M(0x9fd08a,{roughness:1});")
R("flat(140,4,GRASS,0,-43,.005);flat(3,90,GRASS,-68.5,0,.005);flat(3,90,GRASS,68.5,0,.005);",
  r"""flat(140,4,GRASS,0,-43,.005);flat(3,90,GRASS,-68.5,0,.005);flat(3,90,GRASS,68.5,0,.005);
{// arsa: yükseltilmiş beton bordür, yeşil adalar ve ağaçlar (köşeli oyuncak tarzı)
 const KER=M(0xf4f4f2,{roughness:.8}),KERR=M(0xe3141b,{roughness:.6}),ADA=M(0x8cc677,{roughness:1}),GOV=M(0x8a6a4a,{roughness:.9}),YAP=M(0x5fae55,{roughness:.9}),YAP2=M(0x76bf62,{roughness:.9});
 const K=[];K.push([0,.18,-45,140,.36,.6],[-70,.18,0,.6,.36,90],[70,.18,0,.6,.36,90]);for(const[a,b]of[[-70,-49.5],[-43.5,52.5],[58.5,70]])K.push([(a+b)/2,.18,45,b-a,.36,.6]);inst(box,KER,K);
 const KR=[];for(let x=-68;x<70;x+=4)KR.push([x,.37,-45,2,.04,.62]);inst(box,KERR,KR,false);
 const A=[[-58,-36,14,10],[-58,32,14,20],[64,-36,8,10],[64,32,8,20],[-20,-36,40,9],[30,-36,40,9]];
 inst(box,ADA,A.map(([x,z,w,d])=>[x,.12,z,w,.24,d]));inst(box,KER,A.flatMap(([x,z,w,d])=>[[x,.13,z-d/2,w+.3,.26,.3],[x,.13,z+d/2,w+.3,.26,.3],[x-w/2,.13,z,.3,.26,d],[x+w/2,.13,z,.3,.26,d]]));
 const T=[],Y=[],Y2=[];const agac=(x,z,h)=>{T.push([x,h*.25,z,.35,h*.5,.35]);(Y.length%2?Y2:Y).push([x,h*.72,z,h*.55,h*.5,h*.55])};
 for(const[x,z,w,d]of A){const n=Math.max(1,Math.floor(w/9));for(let i=0;i<n;i++)agac(x-w/2+(i+.5)*w/n,z,3+((i*7+x)%3+3)%3*.6)}
 for(let x=-64;x<=64;x+=8)agac(x,-43,2.6+(Math.abs(x)%3)*.5);for(let z=-40;z<=40;z+=8){agac(-68.5,z,2.8);agac(68.5,z,2.8)}
 inst(box,GOV,T);inst(box,YAP,Y);inst(box,YAP2,Y2)}""")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s);print('t9')
