# v3.1 gıda hattı binası (Bant 4): ana yolun (z=48) güneyinde, iki komşu bina arasında, kapıları yola bakan sarı bina
# (SEKTOR_RENK.gida), çatıda soğutma üniteleri, önünde süt tankeri ve asfalt. Alan x −38…2, z 50…72 ağaçsız.
# Görsel bir iş, oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("(x>-10&&x<60&&z>-80&&z<-49)||", "(x>-10&&x<60&&z>-80&&z<-49)||(x>-38&&x<2&&z>50&&z<72)||")
R(" if(dn>=2){bina(86,28,", r""" if(S.gidaHat){const SR=M(SEKTOR_RENK.gida,{roughness:.6}),x0=-18,on=56.5;bina(x0,on+6,28,12,8,SR,1);const st=yaz(WH,x0,6.9,on-.06,28.02,.8,.1);st.castShadow=false;
  for(let i=0;i<3;i++){yaz(BL,x0-9+i*9,1.9,on-.06,3.6,3.8,.1);yaz(GR,x0-6+i*6,8.9,on+6,2.6,1.4,2.6)}
  yaz(AS,x0,.02,on-3.2,28,.04,6.4);
  const tk=new THREE.Mesh(new THREE.CylinderGeometry(1.25,1.25,6.5,16),M(0xdfe4e8,{roughness:.3,metalness:.5}));tk.rotation.x=Math.PI/2;tk.position.set(x0+11,2,on-4);tk.castShadow=true;g.add(tk);yaz(BL,x0+11,1.6,on-8.1,2.4,2.4,2)}
 if(dn>=2){bina(86,28,""")
R("|${S.depoSv||0}`", "|${S.depoSv||0}|${S.gidaHat?1:0}`")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch19 tamam')
