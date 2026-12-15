# v3.4 görsel yuvaları: gorsel/liste.json'da adı geçen resim varsa ürün görseli SVG yerine o resimle çizilir.
#  Dosyalar: gorsel/urun-<ad>.webp (ad: kereste, tomruk, mobilya, kagit, tekstil, ambalaj, seramik, gida, sunta, kimya, yapi, metal).
#  Liste yoksa ya da resim açılmazsa eski SVG çizimi kalır. Higgsfield gibi bir siteden çıkan resimler buraya konur.
#  Görsel bir iş, oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("function urunSvg(tur,px){const k=URUN_CIZ[tur]?tur:'ambalaj';return`",
  "const GORSEL_AD={kereste:'kereste',tomruk:'tomruk',mobilya:'mobilya','kâğıt':'kagit',tekstil:'tekstil',ambalaj:'ambalaj',seramik:'seramik','gıda':'gida',sunta:'sunta',kimya:'kimya','yapı':'yapi',metal:'metal'};window.GORSEL=window.GORSEL||{};\n"
  "fetch('gorsel/liste.json',{cache:'no-cache'}).then(r=>r.ok?r.json():[]).then(l=>{for(const x of l)window.GORSEL[x]=1}).catch(()=>{});\n"
  "function urunSvg(tur,px){const k=URUN_CIZ[tur]?tur:'ambalaj',g=GORSEL_AD[tur];if(g&&window.GORSEL['urun-'+g])return`<img class=\"urunG\" src=\"gorsel/urun-${g}.webp\" width=\"${px||40}\" height=\"${px||40}\" alt=\"\" style=\"object-fit:contain\" onerror=\"delete window.GORSEL['urun-${g}']\">`;return`")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch41 tamam')
