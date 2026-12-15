# v3.7 haritadaki tırlara tekerlek ve stop lambası (eskiden tekerleksiz kutuydu). Görsel bir iş, oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R(" bx(.3*s*2.2,.06,1.1*s*2.2,DARK,0,.04,-.05,g);g.traverse(o=>{if(o.isMesh)o.castShadow=true});SC.add(g);return g}",
  " bx(.3*s*2.2,.06,1.1*s*2.2,DARK,0,.04,-.05,g);\n for(const z of[.38,-.12,-.36])for(const x of[-.12,.12]){const w=new THREE.Mesh(TEKER,TEKM);w.position.set(x,.065,z);g.add(w)}\n bx(.07,.04,.01,TSTOP,-.09,.13,-.5,g);bx(.07,.04,.01,TSTOP,.09,.13,-.5,g);\n g.traverse(o=>{if(o.isMesh)o.castShadow=true});SC.add(g);return g}\nconst TEKER=(()=>{const w=new THREE.CylinderGeometry(.065,.065,.05,12);w.rotateZ(Math.PI/2);return w})(),TEKM=M(0x23282e,{roughness:.7}),TSTOP=new THREE.MeshBasicMaterial({color:0xd8262c});")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch44 tamam')
