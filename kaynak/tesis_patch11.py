# v1.7 madde 17: tesis kartlarının başlığında ürün görseli (tomruk ya da kereste paleti), parent.CORE.urunSvg ile
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R('card.innerHTML=`<div class="hd"><div><small>${s}</small><b>${t}</b></div>',
  'const ug=P&&P.urunSvg?P.urunSvg(i<=1?\'tomruk\':\'kereste\',38):\'\';card.innerHTML=`<div class="hd">${ug?`<span class="ug">${ug}</span>`:\'\'}<div style="flex:1;min-width:0"><small>${s}</small><b>${t}</b></div>')
R('#card .hd{display:flex;justify-content:space-between;gap:8px;align-items:flex-start}',
  '#card .hd{display:flex;justify-content:space-between;gap:8px;align-items:flex-start}#card .hd .ug{flex:none;width:38px;height:38px;border-radius:9px;background:#ffffff14;display:grid;place-items:center}@media (max-height:430px){#card .hd .ug{width:26px;height:26px}#card .hd .ug svg{width:24px;height:24px}}')
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch11 tamam')
