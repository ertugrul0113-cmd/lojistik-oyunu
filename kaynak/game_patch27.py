# v2.4 depo büyütme: kiralık küçük depo (60 palet, +30 ek raf) → orta (400) → büyük (1.000) → dağıtım merkezi (2.000).
# Her aşama dönem + ciro hedefiyle açılır, kurulum parası ister (yatırım kredisiyle de olur) ve ayda kira/operatör/elektrik
# gideri ekler. Kapasite AYAR.depoKap'a olayUygula'da (komşu depo olayıyla birlikte) yazılır.
# Zor oyun: büyük depo tren ve gemi kapasitesini kullanmayı mümkün kılar ama boş depo her ay para yakar.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("  mobilya:{fiyat:6000000,", """  depoSv:[{ad:'Kiralık küçük depo',kap:60,raf:{kap:30,fiyat:60000,aylik:6000}},
   {ad:'Orta depo',kap:400,fiyat:1800000,aylik:45000,hedef:{donem:1,ciro:6000000}},
   {ad:'Büyük depo',kap:1000,fiyat:4500000,aylik:110000,hedef:{donem:2,ciro:20000000}},
   {ad:'Dağıtım merkezi',kap:2000,fiyat:9000000,aylik:220000,hedef:{donem:3,ciro:50000000}}],
  mobilya:{fiyat:6000000,""")
R("AYAR.depoKap=OB.depo+(S.komsuBit>t?40:0);", "AYAR.depoKap=depoTaban()+(S.komsuBit>t?40:0);")
R("Bitince 60'a iner, fazlası bandı durdurur.", "Bitince ${depoTaban()}'a iner, fazlası bandı durdurur.")
R(" function hedefListe(H){", r""" const DSV=()=>AYAR.depoSv,depoTaban=()=>{const sv=S&&S.depoSv||0;return DSV()[sv].kap+(sv===0&&S&&S.depoRaf?DSV()[0].raf.kap:0)};
 const depoAylik=()=>{const sv=S.depoSv||0;return(sv?DSV()[sv].aylik:0)+(S.depoRaf?DSV()[0].raf.aylik:0)};
 function hedefListe(H){""")
R("{const n=Object.keys(S.temsilci||{}).length;if(n)pl(", "{const a=depoAylik();if(a)pl('kira',-a*dm/(AYAR.ayGun*1440))}\n   {const n=Object.keys(S.temsilci||{}).length;if(n)pl(")
R("...(Object.keys(S.temsilci||{}).length?[[", "...(depoAylik()?[[`Depo (${DSV()[S.depoSv||0].ad}${S.depoRaf?' + ek raf':''}): kira, operatör, elektrik`,depoAylik()]]:[]),...(Object.keys(S.temsilci||{}).length?[[")
R("acik:()=>!!AYAR.bantSv[S.bantSv||1]}};", "acik:()=>!!AYAR.bantSv[S.bantSv||1]},\n  depo:{ad:'Depo büyütme',fiyat:()=>(DSV()[(S.depoSv||0)+1]||{}).fiyat||0,kur:()=>api.depoBuyut(),acik:()=>!!DSV()[(S.depoSv||0)+1]&&hedefListe(DSV()[(S.depoSv||0)+1].hedef).tamam}};")
R("  mobilyaKur(){", r"""  depoRafKur(){const F=DSV()[0].raf;if(S.depoSv||S.depoRaf)return false;if(!api.harca(F.fiyat,'Depo: ek raf sırası (C)','yatirim'))return false;S.depoRaf=1;olayUygula();msg(`Ek raf sırası kuruldu: depo ${depoTaban()} palet. Ayda ₺${f(F.aylik)} elektrik ve bakım.`);kaydet();emit('bant',S.bant);return true},
  depoBuyut(){const n=(S.depoSv||0)+1,D=DSV()[n];if(!D)return false;if(!hedefListe(D.hedef).tamam){msg(`${D.ad} kilitli: önce hedefi tamamla`);return false}
   if(!api.harca(D.fiyat,`${D.ad} genişletmesi`,'yatirim'))return false;S.depoSv=n;S.depoRaf=0;olayUygula();msg(`${D.ad} hazır: ${D.kap} palet. Ayda ₺${f(D.aylik)} kira, forklift operatörleri ve elektrik.`);kaydet();emit('bant',S.bant);return true},
  depoHTML(){const sv=S.depoSv||0,C=DSV()[sv],N=DSV()[sv+1],dol=depoTop(),yuz=Math.round(dol/AYAR.depoKap*100);
   const ust=`<dl><dt>Şu an</dt><dd>${C.ad}</dd><dt>Doluluk</dt><dd class="${yuz>=90?'dn':''}">${dol} / ${AYAR.depoKap} palet · %${yuz}</dd>${depoAylik()?`<dt>Aylık gider</dt><dd>₺${f(depoAylik())}</dd>`:''}</dl>`;
   const raf=sv===0&&!S.depoRaf?`<p>Kiralık binaya bir raf sırası daha sığar: +${C.raf.kap} palet, ₺${f(C.raf.fiyat)} kurulum, ayda ₺${f(C.raf.aylik)}.</p><button class="btn sec" data-y="depoRaf" ${S.kasa>=C.raf.fiyat?'':'disabled'}>Ek raf kur · ₺${f(C.raf.fiyat)}</button>`:'';
   if(!N)return`<div class="tile"><h3>Depo</h3>${ust}<p>En büyük depo aşamasındasın.</p></div>`;
   const h=hedefListe(N.hedef);
   return`<div class="tile"><h3>Depo</h3>${ust}${raf}<p style="margin-top:10px"><b>Sonraki: ${N.ad}</b> · ${N.kap} palet. Kurulum ₺${f(N.fiyat)}, ayda ₺${f(N.aylik)} (kira, operatör, elektrik). Tren 120 palet, gemi 5 konteyner için büyük depo gerekir; boş depo da her ay para yakar.</p>
    <ul class="goal">${h.r.map(x=>`<li class="${x.v>=x.h?'ok':''}">${x.ad}${x.h>=1e5?` (%${Math.floor(Math.min(1,x.v/x.h)*100)})`:` (${Math.min(x.v,x.h)}/${x.h})`}</li>`).join('')}</ul>
    <button class="btn" data-y="depoBuyut" ${h.tamam&&S.kasa>=N.fiyat?'':'disabled'}>${h.tamam?`Büyüt · ₺${f(N.fiyat)}`:'Hedef tamamlanınca açılır'}</button>${h.tamam?yatButon('depo'):''}</div>`},
  mobilyaKur(){""")
R("+api.suntaHTML()+api.mobilyaHTML()}", "+api.depoHTML()+api.suntaHTML()+api.mobilyaHTML()}")
R("if(b.dataset.y==='mobilya')CORE.mobilyaKur();", "if(b.dataset.y==='mobilya')CORE.mobilyaKur();if(b.dataset.y==='depoRaf')CORE.depoRafKur();if(b.dataset.y==='depoBuyut')CORE.depoBuyut();")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch27 tamam')
