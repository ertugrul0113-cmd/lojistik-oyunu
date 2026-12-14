# v1.9 mobilya hattı (Bant 3) binası: tesisin kuzeyinde, kampüs büyümesine bağlı (GROW.key).
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("(Math.abs(x)>73&&Math.abs(x)<98&&z>-50&&z<46)||", "(Math.abs(x)>73&&Math.abs(x)<98&&z>-50&&z<46)||(x>-64&&x<-26&&z>-74&&z<-49)||")
R(" if(dn>=2){bina(86,28,", r""" if(S.mobHat){bina(-45,-62,30,13,8,M(0xc8874a,{roughness:.6}),2);const sr=yaz(WH,-45,6.6,-62,30.4,.5,13.4);sr.castShadow=false;
  for(let i=0;i<4;i++)yaz(RD,-57+i*8,1.8,-55.45,3.4,3.4,.1);yaz(AS,-45,.02,-53,30,.04,4)}
 if(dn>=2){bina(86,28,""")
R("key=`${S.donem||0}|${S.suntaHat?1:0}`", "key=`${S.donem||0}|${S.suntaHat?1:0}|${S.mobHat?1:0}`")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch13 tamam')
