# v3.8 yollar: ana yol ve bağlantı yolları koyu asfalt (eskiden beton gibi açık griydi), kenarlarda sürekli beyaz çizgi,
#  kampüs çıkışlarının ana yola bağlandığı yerlerde yaya geçidi (zebra) ve dur çizgisi, çıkış ağızlarında yön okları,
#  iç halkada köşe ve kavşak dönüş okları. Görsel bir iş, oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("ROAD=M(0xcdd1d5,{roughness:.9})", "ROAD=M(0x6c737b,{roughness:.95})")
R("const lineM=new THREE.MeshBasicMaterial({color:0xbfc4c9});", r"""const lineM=new THREE.MeshBasicMaterial({color:0xbfc4c9});
// v3.8 yol çizgileri: kenar çizgileri, zebra, dur çizgisi, oklar
{const W=new THREE.MeshBasicMaterial({color:0xf4f5f6}),PG=new THREE.PlaneGeometry(1,1).rotateX(-Math.PI/2),L=[];
 const kenar=(x0,x1,z,bosluk)=>{let a=x0;for(const[b0,b1]of(bosluk||[]).sort((p,q)=>p[0]-q[0])){if(b0>a)L.push([(a+b0)/2,.016,z,b0-a,1,.14]);a=Math.max(a,b1)}if(x1>a)L.push([(a+x1)/2,.016,z,x1-a,1,.14])};
 const cik=[-100,-74,-46.5,55.5,74,100];const bos=cik.map(x=>[x-3.2,x+3.2]);
 kenar(-170,170,50.25,bos);kenar(-170,170,45.75,[[-102.8,-97.2],[97.2,102.8]]);
 for(const x of[-100,100]){for(const sx of[-2.75,2.75])L.push([x+sx,.016,-40,.14,1,176]);}
 L.push([0,.016,-114.75,200,1,.14],[0,.016,-109.25,188,1,.14]);
 // zebra: kampüs çıkışlarının önünde ana yolu kesen yaya geçidi
 for(const x of[-46.5,55.5])for(let i=0;i<6;i++)L.push([x-2.6+i*1.04,.017,48,.55,1,4.2]);
 // dur çizgisi: çıkış yolları ana yola girmeden önce
 for(const x of[-74,74,-46.5,55.5])L.push([x,.017,44.9,4.6,1,.3]);
 inst(PG,W,L,false);
 // oklar: üçgen uçlu düz ok, zemine yatık
 const okG=(()=>{const sh=new THREE.Shape();sh.moveTo(-.18,-1.1);sh.lineTo(.18,-1.1);sh.lineTo(.18,.2);sh.lineTo(.5,.2);sh.lineTo(0,1.1);sh.lineTo(-.5,.2);sh.lineTo(-.18,.2);sh.closePath();const g=new THREE.ShapeGeometry(sh);g.rotateX(-Math.PI/2);return g})();
 const ok=(x,z,yon)=>{const m=new THREE.Mesh(okG,W);m.position.set(x,.018,z);m.rotation.y=yon;m.renderOrder=1;OUT.add(m)};
 ok(-47.6,40,Math.PI);ok(-45.4,40,0);ok(54.4,40,Math.PI);ok(56.6,40,0);
 for(const x of[-30,0,30])ok(x,-27.6,Math.PI/2),ok(x,-25.4,-Math.PI/2),ok(x,18.4,Math.PI/2),ok(x,20.6,-Math.PI/2);
 for(const z of[-12,6])ok(-47.6,z,Math.PI),ok(-45.4,z,0),ok(54.4,z,Math.PI),ok(56.6,z,0)}""")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch24 tamam')
