# v3.3 kimya hattı binası (Bant 6): ana yolun güneyinde, gıda binasının batısında mavi bina (SEKTOR_RENK.kimya),
# yanında üç dikey tank ve boru köprüsü, önünde tenteli dorse; kapıda turuncu tehlike levhası. Alan x −74…−34, z 50…72 ağaçsız.
# Görsel bir iş, oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("(x>8&&x<46&&z>50&&z<72)||", "(x>8&&x<46&&z>50&&z<72)||(x>-74&&x<-34&&z>50&&z<72)||")
R(" if(S.tekHat){", r""" if(S.kimHat){const KR=M(SEKTOR_RENK.kimya,{roughness:.55}),x0=-58,on=56.5;bina(x0,on+6,24,12,7,KR,1);const st=yaz(WH,x0,5.9,on-.06,24.02,.7,.1);st.castShadow=false;
  for(let i=0;i<2;i++)yaz(BL,x0-6+i*12,1.9,on-.06,3.6,3.8,.1);
  {const lv=yaz(M(0xf08c1a,{roughness:.5}),x0,4.4,on-.08,1.2,1.2,.06);lv.rotation.z=Math.PI/4;lv.castShadow=false}
  const TM=M(0xe8ecef,{roughness:.35,metalness:.4});for(let i=0;i<3;i++){const t=new THREE.Mesh(new THREE.CylinderGeometry(1.6,1.6,9,16),TM);t.position.set(x0+15.5,4.5,on+1.5+i*4.2);t.castShadow=true;g.add(t);
   const k=new THREE.Mesh(new THREE.CylinderGeometry(1.7,1.7,.3,16),KR);k.position.set(x0+15.5,9.1,on+1.5+i*4.2);g.add(k)}
  yaz(M(0x8a949e,{roughness:.5,metalness:.5}),x0+13,7.6,on+5.7,3,.35,.35);yaz(M(0x8a949e,{roughness:.5,metalness:.5}),x0+15.5,7.6,on+5.7,.35,.35,9);
  yaz(AS,x0+2,.02,on-3.2,30,.04,6.4);yaz(M(0xd9dde2,{roughness:.7}),x0-6,2.1,on-3.4,2.5,2.8,6);yaz(AS,x0-6,.55,on-3.4,2.3,.5,5.8)}
 if(S.tekHat){""")
R("|${S.tekHat?1:0}`", "|${S.tekHat?1:0}|${S.kimHat?1:0}`")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch21 tamam')
