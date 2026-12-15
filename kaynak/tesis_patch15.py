# v2.2 her üretim tesisi kendi renginde (bütün sektörler Tekirdağ kampüsünde kurulur).
# Kereste (ana bina, Bant 1) beyaz-kırmızı: şirket rengi. Sunta salonu (Bant 2) yeşil, mobilya binası (Bant 3) ahşap kahverengi.
# İleride gelecek sektörlerin renkleri SEKTOR_RENK listesinde: gıda sarı, tekstil mor, kimya mavi, yapı turuncu, metal koyu gri.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("function buyume(dt){", "const SEKTOR_RENK={kereste:0xe3141b,sunta:0x2f9e5b,mobilya:0xc8874a,gida:0xf2b51d,tekstil:0x7b4fc9,kimya:0x2f7fd0,yapi:0xe2732a,metal:0x4a5568};\nfunction buyume(dt){")
R("bina(86,-22,16,28,9,WH,2);const sr=yaz(RD,86,7.6,-22,16.4,.6,28.4);",
  "bina(86,-22,16,28,9,M(SEKTOR_RENK.sunta,{roughness:.6}),2);const sr=yaz(WH,86,7.6,-22,16.4,.6,28.4);")
R("bina(-45,-62,30,13,8,M(0xc8874a,{roughness:.6}),2);", "bina(-45,-62,30,13,8,M(SEKTOR_RENK.mobilya,{roughness:.6}),2);")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch15 tamam')
