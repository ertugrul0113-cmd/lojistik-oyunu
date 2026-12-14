# v1.8 kampüs dönemle büyür: tesisin doğu ve batı şeritlerine (yol ile çit arası) binalar eklenir, çalışanlar yürür.
# Bölge firması: satış ofisi + otopark. Sunta hattı: Bant 2 salonu + talaş silosu. Ulusal firma: lojistik deposu. İhracatçı: genel merkez kulesi.
# Görsel bir iş, oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# ağaçlar yeni binaların şeridine girmesin
R("if((x>-73&&x<73&&z>-48&&z<47)||nbIc(x,z,6)||", "if((x>-73&&x<73&&z>-48&&z<47)||(Math.abs(x)>73&&Math.abs(x)<98&&z>-50&&z<46)||nbIc(x,z,6)||")
R("function frame(){", r"""// --- kampüs büyümesi (v1.8) ---
const GROW={g:null,key:'',t:9,yuru:[]};
window.tesisKamera=(a,b)=>{camera.position.set(...a);controls.target.set(...b);camera.lookAt(controls.target);controls.update()};
function buyumeKur(S){if(GROW.g){OUT.remove(GROW.g);GROW.g.traverse(o=>{if(o.geometry&&o.geometry!==box)o.geometry.dispose()})}const g=new THREE.Group();OUT.add(g);GROW.g=g;GROW.yuru=[];
 const dn=S.donem||0,su=!!S.suntaHat,BL=M(0x2f5fb3,{roughness:.55}),WH=M(0xeef1f4,{roughness:.6}),RD=M(0xe3141b,{roughness:.5}),RF=M(0x5b636b,{roughness:.9}),AS=M(0x3b4148,{roughness:1}),GR=M(0x9aa3ab,{roughness:.8});
 const yaz=(m,x,y,z,w,h,dd,par)=>bx(w,h,dd,m,x,y,z,par||g);
 const bina=(x,z,w,dd,h,mat,kat)=>{yaz(mat,x,h/2,z,w,h,dd);yaz(RF,x,h+.2,z,w+.3,.4,dd+.3);for(let k=0;k<kat;k++)for(const sx of[-1,1]){const p=yaz(WIN,x+sx*(w/2+.03),1.7+k*2.6,z,.06,.8,dd*.84);p.castShadow=false}
  const l=yaz(LEDM,x,h+.5,z,w+.5,.14,.08);l.castShadow=false};
 const otopark=(x,z,n)=>{yaz(AS,x,.02,z,9,.04,n*2.6+1);const CC=[0xe3141b,0xffffff,0x2f5fb3,0x222222,0xbfc5cb];for(let i=0;i<n;i++)if((i*7+dn)%4){const c=M(CC[i%5],{roughness:.4});yaz(c,x-1.6,.45,z-n*1.3+1.3+i*2.6,3.6,.7,1.6);yaz(c,x-1.8,.95,z-n*1.3+1.3+i*2.6,2,.5,1.5)}};
 if(dn>=1){bina(-86,-28,14,12,7.5,BL,2);yaz(WH,-86,3.4,-21.6,5,.3,2);otopark(-86,-10,5)}
 if(su){bina(86,-22,16,28,9,WH,2);const sr=yaz(RD,86,7.6,-22,16.4,.6,28.4);sr.castShadow=false;
  const silo=new THREE.Mesh(new THREE.CylinderGeometry(3,3,11,18),M(0xd0d5da,{roughness:.4,metalness:.3}));silo.position.set(86,5.5,4.5);silo.castShadow=true;g.add(silo);
  const kp=new THREE.Mesh(new THREE.ConeGeometry(3.1,2,18),M(0xbfc5cb,{roughness:.4,metalness:.3}));kp.position.set(86,12,4.5);g.add(kp);yaz(GR,82.6,6,4.5,.4,9,.4);yaz(GR,84.3,10.8,4.5,3.6,.4,.4)}
 if(dn>=2){bina(86,28,16,20,8,BL,1);for(let i=0;i<3;i++){yaz(RD,77.95,2,20+i*6,.1,3.6,3.6)}otopark(-86,18,4)}
 if(dn>=3){bina(-86,34,10,10,20,BL,7);const t=yaz(WH,-86,20.6,34,10.4,1.2,10.4);for(const sx of[-1,1]){const p=yaz(WIN,-86,1.7+3*2.6,34+sx*5.03,8.4,14,.06);p.castShadow=false}
  for(let i=0;i<3;i++){yaz(WH,-78.5,3.5,26+i*3,.12,7,.12);yaz([RD,BL,WH][i],-78.5,6.4,26.7+i*3,.05,.9,1.4)}}
 // çalışanlar: çit boyunca ve yol kaldırımında yürür
 const n=4+dn*5+(su?4:0),YM=[0xe3141b,0xffc21a,0x2f5fb3,0xffffff,0xff7a1a].map(c=>M(c,{roughness:.7})),BAS=M(0xe0b48e,{roughness:.8}),PAN=M(0x2b3340,{roughness:.8});
 for(let i=0;i<n;i++){const k=new THREE.Group();yaz(PAN,0,.42,0,.28,.84,.2,k);yaz(YM[i%5],0,1.12,0,.36,.58,.24,k);const h=new THREE.Mesh(new THREE.SphereGeometry(.13,8,6),BAS);h.position.y=1.55;k.add(h);
  const sx=i%2?1:-1,lane=sx*(i%4<2?76.4:96.6);k.position.set(lane,0,-44+((i*37)%88));g.add(k);GROW.yuru.push({k,z0:-46,z1:44,v:(.9+((i*13)%7)/10)*(i%3?1:-1)})}}
function buyume(dt){if(!P)return;GROW.t+=dt;if(GROW.t>1.5){GROW.t=0;const S=P.S(),key=`${S.donem||0}|${S.suntaHat?1:0}`;if(key!==GROW.key){GROW.key=key;buyumeKur(S)}}
 for(const w of GROW.yuru){const p=w.k.position;p.z+=w.v*dt;if(p.z>w.z1||p.z<w.z0){w.v=-w.v;p.z=Math.max(w.z0,Math.min(w.z1,p.z))}w.k.rotation.y=w.v>0?0:Math.PI;w.k.children[0].scale.y=.84*(1+Math.sin(T*8+p.z)*.04)}}
function frame(){""")
R("sim(dt);yukleyici();", "sim(dt);yukleyici();buyume(dt);")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch12 tamam')
