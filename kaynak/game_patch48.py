# v4.3 Döviz ve Merkez Bankası: oyuncu "hesabımdaki dolar euroyu, Merkez Bankası'nı, dolar euro kurunu göremiyorum" dedi.
# Banka ekranının başında geniş "piyasa" bölümü: döviz hesabım (€ ve $, ₺ karşılığı, bozdur), kurlar (€ ve $, bugünkü
# değişim, 30 günlük çizgi), Merkez Bankası (politika faizi, açıklanan karar, kredi ve mevduat faizi), döviz nereden gelir
# nereye gider. Üst çubuk kutusunda € ve $ kuru, dokununca genişletilmiş pencere. Miras borcu bankada adıyla görünür,
# çek kırdırma oranı yazımı düzeldi. Arayüz kaynak/v43_doviz.js. Yalnız görünürlük: oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("const api={HIZ,AYAR,carpan:1,on,T,saat,sure,f,gercek,","const api={HIZ,AYAR,carpan:1,on,T,saat,sure,f,gercek,mevFaiz:()=>mevFaiz(),ihracatAcik:()=>ihracatAcik(),")
R("if(d)d.textContent='€'+Math.round((S.doviz||{}).eur||0).toLocaleString('tr-TR')+((S.cekler||[]).some(c=>!c.son)?' · '+(S.cekler||[]).filter(c=>!c.son).length+' çek':'');","")
R("<h3>Kredi ${k.id} · ${k.vade} ay · %${k.faiz}</h3>","<h3>${k.miras?'Miras borcu · faizsiz':`Kredi ${k.id} · ${k.vade} ay · %${k.faiz}`}</h3>")
R("vadeye kalan her ay %${AYAR.cek.kirdirAy*100} kesinti","vadeye kalan her ay %${String(+(AYAR.cek.kirdirAy*100).toFixed(1)).replace('.',',')} kesinti")
js=open(d+'v43_doviz.js',encoding='utf-8').read()
R("</body>","<script>\n"+js+"\n</script>\n</body>")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch48 tamam')
