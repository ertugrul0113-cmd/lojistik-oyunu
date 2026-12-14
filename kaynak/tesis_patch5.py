# v0.4: tasarruf yatırımları tesiste görünür (çatı güneş paneli, su kuyusu, mazot tankı)
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# mazot tankının parçaları (gövde + doluluk göstergesi) ayrı tutulur
R("const MZ={l:6200,h:-1};","const MZ={l:6200,h:-1};const enI0=EN.children.length;")
R("const mzG=[gauge(EN,9.95,1.0,-10.6+1.36,.34,.8,0xff7a1a,1)];","const mzG=[gauge(EN,9.95,1.0,-10.6+1.36,.34,.8,0xff7a1a,1)];const TANKP=EN.children.slice(enI0);const MZK=()=>P?P.AYAR.yatirim.tank.kap:10000;")
# oyunda tank seviyesi gerçek stoktan
R("{const r=atNow();MZ.l=Math.max(0,MZ.l-r.gen*.27*dt/2.5/60);if(hh===7&&MZ.h!==7)MZ.l-=210;MZ.h=hh;if(MZ.l<1500)MZ.l=10000}",
  "if(P)MZ.l=P.S().tankL||0;else{const r=atNow();MZ.l=Math.max(0,MZ.l-r.gen*.27*dt/2.5/60);if(hh===7&&MZ.h!==7)MZ.l-=210;MZ.h=hh;if(MZ.l<1500)MZ.l=10000}")
R("mz.textContent=`${fmt(MZ.l)} / 10.000 L · tırlar ve jeneratör`;const mz2=g('gmz');if(mz2)mz2.style.width=MZ.l/100+'%';",
  "mz.textContent=`${fmt(MZ.l)} / ${fmt(MZK())} L · ${P?'seferler buradan alır':'tırlar ve jeneratör'}`;const mz2=g('gmz');if(mz2)mz2.style.width=MZ.l/MZK()*100+'%';")
R("mzG.forEach(g=>g(MZ.l/10000))","mzG.forEach(g=>g(MZ.l/MZK()))")
# satın alınanları göster
R("window.tesisOlay=(e,a)=>{if(!P)return;","""function yatGoster(){if(!P)return;const Y=P.S().yat||{};
 CFG.roofPV=!!Y.gunes;CFG.kuyu=!!Y.kuyu;applyCFG();
 SU.visible=!!Y.kuyu;SU.children.forEach(c=>c.visible=c===KUYU);kuyuRoute.forEach(m=>m.visible=!!Y.kuyu);
 TANKP.forEach(o=>o.visible=!!Y.tank);labels.forEach(L=>{if(/Mazot tankı/.test(L.el.innerHTML))L.hide=!Y.tank})}
window.tesisOlay=(e,a)=>{if(!P)return;if(e==='yatirim')yatGoster();""")
R(" const b=$('#geri');b.hidden=false;"," yatGoster();\n const b=$('#geri');b.hidden=false;")
# panelden "Tesiste gör": kamera kurulan yatırıma gider
R("window.tesisOlay=(e,a)=>{if(!P)return;","window.tesisBak=k=>{if(mode!=='out'){switchTo('out',()=>tesisBak(k));return}const v={gunes:[[10,34,40],[0,5,0]],kuyu:[[20,20,-14],[9,1,-36]],tank:[[48,20,-14],[36,1,-36]]}[k];if(!v)return;if(roofOpen)setRoof(false);fly(v[0],v[1],1.4)};\nwindow.tesisOlay=(e,a)=>{if(!P)return;")
# Araçlarım: firmaya verilen taşımalar da görünür
R(" for(const o of S.tomrukYolda)h+=",""" for(const y of S.yolda.filter(x=>x.firma)){const as=P.asama(y);h+=`<button class="ar" data-y="${y.id}"><b><i class="y"></i>${P.firma(y.firma).ad} · ${y.n}</b><span>${as.a==='yukleme'?'Rampada yükleniyor':as.a==='gidis'?'Yolda · varış '+P.sure(as.kalan):'Teslim etti, dönüyor'}</span></button>`}
 for(const o of S.tomrukYolda)h+=""")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s);print('t5')
