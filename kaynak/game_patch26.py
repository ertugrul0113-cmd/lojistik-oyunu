# v2.3 konteyner kapasitesi gerçek ölçülerle ve 40'lık konteyner navlunları.
# 40 ayak konteyner: tabana 24 euro palet (120x80) sığar, taşıma sınırı ~26 ton.
#  Kereste (~0,7 t/palet): hacim dolar, 24 palet. Sunta (~1,3 t/palet): ağırlık sınırı, 20 palet. Mobilya: hacimli, 12 palet.
#  Gemide bize 5 konteyner yeri: 120 palet kereste, 100 palet sunta ya da 60 palet mobilya.
# Navlunlar 40'lık konteyner fiyatlarına çekildi (Türkiye çıkışlı yaklaşık): İtalya $1.200, Almanya $1.800, İngiltere $2.000,
#  Rusya $1.400, BAE $1.600, ABD $3.400. Zor oyun: konteyner büyüdü ama navlun da gerçek fiyata çıktı, kâr bedavadan artmadı.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("liman:{donem:3,kont:20,", "liman:{donem:3,kont:24,")
for a,b in [("IT',n:'İtalya · Trieste',gun:5,usd:700","IT',n:'İtalya · Trieste',gun:5,usd:1200"),("DE',n:'Almanya · Hamburg',gun:9,usd:950","DE',n:'Almanya · Hamburg',gun:9,usd:1800"),
            ("GB',n:'İngiltere · Felixstowe',gun:10,usd:1100","GB',n:'İngiltere · Felixstowe',gun:10,usd:2000"),("RU',n:'Rusya · Novorossiysk',gun:4,usd:800","RU',n:'Rusya · Novorossiysk',gun:4,usd:1400"),
            ("AE',n:'BAE · Cebel Ali',gun:14,usd:1500","AE',n:'BAE · Cebel Ali',gun:14,usd:1600"),("US',n:'ABD · New York',gun:21,usd:2600","US',n:'ABD · New York',gun:21,usd:3400")]:R(a,b)
R("urun:{kereste:{ad:'Kereste',oran:1,kont:20},sunta:{ad:'Sunta',oran:.8,kont:20,hat:'suntaHat'},mobilya:{ad:'Mobilya',oran:2.6,kont:12,hat:'mobHat'}},",
  "urun:{kereste:{ad:'Kereste',oran:1,kont:24,not:'hacim dolar'},sunta:{ad:'Sunta',oran:.8,kont:20,hat:'suntaHat',not:'ağır, 26 ton sınırı'},mobilya:{ad:'Mobilya',oran:2.6,kont:12,hat:'mobHat',not:'hacimli'}},")
R("konteyneri: ${LD.kont} palet${lu==='mobilya'?' (mobilya hacimli, az sığar)':''}.",
  "konteyneri (40 ayak): ${LD.kont} palet, ${LD.not}. Gemide ${L.gemiKont} konteyner = ${L.gemiKont*LD.kont} palet ${LD.ad.toLocaleLowerCase('tr')}.")
R("${gemiBos(limanKalk(t))}/${L.gemiKont} konteyner yeri boş</dd>", "${gemiBos(limanKalk(t))}/${L.gemiKont} konteyner yeri boş (${gemiBos(limanKalk(t))*LD.kont} palet ${LD.ad.toLocaleLowerCase('tr')})</dd>")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch26 tamam')
