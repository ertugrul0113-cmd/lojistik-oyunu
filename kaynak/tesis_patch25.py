# v3.9 bina detayları: kampüste dönemle büyüyen binalar (satış ofisi, sunta, mobilya, gıda, tekstil, kimya, yapı, metal...)
#  bina() ile kuruluyordu ve düz kutuydu. Şimdi: koyu gri kaide, köşe pilastırları, ön/arka cephede dikey panel çizgileri,
#  çatıda havalandırma kutuları ve yuvarlak fan, cephede gece yanan duvar lambaları, dipte çiçeklikler.
#  Komşu binalara kaide ve panel çizgisi. Görsel bir iş, oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# kampüs binaları
R("  const l=yaz(LEDM,x,h+.5,z,w+.5,.14,.08);l.castShadow=false};",
  "  const l=yaz(LEDM,x,h+.5,z,w+.5,.14,.08);l.castShadow=false;binaDetay(g,x,z,w,dd,h)};")
R("function buyumeKur(S){", r"""const BD={kd:M(0x4a5058,{roughness:.9}),pl:M(0xe9ecef,{roughness:.6}),cz:new THREE.MeshBasicMaterial({color:0x000000,transparent:true,opacity:.1,depthWrite:false}),
 ac:M(0xd5d9dd,{roughness:.5,metalness:.2}),fan:new THREE.CylinderGeometry(.55,.55,.25,16),ck:M(0x5c8f3a,{roughness:1}),sx:M(0x8a6a4a,{roughness:.9})};
function binaDetay(g,x,z,w,dd,h){const y=(m,a,b,c,W,H,D)=>bx(W,H,D,m,a,b,c,g);
 y(BD.kd,x,.3,z,w+.12,.6,dd+.12);
 for(const sx of[-1,1])for(const sz of[-1,1])y(BD.pl,x+sx*(w/2-.15),h/2,z+sz*(dd/2-.15),.42,h,.42);
 const n=Math.max(2,Math.round(w/4));for(const sz of[-1,1])for(let i=1;i<n;i++){const p=y(BD.cz,x-w/2+i*w/n,(h+.6)/2,z+sz*(dd/2+.03),.12,h-.6,.02);p.castShadow=false}
 const k=Math.max(1,Math.floor(w/9));for(let i=0;i<k;i++){const ax=x-w/2+(i+.5)*w/k;y(BD.ac,ax,h+.95,z+dd*.15,2,1,1.6);const f=new THREE.Mesh(BD.fan,BD.ac);f.position.set(ax,h+1.55,z+dd*.15);g.add(f);y(BD.kd,ax,h+1.69,z+dd*.15,.9,.04,.9)}
 for(const sz of[-1,1]){const m=Math.max(1,Math.floor(w/8));for(let i=0;i<m;i++){const lx=x-w/2+(i+.5)*w/m;const l=y(LHEAD,lx,h-1.1,z+sz*(dd/2+.12),.5,.14,.2);l.castShadow=false;y(BD.kd,lx,h-.95,z+sz*(dd/2+.08),.6,.06,.24)}
  for(const sx of[-1,1]){y(BD.sx,x+sx*(w/2-1.4),.25,z+sz*(dd/2+.5),1.6,.5,.7);y(BD.ck,x+sx*(w/2-1.4),.6,z+sz*(dd/2+.5),1.5,.3,.6)}}}
function buyumeKur(S){""")
# komşu binalar: kaide ve panel çizgisi
R("  bx(w,h,dd,BM,0,h/2,0,g);bx(w+.4,.5,dd+.4,RF,0,h+.25,0,g);",
  "  bx(w,h,dd,BM,0,h/2,0,g);bx(w+.4,.5,dd+.4,RF,0,h+.25,0,g);bx(w+.12,.6,dd+.12,M(0x4a5058,{roughness:.9}),0,.3,0,g);\n  {const CZ=new THREE.MeshBasicMaterial({color:0x000000,transparent:true,opacity:.1,depthWrite:false}),n=Math.max(2,Math.round(w/5));for(const sd of[-1,1])for(let i=1;i<n;i++){const p=bx(.12,h-.6,.02,CZ,-w/2+i*w/n,(h+.6)/2,sd*(dd/2+.03),g);p.castShadow=false}}")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch25 tamam')
