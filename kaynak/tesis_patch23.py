# v3.7 tır modeli detaylandı (tesis): kabin yan camları, ızgara, güneşlik, aynalar, tavan rüzgârlığı, egzoz, yakıt depoları,
#  çamurluklar, jant göbekleri, dorse arka stop lambaları ve kapı çizgileri, yan marş lambaları.
#  Yeni parçalar grubun sonuna eklenir: tirRenk'in kullandığı ilk 7 çocuğun sırası değişmez. Görsel bir iş, oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R(" const hl=new THREE.MeshBasicMaterial({color:0xfff7d6});bx(.3,.12,.04,hl,-.6,.7,2.53,g);bx(.3,.12,.04,hl,.6,.7,2.53,g);\n (par||SC).add(g);return g}",
  r""" const hl=new THREE.MeshBasicMaterial({color:0xfff7d6});bx(.3,.12,.04,hl,-.6,.7,2.53,g);bx(.3,.12,.04,hl,.6,.7,2.53,g);
 tirDetay(g,!!body);(par||SC).add(g);return g}
const TD={gl:M(0x2d343c,{roughness:.2}),dk:M(0x23282e,{roughness:.6}),ch:M(0xc9ced3,{roughness:.3,metalness:.7}),gr:M(0x8a939c,{roughness:.5,metalness:.4}),
 st:new THREE.MeshBasicMaterial({color:0xd8262c}),am:new THREE.MeshBasicMaterial({color:0xffa31a}),
 hub:(()=>{const w=new THREE.CylinderGeometry(.2,.2,.32,12);w.rotateZ(Math.PI/2);return w})(),tank:(()=>{const t=new THREE.CylinderGeometry(.2,.2,.75,14);t.rotateX(Math.PI/2);return t})(),
 eg:new THREE.CylinderGeometry(.06,.06,1.3,8)};
function tirDetay(g,dorse){
 for(const sx of[-1,1]){bx(.04,.5,.62,TD.gl,sx*.965,1.55,2.05,g);bx(.06,.34,.1,TD.dk,sx*1.12,1.62,2.48,g);bx(.24,.04,.04,TD.dk,sx*1.02,1.75,2.48,g);
  mesh(TD.tank,TD.ch,sx*.78,.55,1.05,g);bx(.34,.06,.75,TD.dk,sx*.85,.78,1.85,g)}
 bx(1.05,.42,.04,TD.dk,0,.98,2.535,g);for(let i=0;i<4;i++)bx(.98,.03,.05,TD.gr,0,.83+i*.1,2.55,g);
 bx(1.8,.12,.22,TD.dk,0,1.9,2.52,g);bx(1.6,.45,.9,TD.gr,0,2.15,1.65,g).rotation.x=-.25;
 mesh(TD.eg,TD.ch,.78,1.55,1.18,g);bx(.08,.06,.04,TD.am,-.5,1.98,2.6,g);bx(.08,.06,.04,TD.am,0,1.98,2.6,g);bx(.08,.06,.04,TD.am,.5,1.98,2.6,g);
 for(const z of[1.85,-1.4,-2.1])for(const x of[-.85,.85])mesh(TD.hub,TD.gr,x,.36,z,g);
 if(dorse){const az=-.75-1.86;bx(.3,.16,.04,TD.st,-.75,.72,az,g);bx(.3,.16,.04,TD.st,.75,.72,az,g);bx(.03,1.9,.02,TD.dk,0,1.5,az,g);
  for(const sx of[-1,1]){for(let i=0;i<4;i++)bx(.02,.07,.07,TD.am,sx*1.02,.82,.8-i*1.05,g);bx(.04,.1,3.4,TD.dk,sx*.95,.5,-.75,g)}}}""")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch23 tamam')
