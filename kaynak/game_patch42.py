# v3.4 denge (2026-12-15): dönem ve hat hedefleri yükseldi.
#  Bot ölçümü (sim_bot.js, dikkatli oyuncu, 1 yıl): eski hedeflerle Bölge 21., Ulusal 64., İhracatçı 112. gün; ciro hedefi bağlayıcıydı.
#  Bant 28 palet/vardiya olunca hedefler hafif kalmıştı. ZOR OYUN: hedef ~2 kat; her yeni hat bir öncekinden sonra açılır,
#  Ulusal dönemine geçer geçmez bütün hatlar birden açılmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# dönemler
R("{ad:'Bölge firması',hedef:{teslim:40,ciro:4000000,itibar:55}", "{ad:'Bölge firması',hedef:{teslim:100,ciro:9000000,itibar:55}")
R("{ad:'Ulusal firma',hedef:{teslim:120,ciro:15000000,itibar:65,tir:3}", "{ad:'Ulusal firma',hedef:{teslim:300,ciro:35000000,itibar:65,tir:3}")
R("{ad:'İhracatçı',hedef:{teslim:250,ciro:40000000,itibar:75}", "{ad:'İhracatçı',hedef:{teslim:700,ciro:120000000,itibar:75}")
# hatlar sırayla açılır
R("sunta:{fiyat:3500000,maas:85000,kw:45,palet:8,talasPalet:1.2,tutkal:900,talasUret:.6,silo:60,talasAl:{ton:20,fiyat:30000},oran:.35,fiyatOran:.8,hedef:{donem:1,ciro:6000000}}",
  "sunta:{fiyat:3500000,maas:85000,kw:45,palet:8,talasPalet:1.2,tutkal:900,talasUret:.6,silo:60,talasAl:{ton:20,fiyat:30000},oran:.35,fiyatOran:.8,hedef:{donem:1,ciro:14000000}}")
R("adetler:[4,5,6,6,8],hedef:{donem:2,ciro:15000000}}", "adetler:[4,5,6,6,8],hedef:{donem:2,ciro:45000000}}")
R("hedef:{donem:2,ciro:12000000,frigo:1}}", "hedef:{donem:2,ciro:50000000,frigo:1}}")
R("outletFiyat:3000,hedef:{donem:2,ciro:18000000}}", "outletFiyat:3000,hedef:{donem:2,ciro:60000000}}")
R("hedef:{donem:2,sunta:1,ciro:20000000}}", "hedef:{donem:2,sunta:1,ciro:70000000}}")
R("cekRisk:[.08,.15,.25],hedef:{donem:2,ciro:50000000}}", "cekRisk:[.08,.15,.25],hedef:{donem:2,ciro:80000000}}")
R("adetler:[6,8,10,12,16],hedef:{donem:3,ciro:90000000}}", "adetler:[6,8,10,12,16],hedef:{donem:3,ciro:160000000}}")
# depo
R("{ad:'Orta depo',kap:400,fiyat:1800000,aylik:45000,hedef:{donem:1,ciro:6000000}}", "{ad:'Orta depo',kap:400,fiyat:1800000,aylik:45000,hedef:{donem:1,ciro:12000000}}")
R("{ad:'Büyük depo',kap:1000,fiyat:4500000,aylik:110000,hedef:{donem:2,ciro:20000000}}", "{ad:'Büyük depo',kap:1000,fiyat:4500000,aylik:110000,hedef:{donem:2,ciro:40000000}}")
R("{ad:'Dağıtım merkezi',kap:2000,fiyat:9000000,aylik:220000,hedef:{donem:3,ciro:50000000}}", "{ad:'Dağıtım merkezi',kap:2000,fiyat:9000000,aylik:220000,hedef:{donem:3,ciro:120000000}}")
# bant seviyesi
R("{palet:39,fiyat:3000000,maas:30000,kw:14,hedef:{teslim:30}},{palet:50,fiyat:5000000,maas:30000,kw:14,hedef:{teslim:60,ciro:5000000}}",
  "{palet:39,fiyat:3000000,maas:30000,kw:14,hedef:{teslim:60}},{palet:50,fiyat:5000000,maas:30000,kw:14,hedef:{teslim:150,ciro:15000000}}")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch42 tamam')
