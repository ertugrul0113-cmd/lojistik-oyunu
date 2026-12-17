# v4.9 İkinci kereste bandı (Bant 1B): kurulunca ana binanın kuzeyinde, mobilya binası ile depo arasında kırmızı ek salon
# (x -26…-10, z -68…-56), önünde asfalt ve tomruk yığını; çevre yoluna (z=-50) bakar. Alan ağaçsız.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("||(x>-10&&x<60&&z>-80&&z<-49)||", "||(x>-10&&x<60&&z>-80&&z<-49)||(x>-28&&x<-8&&z>-76&&z<-49)||")
R("|${S.yapiHat?1:0}|${S.metHat?1:0}`;if(key!==GROW.key)", "|${S.yapiHat?1:0}|${S.metHat?1:0}|${S.bant2?1:0}`;if(key!==GROW.key)")
R(" if(S.mobHat){bina(-45,-62,30,13,8,", """ if(S.bant2){const KR=M(SEKTOR_RENK.kereste,{roughness:.55});bina(-18,-62,14,12,8,KR,1);const sr=yaz(WH,-18,6.8,-56,14.2,.7,.12);sr.castShadow=false;
  for(let i=0;i<2;i++)yaz(GR,-22+i*8,1.9,-55.95,3.6,3.8,.1);yaz(AS,-18,.02,-53,14,.04,6);
  const TK=M(0x8a5a32,{roughness:.9});for(let i=0;i<6;i++){const l=new THREE.Mesh(new THREE.CylinderGeometry(.35,.35,5,8),TK);l.rotation.x=Math.PI/2;l.position.set(-25.2+(i%3)*.75,.35+Math.floor(i/3)*.65,-62);l.castShadow=true;g.add(l)}}
 if(S.mobHat){bina(-45,-62,30,13,8,""")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch28 tamam')
