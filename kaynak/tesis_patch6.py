# v0.6: rampa sırası ve Rampa 2 kaydı (çekirdekte tutulur, yeniden açılınca kaybolmaz)
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("if(P){if(!P.harca(40000,'Mal çıkışı rampası 2'))return}","if(P){if(!((P.S().rampa||1)>=2)&&!P.rampaKur())return}")
R("<dt>Kasa</dt><dd>₺${kasa.toLocaleString('tr-TR')}</dd><dt>Ek gider</dt><dd>1 forklift operatörü</dd></dl><p>Kurulunca ikinci tır da yanaşır, aynı anda 2 tır yüklenir.</p>",
  "<dt>Kasa</dt><dd>₺${(P?P.S().kasa:kasa).toLocaleString('tr-TR')}</dd><dt>Ek gider</dt><dd>1 forklift operatörü${P?` · ₺${P.f(P.AYAR.rampaMaas)}/ay`:''}</dd></dl><p>Kurulunca ikinci tır da yanaşır, aynı anda 2 tır yüklenir.${P?' Şimdi tek rampa var: ikinci araç birincinin yüklemesi bitene kadar sırada bekler.':''}</p>")
R("b.onclick=()=>{buildRamp2();$('#kasa').textContent='₺'+kasa.toLocaleString('tr-TR');rampCard('r2out')}","b.onclick=()=>{buildRamp2();if(!P)$('#kasa').textContent='₺'+kasa.toLocaleString('tr-TR');rampCard('r2out')}")
R(" if(as.a==='yukleme'){S.load=as.n;S.state=`Yükleniyor → ${y.n} · ${P.sure(as.kalan)} sonra çıkış`}",
  " if(as.a==='sira'){S.load=0;S.state=`Sırada → ${y.n} · ${P.sure(as.bekle)}`}else if(as.a==='yukleme'){S.load=as.n;S.state=`Yükleniyor → ${y.n} · ${P.sure(as.kalan)} sonra çıkış`}")
R("<span>${as.a==='yukleme'?'Rampada yükleniyor'","<span>${as.a==='sira'?'Rampa sırasında · '+P.sure(as.bekle):as.a==='yukleme'?'Rampada yükleniyor'")
# kayıtta Rampa 2 varsa açılışta kurulu gelir
R(" yatGoster();\n const b=$('#geri');"," yatGoster();if((P.S().rampa||1)>=2)buildRamp2();\n const b=$('#geri');")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s);print('t6')
