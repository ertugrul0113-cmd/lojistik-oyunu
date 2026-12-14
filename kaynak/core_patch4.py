import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'core2.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("ayGiderleri:[['Maaş ve SGK (6 kişi)',240000],['Tesis kirası',60000],['Elektrik faturası (tahmin)',44000],['Su faturası (tahmin)',14000]]",
  "ayGiderleri:[['Maaş ve SGK (6 kişi)',240000,'maas'],['Tesis kirası',60000,'kira']],\n  enerji:{bazKW:4,bantKW:38,kwhFiyat:3.6,suBaz:3,suPalet:0.4,suFiyat:65} // elektrik ve su gerçek tüketimle, ay sonu faturalanır")
R("bugun:{uretilen:0,giden:0,gelenTir:0},teslimSayisi:0});","bugun:{uretilen:0,giden:0,gelenTir:0},teslimSayisi:0,ist:{},saat:[],fatura:{kwh:0,su:0}});")
R(" function hareket(t,m){S.gecmis.unshift({gun:S.gun,t,m});",
""" // --- istatistik: gün ve saat bazında (kontrol paneli için) ---
 const PLDIS={odeme:1,yatirim:1}; // nakit çıkışı ama kâr/zarara gider değil (tahakkuk / yatırım)
 function gs(){const d=ZG().d;let g=S.ist[d];if(!g){g=S.ist[d]={gel:{},gid:{},ur:0,sevk:0,tGel:0,tKul:0,kwh:0,su:0,bantDk:0,vardDk:0};const ks=Object.keys(S.ist).map(Number).sort((a,b)=>a-b);while(ks.length>35)delete S.ist[ks.shift()]}return g}
 function sh(){const h=Math.floor(T()/60);let e=S.saat[S.saat.length-1];if(!e||e.h!==h){e={h,ur:0,sevk:0,kwh:0,gel:0,gid:0,bant:0};S.saat.push(e);if(S.saat.length>48)S.saat.shift()}return e}
 function pl(kat,m){if(!kat||PLDIS[kat]||!m)return;const g=gs(),e=sh();if(m>0){g.gel[kat]=(g.gel[kat]||0)+m;e.gel+=m}else{g.gid[kat]=(g.gid[kat]||0)-m;e.gid-=m}}
 function hareket(t,m,kat){pl(kat,m);S.gecmis.unshift({gun:S.gun,t,m,kat});""")
R("hareket(`${n} seferi mazot (gidiş-dönüş)`,-tk.mazot);","hareket(`${n} seferi mazot (gidiş-dönüş)`,-tk.mazot,'mazot');gs().sevk+=tk.adet;sh().sevk+=tk.adet;")
R("hareket(`Tomruk siparişi (${AYAR.tomrukTir} ton)`,-b);","hareket(`Tomruk siparişi (${AYAR.tomrukTir} ton)`,-b,'tomruk');")
R("hareket(t==='ev'?'Elektrikli tır alındı':'Mazotlu tır alındı',-fiyat);","hareket(t==='ev'?'Elektrikli tır alındı':'Mazotlu tır alındı',-fiyat,'yatirim');")
R("harca(m,t){if(S.kasa<m){msg(`Kasa yetmiyor: ₺${f(m)} gerekli`);return false}hareket(t,-m);","harca(m,t,kat){if(S.kasa<m){msg(`Kasa yetmiyor: ₺${f(m)} gerekli`);return false}hareket(t,-m,kat||'yatirim');")
R("hareket(`${y.n} teslimatı (${y.adet} palet)`,y.gelir);","hareket(`${y.n} teslimatı (${y.adet} palet)`,y.gelir,'satis');")
R("hareket('Kiralık araç (şoförlü) günlük kira',-kira);","hareket('Kiralık araç (şoförlü) günlük kira',-kira,'arac');")
R("if(dayN%AYAR.ayGun===1&&dayN>1){let top=0;for(const[n,m]of AYAR.ayGiderleri){hareket('Ay sonu: '+n,-m);top+=m}",
  "if(dayN%AYAR.ayGun===1&&dayN>1){let top=0;for(const[n,m]of api.ayKalemler()){hareket('Ay sonu: '+n,-m,'odeme');top+=m}S.fatura={kwh:0,su:0};")
R("{const k=AYAR.ayGun-((S.gun-1)%AYAR.ayGun),top=AYAR.ayGiderleri.reduce((a,x)=>a+x[1],0);","{const k=AYAR.ayGun-((S.gun-1)%AYAR.ayGun),top=api.ayToplam();")
R("const kira=S.araclar.filter","{const ks=Object.keys(S.ist).map(Number).sort((a,b)=>a-b);while(ks.length>35)delete S.ist[ks.shift()]}\n   const kira=S.araclar.filter")
R("  ayToplam:()=>AYAR.ayGiderleri.reduce((a,x)=>a+x[1],0),",
"""  ayKalemler(){const E=AYAR.enerji;return[...AYAR.ayGiderleri.map(x=>[x[0],x[1]]),[`Elektrik faturası (${f(S.fatura.kwh)} kWh)`,Math.round(S.fatura.kwh*E.kwhFiyat)],[`Su faturası (${f(S.fatura.su)} m³)`,Math.round(S.fatura.su*E.suFiyat)]]},
  ayToplam:()=>api.ayKalemler().reduce((a,x)=>a+x[1],0),
  // kontrol paneli verisi
  KAT:{satis:'Kereste satışı',tomruk:'Tomruk (hammadde)',mazot:'Mazot',maas:'Maaş ve SGK',kira:'Tesis kirası',elektrik:'Elektrik',su:'Su',arac:'Araç kirası',diger:'Diğer'},
  gunler(n){const d=ZG().d,r=[];gs();for(let i=n-1;i>=0;i--){const k=d-i;if(k<1)continue;const g=S.ist[k]||{gel:{},gid:{},ur:0,sevk:0,tGel:0,tKul:0,kwh:0,su:0,bantDk:0,vardDk:0};r.push(Object.assign({gun:k},g))}return r},
  saatler(n){sh();const h=Math.floor(T()/60),r=[];for(let i=n-1;i>=0;i--){const k=h-i;r.push(S.saat.find(e=>e.h===k)||{h:k,ur:0,sevk:0,kwh:0,gel:0,gid:0,bant:0})}return r},
  topla(gl){const o={gel:{},gid:{},ur:0,sevk:0,tGel:0,tKul:0,kwh:0,su:0,bantDk:0,vardDk:0};for(const g of gl){for(const k in g.gel)o.gel[k]=(o.gel[k]||0)+g.gel[k];for(const k in g.gid)o.gid[k]=(o.gid[k]||0)+g.gid[k];for(const k of['ur','sevk','tGel','tKul','kwh','su','bantDk','vardDk'])o[k]+=g[k]||0}
   o.gelir=Object.values(o.gel).reduce((a,b)=>a+b,0);o.gider=Object.values(o.gid).reduce((a,b)=>a+b,0);o.net=o.gelir-o.gider;return o},""")
# tick: tüketim, tahakkuk, sayaçlar
R("   if(b==='calisiyor'){S.prog+=",
"""   {const E=AYAR.enerji,g=gs(),e=sh(),kw=E.bazKW+(b==='calisiyor'?E.bantKW:0),kwh=dm/60*kw,su=dm/1440*E.suBaz;
    g.kwh+=kwh;e.kwh+=kwh;S.fatura.kwh+=kwh;g.su+=su;S.fatura.su+=su;pl('elektrik',-kwh*E.kwhFiyat);pl('su',-su*E.suFiyat);
    for(const x of AYAR.ayGiderleri)pl(x[2],-x[1]*dm/(AYAR.ayGun*1440));
    if(vard)g.vardDk+=dm;if(b==='calisiyor'){g.bantDk+=dm;e.bant+=dm}}
   if(b==='calisiyor'){S.prog+=""")
R("S.bugun.uretilen++;emit('palet')","S.bugun.uretilen++;{const g=gs(),E=AYAR.enerji;g.ur++;g.tKul+=AYAR.tomrukPalet;sh().ur++;g.su+=E.suPalet;S.fatura.su+=E.suPalet;pl('su',-E.suPalet*E.suFiyat)}emit('palet')")
R("S.tomruk=Math.min(AYAR.sahaKap,S.tomruk+o.ton);","S.tomruk=Math.min(AYAR.sahaKap,S.tomruk+o.ton);gs().tGel+=o.ton;")
open(d+'core2.html','w',encoding='utf-8').write(s);print('core ok')
