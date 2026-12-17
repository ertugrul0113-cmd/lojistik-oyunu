# v4.6 Kurumlar vergisi (oyuncu istedi).
# - Ay sonunda, banka ödemesiyle birlikte o ayın kârının %25'i (AYAR.vergi.oran). Kâr = günlük kâr/zarar
#   tablosundaki gelir − gider (vergi kalemi hariç). Yatırım, stok, kredi anaparası kâr/zarara yazılmadığı için
#   matrahı düşürmez (amortisman yok, basit tutuldu).
# - Zarar eden ay vergi yok; zarar devreder (S.vergiDevir) ve sonraki ayların kârından düşülür.
# - Ay içinde muhasebe ve kasa penceresinde "şimdiye kadar" tahmini görünür. Kategori 'vergi' (gider).
# ZOR OYUN: oyunu zorlaştırır; kârlı ayların sonunda nakit çıkışı büyür.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("  ayGun:30, hedefPalet:10, haftaGun:7,","  ayGun:30, hedefPalet:10, haftaGun:7, vergi:{oran:.25}, // v4.6 kurumlar vergisi, ay sonu")
R(" function hedefListe(H){",
r""" function vergiKar(ab){const son=Math.min(ZG().d,ab+AYAR.ayGun-1);let k=0;for(let g_=ab;g_<=son;g_++){const g=S.ist[g_];if(!g)continue;for(const c in g.gel)k+=g.gel[c];for(const c in g.gid)if(c!=='vergi')k-=g.gid[c]}return Math.round(k)}
 function vergiKalem(ab){const k=vergiKar(ab),dv=S.vergiDevir||0,m=Math.max(0,k-dv),v=Math.round(m*AYAR.vergi.oran);if(v<1)return[];return[[`Kurumlar vergisi %${Math.round(AYAR.vergi.oran*100)} (ay kârı ₺${f(k)}${dv?`, devreden zarar ₺${f(Math.min(dv,k))} düşüldü`:''})`,v,'vergi']]}
 function vergiKapat(ab){const k=vergiKar(ab),dv=S.vergiDevir||0;S.vergiDevir=k<0?dv-k:Math.max(0,dv-k);S.vergiSon={ab,kar:k}}
 function hedefListe(H){""")
R("...bankaKalem(ab||ayBasi(ZG().d))]},","...bankaKalem(ab||ayBasi(ZG().d)),...vergiKalem(ab||ayBasi(ZG().d))]},")
R("S.fatura.tas={};bankaAySonu();","vergiKapat(dayN-AYAR.ayGun);S.fatura.tas={};bankaAySonu();")
R("if(top)msg(`Ay sonu banka ödemesi: −₺${f(top)}`)","if(top)msg(`Ay sonu banka ve vergi ödemesi: −₺${f(top)}`)")
R("KAT:{ihale:","KAT:{vergi:'Kurumlar vergisi',ihale:")
R("const KRENK={ihale:","const KRENK={vergi:'#f08a8a',ihale:")
R("${OY.banka?`<p class=\"muhB\">Banka · ay sonu, ${OY.bankaGun} gün sonra <b>−${r(OY.banka)}</b></p>",
  "${OY.banka?`<p class=\"muhB\">Ay sonu: banka ve vergi, ${OY.bankaGun} gün sonra <b>−${r(OY.banka)}</b></p>")
R("Kredi taksitleri ve faiz ay sonunda.</p>`}",
  "Kredi taksitleri, faiz ve kurumlar vergisi (ayın kârının %${Math.round(AYAR.vergi.oran*100)}'i, şimdiye kadarki kâra göre tahmin) ay sonunda.${S.vergiDevir?` Devreden zarar: ₺${f(S.vergiDevir)}.`:''}</p>`}")
R("(OY.banka?`<b class=\"t\">Banka · ay sonu (${OY.bankaGun} gün sonra)</b>","(OY.banka?`<b class=\"t\">Ay sonu: banka ve vergi (${OY.bankaGun} gün sonra)</b>")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch51 tamam')
