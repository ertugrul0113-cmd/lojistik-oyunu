# v1.0: elektrikli tır enerji hesabı: şehir kartında batarya, yol şarjı ve tesiste şarj
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("<dt>Mazot (gidiş-dönüş)</dt><dd class=\"dn\">−₺${fmt(tk.mazot)}</dd><dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot)}</b></dd>`}",
  "${tk.ev?`<dt>Batarya</dt><dd>${fmt(tk.ev.bat)} kWh kullanır${tk.ev.yol>0?` · ${fmt(tk.ev.yol)} kWh eksik`:''}</dd><dt>Yolda hızlı şarj</dt><dd class=\"${tk.ev.yol>0?'dn':''}\">${tk.ev.yol>0?`−₺${fmt(tk.mazot)} · +${CORE.sure(tk.ev.dur)}`:'gerekmez'}</dd><dt>Tesiste yeniden şarj</dt><dd class=\"dn\">~−₺${fmt(tk.ev.tesisTL)} (elektrik faturası)</dd><dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot-tk.ev.tesisTL)}</b></dd>`:`<dt>Mazot (gidiş-dönüş)</dt><dd class=\"dn\">−₺${fmt(tk.mazot)}</dd><dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot)}</b></dd>`}`}")
R("<dt>${y.firma?'Nakliye ücreti':'Mazot'}</dt>","<dt>${y.firma?'Nakliye ücreti':y.ev?'Yolda şarj':'Mazot'}</dt>")
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok9')
