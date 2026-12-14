# v0.6: rampa sırası (her mal çıkışı rampasında aynı anda tek araç yüklenir)
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R(" return as.a==='yukleme'?`<b style=\"display:inline;color:#22a06b\">İşi aldın</b> · kamyon tesiste yükleniyor",
  " return as.a==='sira'?`<b style=\"display:inline;color:#22a06b\">İşi aldın</b> · araç rampa sırasında, ${CORE.sure(as.bekle)} bekleyecek · varış ${CORE.sure(as.kalan+y.dur)}`:as.a==='yukleme'?`<b style=\"display:inline;color:#22a06b\">İşi aldın</b> · kamyon tesiste yükleniyor")
R("const as=CORE.asama(y);return as.a==='yukleme'?'yükleniyor'","const as=CORE.asama(y);return as.a==='sira'?'rampa sırasında':as.a==='yukleme'?'yükleniyor'")
# sefer önizlemesi: rampada bekleme
R("function tekHTML(c,km){if(!CORE.hazir)return'';const tk=CORE.teklif(c.k,km);return`",
  "function tekHTML(c,km){if(!CORE.hazir)return'';const tk=CORE.teklif(c.k,km),rb=CORE.rampaBekle();return`${rb>0?`<dt>Rampa sırası</dt><dd class=\"dn\">${CORE.sure(rb)} bekler<small style=\"display:block;color:var(--mut);font-size:11px\">${CORE.S().rampa>=2?'iki rampa da dolu':'tek rampa dolu · tesiste Rampa 2 kurulabilir'}</small></dd>`:''}")
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok6')
