# v0.8: depo içi gerçek stok: kart, son konan paletin raf kodu ve işareti (demo "D-02-03" kalktı)
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R(" ()=>['Depo','Aynı çatı altında',`<dt>Doluluk</dt>"," ()=>P?depoKart():['Depo','Aynı çatı altında',`<dt>Doluluk</dt>")
R("function rafGoster(n){","""// raf kodu: koridor (A-E) - bölme - kat
function rafKod(s){const i=SINGLES.findIndex(x=>Math.abs(x+.525-s.x)<.01);return String.fromCharCode(65+Math.floor(i/2))+'-'+String(s.dir===1?NB[1]+s.b+1:s.b+1).padStart(2,'0')+'-'+(s.l+1)}
function depoKart(){const S=P.S(),A=P.AYAR,ayr=Math.max(0,st.depot-S.depo),bos=Math.max(0,DCAP-st.depot),son=rafN>0?SLOTS[rafN-1]:null,gun=A.bantPaletVardiya,dolu=S.depo>=A.depoKap;
 return['Depo','Aynı çatı altında',`<dt>Rafta</dt><dd>${st.depot}/${DCAP} palet</dd>${ayr?`<dt>Sevkiyata ayrılan</dt><dd>${ayr} palet · yükleniyor</dd>`:''}<dt>Boş yer</dt><dd class="${bos<=gun?'dn':''}">${bos} palet</dd><dt>Son konan</dt><dd>${son?rafKod(son)+' · kereste':'—'}</dd><dt>Forklift</dt><dd>${flState}</dd>`,
  dolu?'<b>Depo dolu: bant durdu.</b> Sevkiyat yapmadan üretim başlamaz.':`Bant vardiyada ${gun} palet üretir: hiç sevk etmezsen depo yaklaşık ${Math.max(1,Math.ceil(bos/gun))} günde dolar ve bant durur. Raf kodu: koridor - bölme - kat.`]}
function rafGoster(n){""")
# işaret: oyunda son konan palet parlar; demo etiketi ve ışın gizli
R("function depoYonet(dt){if(!P||!FK.length)return;","""let isN=-2;function isaretle(){if(isN===rafN)return;isN=rafN;const s=rafN>0?SLOTS[rafN-1]:null;[fBox,fEdge].forEach(o=>o.visible=!!s);if(!s)return;fBox.position.set(s.x,s.y+.14+(s.h||.9)/2,s.z);fEdge.position.copy(fBox.position)}
function depoYonet(dt){if(!P||!FK.length)return;isaretle();""")
R("if(P){document.body.classList.add('oyun');","if(P){document.body.classList.add('oyun');[fBeam,fRing].forEach(o=>o.visible=false);labels.forEach(L=>{if(/Ürün bulundu/.test(L.el.innerHTML))L.hide=true});")
R("function goStep(i){markFlow(i);showCard(i);","function goStep(i){if(P&&i===4&&mode==='ins')depoBakis();markFlow(i);showCard(i);")
R("function rafGoster(n){","function depoBakis(){const s=rafN>0?SLOTS[rafN-1]:SLOTS[0];VIEWS.ins.steps[4]=[[s.x+3.2,s.y+5,s.z+(s.dir===1?7:-7)],[s.x,s.y+.6,s.z]]}\nfunction rafGoster(n){",1)
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s);print('t7')
