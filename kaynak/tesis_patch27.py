# v4.7 Oyuncu notu: bant seviyesini yükseltecek yer bulunmuyordu (kart yalnız akış listesinde 3. adımdaydı).
# - Dış görünümde sağ panelde "⚙️ Bant · seviye N ＋" düğmesi; içeride de var. Dokununca bant kartı açılır (yükselt düğmesi orada).
# - Ana binanın üstünde dokunulabilir "3 Üretim bandı · seviye N/3 · X palet/vardiya ＋" etiketi; yükseltme hazırsa ＋ yeşil yanıp söner.
# - İçerideki eski sabit "Bant 1 · testere · 3 işçi · 20 kereste/sa" yazısı gerçek seviyeyi gösterir ve dokunulabilir.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("const btns=mode==='out'&&P?[['Enerji ve mazot',()=>goRes('en')],['Fabrikaya gir',()=>iceGir(),'main']]",
  "const btns=mode==='out'&&P?[[bantBtnYaz(),()=>bantAc(),'bantB'],['Enerji ve mazot',()=>goRes('en')],['Fabrikaya gir',()=>iceGir(),'main']]")
R(":[depoBak?['Yükleme rampaları',rampaBak]:['Depo içine gir',()=>{depoBak=true;goStep(4);buildBar()}],['Dışarı çık'",
  ":[...(P?[[bantBtnYaz(),()=>bantAc(),'bantB']]:[]),depoBak?['Yükleme rampaları',rampaBak]:['Depo içine gir',()=>{depoBak=true;goStep(4);buildBar()}],['Dışarı çık'")
R("addLabel(INS,'<b>3</b>Bant 1 · testere<small>3 işçi · 20 kereste/sa</small>',v=>v.set(-1.5,3.7,BZ));",
  "addLabel(INS,P?'<b>3</b>Bant 1 · testere<small class=\"lbtY\">—</small><i class=\"lbtP\">＋</i>':'<b>3</b>Bant 1 · testere<small>3 işçi · 20 kereste/sa</small>',v=>v.set(-1.5,3.7,BZ)).el.classList.add('lbtL');\n"
  "if(P)addLabel(OUT,'<b>3</b>Üretim bandı<small class=\"lbtY\">—</small><i class=\"lbtP\">＋</i>',v=>v.set(-4,9.2,1.5)).el.classList.add('lbtL');\n"
  "function bantDurum(){const S=P.S(),A=P.AYAR,n=S.bantSv||1,L=A.bantSv[n],ok=!!L&&P.hedefListe(L.hedef).tamam;return{n,max:A.bantSv.length,palet:A.bantPaletVardiya,L,ok,para:ok&&S.kasa>=L.fiyat}}\n"
  "function bantBtnYaz(){if(!P)return'';const b=bantDurum();return b.L?`⚙️ Bant ${b.n} ＋`:`⚙️ Bant ${b.n}`}\n"
  "function bantAc(){goStep(2)}\n"
  "document.addEventListener('click',e=>{const el=e.target.closest&&e.target.closest('.lbtL');if(el&&P){e.stopPropagation();bantAc()}},true);\n"
  "setInterval(()=>{if(!P||!P.S)return;const b=bantDurum(),t=`Seviye ${b.n}/${b.max} · ${b.palet} palet/vardiya${b.L?(b.ok?' · yükselt hazır':' · sonraki kilitli'):''}`;document.querySelectorAll('.lbtY').forEach(x=>x.textContent=t);document.querySelectorAll('.lbtL').forEach(x=>{x.classList.toggle('hz',b.ok);x.classList.toggle('son',!b.L)});document.querySelectorAll('#bar .bantB').forEach(x=>{x.textContent=bantBtnYaz();x.classList.toggle('hz',b.ok)})},1000);")
R("</head>","<style>.lbl.lbtL{pointer-events:auto;cursor:pointer}.lbl.lbtL .lbtP{font-style:normal;display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;background:#94a3b8;color:#fff;font:800 14px/1 sans-serif;margin-inline-start:6px;vertical-align:middle}.lbl.lbtL.hz .lbtP{background:#059669;animation:lbtN 1.6s ease-in-out infinite}.lbl.lbtL.son .lbtP{display:none}@keyframes lbtN{50%{transform:scale(1.25)}}@media (prefers-reduced-motion:reduce){.lbl.lbtL.hz .lbtP{animation:none}}#bar button.bantB{background:#eef2ff!important;color:#3730a3!important}#bar button.bantB.hz{background:#059669!important;color:#fff!important}</style>\n</head>")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch27 tamam')
