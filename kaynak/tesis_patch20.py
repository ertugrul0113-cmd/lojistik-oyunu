# v3.2 tekstil hattı binası (Bant 5): ana yolun güneyinde, gıda binasının doğusunda mor bina (SEKTOR_RENK.tekstil),
# kapılar yola bakar, çatıda testere dişi ışıklıklar (dokuma salonu), önünde kapalı kasa dorse. Alan x 8…46, z 50…72 ağaçsız.
# Görsel bir iş, oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("(x>-38&&x<2&&z>50&&z<72)||", "(x>-38&&x<2&&z>50&&z<72)||(x>8&&x<46&&z>50&&z<72)||")
R(" if(S.gidaHat){", r""" if(S.tekHat){const TR=M(SEKTOR_RENK.tekstil,{roughness:.6}),x0=27,on=56.5;bina(x0,on+6,30,12,7.5,TR,1);const st=yaz(WH,x0,6.4,on-.06,30.02,.7,.1);st.castShadow=false;
  for(let i=0;i<5;i++){const p=yaz(WIN,x0-12+i*6,8.6,on+6,4.6,1.6,11);p.rotation.z=.5;p.castShadow=false}
  for(let i=0;i<3;i++)yaz(BL,x0-10+i*10,1.9,on-.06,3.6,3.8,.1);
  yaz(AS,x0,.02,on-3.2,30,.04,6.4);yaz(WH,x0+10,2.1,on-3.4,2.5,2.8,6);yaz(AS,x0+10,.55,on-3.4,2.3,.5,5.8)}
 if(S.gidaHat){""")
R("|${S.gidaHat?1:0}`", "|${S.gidaHat?1:0}|${S.tekHat?1:0}`")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch20 tamam')
