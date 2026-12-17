# v4.9 İkinci kereste bandı (Bant 1B): fabrikanın içinde, zeminde "BANT 2" diye ayrılmış yerde (z 1,4…2,8) Bant 1'in aynısı.
# Kurulunca (S.bant2) görünür ve kesikli "BANT 2" çerçevesi kalkar; bant 1B çalışırken (S.bant2B) bant, testere ve kütükler döner.
# (İlk sürümde dışarıda ayrı bina vardı; oyuncu fabrikanın içinde istedi, kaldırıldı.)
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("p.position.set((x0+x1)/2,.025,(z0+z1)/2);INS.add(p)}\ndashRect(-5.5,1.4,4.8,2.8,'BANT 2');",
  "p.position.set((x0+x1)/2,.025,(z0+z1)/2);INS.add(p);return[l,p]}\nconst B2YER=dashRect(-5.5,1.4,4.8,2.8,'BANT 2');")
R("// workers\nconst workers=[];", r"""// ikinci kereste bandı (Bant 1B): BANT 2 yerinde, Bant 1'in aynısı
const B2Z=2.1,B2=new THREE.Group();B2.visible=false;INS.add(B2);const b2T=beltT.clone();b2T.needsUpdate=true;const b2Items=[];let b2Spawn=1.7;
bx(10.4,.22,1.2,frameM,-.35,BY-.12,B2Z,B2);{const b=new THREE.Mesh(new THREE.PlaneGeometry(10.3,1),std({map:b2T,roughness:.8}));b.rotation.x=-Math.PI/2;b.position.set(-.35,BY,B2Z);b.receiveShadow=true;B2.add(b)}
for(let x=-5.2;x<=4.6;x+=1.6)for(const z of[-.5,.5])bx(.1,BY-.2,.1,steel,x,(BY-.2)/2,B2Z+z,B2);
bx(10.4,.06,.06,std({color:0xffc21a}),-.35,BY+.12,B2Z-.62,B2);bx(10.4,.06,.06,std({color:0xffc21a}),-.35,BY+.12,B2Z+.62,B2);
const saw2=new THREE.Group();saw2.position.set(-1.5,0,B2Z);B2.add(saw2);
bx(1.6,1.6,1.9,std({color:0xf5b40f,roughness:.45}),0,BY+.95,0,saw2);bx(1.64,.2,1.94,blk,0,BY+1.8,0,saw2);
const disc2=mesh(new THREE.CylinderGeometry(.55,.55,.04,32),steel,-.85,BY+.3,0,saw2);disc2.rotation.x=Math.PI/2;
const lamp2=new THREE.MeshBasicMaterial({color:0x2bd46b});mesh(new THREE.CylinderGeometry(.09,.09,.16,12),lamp2,.6,BY+2.02,.7,saw2);
bx(.6,1.1,.3,std({color:0x3b4658}),.1,BY+.2,1.2,saw2);bx(.4,.25,.02,scr,.1,BY+.55,1.36,saw2);
{const t=textPlane('BANT 1B',1.5,.32,'#111','#f5b40f',120);t.position.set(0,BY+1.5,.96);saw2.add(t)}
{const pg=new THREE.Group();pg.position.set(6.1,0,B2Z);B2.add(pg);bx(1.1,.14,1.1,std({color:0xa8845a,roughness:.8}),0,.07,0,pg);for(let k=0;k<3;k++)bx(1.06,.18,1.06,std({map:plankT,roughness:.7}),0,.23+k*.18,0,pg)}
function b2Sim(dt){const S=P&&P.S(),var_=!!(S&&S.bant2);if(B2.visible!==var_){B2.visible=var_;B2YER.forEach(o=>o.visible=!var_)}if(!var_)return;
 const k=powerOK()&&S.bant2B==='calisiyor'?dt:0;b2T.offset.x-=k*.9*24/10.3;disc2.rotation.y+=k*20;lamp2.color.setHex(k?(Math.sin(T*4)>0?0x2bd46b:0x0e4a24):0xffc21a);
 b2Spawn+=k;if(b2Spawn>3.4){b2Spawn=0;b2Items.push({m:mesh(logOn,logMats,-5.6,BY+.25,B2Z,B2),kind:'log'})}
 for(let i=b2Items.length-1;i>=0;i--){const it=b2Items[i];it.m.position.x+=k*.9;
  if(it.kind==='log'&&it.m.position.x>-2.1){B2.remove(it.m);b2Items.splice(i,1);[0,.9].forEach(off=>b2Items.push({m:bx(1.2,.12,.5,plM,-.8-off,BY+.06,B2Z,B2),kind:'pl'}))}
  else if(it.kind==='pl'&&it.m.position.x>5.1){B2.remove(it.m);b2Items.splice(i,1)}}}
// workers
const workers=[];""")
R("worker(-3.6,-2.75,0);worker(.4,-.3,Math.PI);worker(3.6,-.3,Math.PI);", "worker(-3.6,-2.75,0);worker(.4,-.3,Math.PI);worker(3.6,-.3,Math.PI);{const w=worker(.4,3.25,Math.PI);B2.attach(w)}")
R(" disc.rotation.y+=bdt*20;", " b2Sim(dt);disc.rotation.y+=bdt*20;")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch28 tamam')
