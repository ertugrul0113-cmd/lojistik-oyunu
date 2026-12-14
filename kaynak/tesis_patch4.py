import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("['Mal çıkışı',()=>goStep(5)]]","['Mal çıkışı',()=>goStep(5)],['Kontrol paneli',()=>parent.panelAc&&parent.panelAc('akis')]]")
R("document.querySelectorAll('#flow button').forEach(b=>b.onclick=()=>goStep(+b.dataset.s));","document.querySelectorAll('#flow button').forEach(b=>b.onclick=()=>goStep(+b.dataset.s));window.tesisAdim=goStep;")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s);print('t4')
