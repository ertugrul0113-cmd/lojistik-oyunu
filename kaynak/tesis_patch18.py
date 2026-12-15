# v3.0 depo binası büyür (2026-12-15): Yönetim'den depo büyütülünce (S.depoSv) kampüsün kuzeyinde, çevre yolunun (z=-50)
# arkasında, mobilya binasının doğusunda depo binası görünür: Orta (400 palet) 24 m, Büyük (1.000) 40 m, Dağıtım merkezi (2.000) 56 m,
# güney yüzünde yükleme kapıları ve çevre yoluna bağlanan asfalt. Gıda binası (sarı) bu alana konmamalı.
# Görsel bir iş, oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# ağaçlar depo alanına girmesin
R("(x>-64&&x<-26&&z>-74&&z<-49)||", "(x>-64&&x<-26&&z>-74&&z<-49)||(x>-10&&x<60&&z>-80&&z<-49)||")
R(" if(dn>=2){bina(86,28,", r""" {const dv=S.depoSv||0;if(dv>=1){const DP=[null,{w:24,dd:12,h:8,k:3},{w:40,dd:14,h:9,k:5},{w:56,dd:16,h:11,k:7}][Math.min(3,dv)],x0=-4+DP.w/2,zc=-58-DP.dd/2,on=-58;
  bina(x0,zc,DP.w,DP.dd,DP.h,WH,1);const sr=yaz(RD,x0,DP.h-1.2,on-.05,DP.w+.02,.9,.1);sr.castShadow=false;
  for(let i=0;i<DP.k;i++){const dx=x0-DP.w/2+(i+.5)*DP.w/DP.k;yaz(BL,dx,1.9,on+.06,3.6,3.8,.1);yaz(GR,dx,.6,on+.9,3.8,1.2,1.6)}
  yaz(AS,x0,.02,-54.5,DP.w,.04,7);
  for(let i=0;i<Math.min(dv,3);i++){const dx=x0-DP.w/2+(i*2+.5)*DP.w/DP.k;yaz(WH,dx,2.1,-55,2.5,2.8,6);yaz(AS,dx,.55,-55,2.3,.5,5.8);yaz(RD,dx,3.2,-52.1,2.52,.5,.06)}}}
 if(dn>=2){bina(86,28,""")
R("key=`${S.donem||0}|${S.suntaHat?1:0}|${S.mobHat?1:0}`", "key=`${S.donem||0}|${S.suntaHat?1:0}|${S.mobHat?1:0}|${S.depoSv||0}`")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch18 tamam')
