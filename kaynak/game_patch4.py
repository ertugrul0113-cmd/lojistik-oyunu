import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# sol rayda Panel
R(' <button data-s="filo">',' <button data-s="panel"><svg viewBox="0 0 24 24"><path d="M4 18a8 8 0 1 1 16 0"/><path d="m12 18 4-6"/><path d="M4 21h16"/></svg>Panel</button>\n <button data-s="filo">')
R("function goScr(k){closePop();if(k==='tesis'){oyunTesis();return}","function goScr(k){closePop();if(k==='panel'){window.panelAc&&panelAc();return}if(k==='tesis'){oyunTesis();return}")
R("$('#rail').addEventListener('click',e=>{const b=e.target.closest('button[data-s]');if(b)goScr(b.dataset.s)});",
  "$('#rail').addEventListener('click',e=>{const b=e.target.closest('button[data-s]');if(b)goScr(b.dataset.s)});window.goScr=goScr;window.closePop=closePop;")
# kasa kartından panele
R("kasa:()=>CORE.kasaPop(),","kasa:()=>CORE.kasaPop()+'<button onclick=\"panelAc(\\'kar\\')\" style=\"width:100%;margin-top:8px;border:0;border-radius:10px;background:#16191d;color:#fff;font:600 13px Rubik,sans-serif;padding:10px;cursor:pointer\">Kontrol panelinde aç →</button>',")
p=open(d+'panel.html',encoding='utf-8').read()
assert s.count('</body>')==1
s=s.replace('</body>',p+'\n</body>')
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok4')
s=open(d+'oyun/index.html',encoding='utf-8').read()
a='<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
assert s.count(a)==1
s=s.replace(a,a+'\n<meta name="claude:viewport-fit-sides" content="cover">\n<meta name="apple-mobile-web-app-capable" content="yes">')
b="const red=()=>toast('Bu cihaz tam ekrana izin vermiyor. Oyunu telefonun tarayıcısında (Chrome) açarsan tam ekran çalışır.');"
assert s.count(b)==1,'tam'
s=s.replace(b,"const red=()=>toast(/iPhone|iPad|iPod/.test(navigator.userAgent)?'iPhone web sayfalarının tam ekran olmasına izin vermiyor (Apple kısıtlaması). Telefonu yan çevirmen yeterli, oyun ekranı kaplar.':'Bu uygulama tam ekrana izin vermiyor. Bağlantıyı Chrome\\'da açarsan tam ekran çalışabilir.');")
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok4b')
s=open(d+'oyun/index.html',encoding='utf-8').read()
import re
s=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Telefonda yatay oynanan bir lojistik ve üretim strateji oyunu. Oyuncu Tekirdağ\'daki kereste tesisini yönetir, tomruk alır, bandı besler, Türkiye haritasında şehirlere tır gönderip sipariş teslim eder. 3D harita ve tesis görünümü, genel müdür rehberi ve koyu renkli bir kontrol paneli (kâr/zarar, enerji, stok, canlı akış şeması) vardır.">',s,count=1)
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok4c')
