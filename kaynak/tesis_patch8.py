# v1.2: tesis sahnesinde dönen tır, boş dönüşün hızlanmasına göre tesise girer
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("return !y||P.T()>=y.t0+2*y.dur-4}", "if(!y)return true;const as=P.asama(y);return as.a==='donus'&&as.kalan<=4}")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s);print('t8')
