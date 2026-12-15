# v3.4 yapı (Bant 7) ve metal (Bant 8) binaları, ana yolun güneyinde doğuda.
#  Yapı: turuncu bina (x 54…78, z 56,5…68,5), batısında çimento silosu, önünde gri briket paletleri, açık kasa dorse.
#  Metal: koyu gri bina arka sırada (x 57…83, z 78…90), önünde sac bobinleri ve profil yüklü açık kasa dorse;
#  batıda x=51 boyunca ana yoldan inen asfalt yol. Alan x 46…90, z 50…96 ağaçsız. Görsel bir iş, oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("(x>-74&&x<-34&&z>50&&z<72)||", "(x>-74&&x<-34&&z>50&&z<72)||(x>46&&x<90&&z>50&&z<96)||")
R(" if(S.kimHat){const KR=", r""" if(S.yapiHat||S.metHat){yaz(AS,51,.02,66,5,.04,36)}
 if(S.yapiHat){const YR=M(SEKTOR_RENK.yapi,{roughness:.6}),x0=66,on=56.5;bina(x0,on+6,24,12,8,YR,1);const st=yaz(WH,x0,6.9,on-.06,24.02,.7,.1);st.castShadow=false;
  for(let i=0;i<2;i++)yaz(GR,x0-5+i*10,2.1,on-.06,4.2,4.2,.1);
  const SL=M(0xc9ced3,{roughness:.45,metalness:.3});for(let i=0;i<2;i++){const c=new THREE.Mesh(new THREE.CylinderGeometry(1.8,1.8,12,16),SL);c.position.set(x0-15.5,8,on+3+i*5);c.castShadow=true;g.add(c);
   const k=new THREE.Mesh(new THREE.ConeGeometry(1.8,2.5,16),SL);k.position.set(x0-15.5,1,on+3+i*5);k.rotation.x=Math.PI;g.add(k)}
  yaz(AS,x0,.02,on-3.4,28,.04,6.4);const BR=M(0xb9bcc0,{roughness:.95}),PL=M(0xa8702f,{roughness:.9});
  for(let i=0;i<6;i++)for(let j=0;j<2;j++){const px=x0-11+i*2.2,pz=on-5.4+j*1.8;yaz(PL,px,.1,pz,1.6,.2,1.4);yaz(BR,px,.75,pz,1.5,1.1,1.3)}
  yaz(M(0x8a949e,{roughness:.6,metalness:.4}),x0+8,.75,on-3.4,2.5,.3,9);for(let i=0;i<4;i++){yaz(PL,x0+8,1,on-6.6+i*2.2,1.6,.2,1.4);yaz(BR,x0+8,1.6,on-6.6+i*2.2,1.5,1,1.3)}}
 if(S.metHat){const MR=M(SEKTOR_RENK.metal,{roughness:.5,metalness:.3}),x0=70,on=78;bina(x0,on+6,26,12,9,MR,1);const st=yaz(M(0xf08c1a,{roughness:.5}),x0,7.9,on-.06,26.02,.6,.1);st.castShadow=false;
  for(let i=0;i<3;i++)yaz(GR,x0-8+i*8,2.3,on-.06,4.4,4.6,.1);
  for(let i=0;i<4;i++){const c=yaz(M(0xeef1f4,{roughness:.4}),x0-9+i*6,9.4,on+6,1.2,.8,12.4);c.castShadow=false}
  yaz(AS,x0-2,.02,on-3,32,.04,6);yaz(AS,(51+x0-18)/2,.02,on-3,x0-18-51+2.5,.04,6);
  const CO=M(0x9aa3ad,{roughness:.35,metalness:.7});for(let i=0;i<4;i++){const b=new THREE.Mesh(new THREE.CylinderGeometry(1.1,1.1,1.3,18),CO);b.rotation.x=Math.PI/2;b.position.set(x0+15.5,1.1,on+1.5+i*2.6);b.castShadow=true;g.add(b)}
  yaz(M(0x8a949e,{roughness:.6,metalness:.4}),x0-6,.75,on-3.2,2.5,.3,11);const PR=M(0x5f6872,{roughness:.4,metalness:.6});for(let i=0;i<3;i++)yaz(PR,x0-6,1.05+i*.3,on-3.2,2.2,.25,10.6)}
 if(S.kimHat){const KR=""")
R("|${S.kimHat?1:0}`", "|${S.kimHat?1:0}|${S.yapiHat?1:0}|${S.metHat?1:0}`")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch22 tamam')
