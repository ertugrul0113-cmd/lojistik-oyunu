# v4.2 Terminal: oyuncu "tren, uçak, gemi teslimatı belli değil, sadece bir tuş ve süre çıkıyor" dedi.
# Kalkış panosu, gönderirken sevkiyat planı (rota, yetişir mi, maliyet, kâr, tırla karşılaştırma), canlı takip kartı
# (durak çizgisi, ilerleyen araç, seyir defteri, gecikme yolda ortaya çıkar), haritada 🚆/✈️/🚢 göstergesi,
# kalkış ve varış haberleri, yolda kararlar (tren: hat bakımı, vagon arızası; uçak: X-ray, sis; gemi: fırtına, gümrük).
# Arayüz kodu kaynak/v42_terminal.js. ZOR OYUN: plan yalnız var olan sayıları gösterir; kararlar ya süre ya para ister (zorlaştırır).
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("S.term.push({id:Date.now()+Math.random(),mod:'liman',k:u.k,n:u.n,adet:tk.kont,urun:tk.ur,kalk:tk.kalk,varis:tk.varis+(gec?3*1440:0),eur:tk.eur,gec});",
  "S.term.push({id:Date.now()+Math.random(),mod:'liman',k:u.k,n:u.n,adet:tk.kont,urun:tk.ur,kalk:tk.kalk,varis:tk.varis+(gec?3*1440:0),eur:tk.eur,gec,varis0:tk.varis,gon:T(),gider:tk.gider});")
R("S.term.push({id:Date.now()+Math.random(),mod:m,k:o.k,n:o.n,sip:o.id,adet:tk.adet,fiyat:o.fiyat,urun:o.urun||'kereste',kalk:tk.kalk,varis:tk.varis+(gec?1440:0),gec});",
  "S.term.push({id:Date.now()+Math.random(),mod:m,k:o.k,n:o.n,sip:o.id,adet:tk.adet,fiyat:o.fiyat,urun:o.urun||'kereste',kalk:tk.kalk,varis:tk.varis+(gec?1440:0),gec,varis0:tk.varis,gon:T(),ucret:tk.ucret,km:tk.km});")
R("for(const x of (S.term||[]))if(t>=x.kalk){x.kalk-=dk;x.varis-=dk;n++}",
  "for(const x of (S.term||[]))if(t>=x.kalk){x.kalk-=dk;x.varis-=dk;if(x.varis0)x.varis0-=dk;if(x.gon)x.gon-=dk;if(x.karar){x.karar.at-=dk;x.karar.son-=dk}for(const l of (x.log||[]))l.t-=dk;n++}")
R("if(t<x.varis)continue;S.term=S.term.filter(z=>z!==x);","if(t<x.varis)continue;S.term=S.term.filter(z=>z!==x);duy('termVaris',x);")
R("const api={HIZ,AYAR,carpan:1,on,T,saat,sure,f,gercek,","const api={HIZ,AYAR,carpan:1,on,T,saat,sure,f,gercek,garKalk,havaKalk,limanKalk,")
js=open(d+'v42_terminal.js',encoding='utf-8').read()
R("</body>","<script>\n"+js+"\n</script>\n</body>")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch47 tamam')
