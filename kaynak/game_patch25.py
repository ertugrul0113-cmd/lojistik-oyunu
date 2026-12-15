# v2.2 kapalıyken nakliye ve tren/uçak/gemi kapasiteleri.
# KAPALIYKEN (6. parça kararı): oyun kapalıyken (ya da uygulama arka plandayken) takvim, üretim, maaş ve sipariş süreleri durur;
#  sadece yoldaki araçlar gerçek saate göre ilerler: kendi araçlarımız ve firma tırları (yola çıkmış olanlar), tomruk tırları,
#  kalkmış tren, uçak ve gemiler. Rampada yüklenen ya da rampa sırasında bekleyen araç beklemeye devam eder (tesis işi).
#  1 gerçek saat = 1 oyun günü (HIZ). Varan araç kendiliğinden yeni iş yapmaz, oyun açılınca teslim edilir.
# KAPASİTE (gerçek hayattan): tren vagonu 40 palet, trende en çok 3 vagon (120 palet); ücret vagon başına (her vagon en az
#  20 palet öder, aktarma vagon başına), yani çok göndermek palet başına ucuzlatmaz. Tren dolarsa yük sonraki trene yazılır.
#  Uçak: yurt içi A321 kargo uçağında kiralanan alan, uçuş başına 12 palet; hava kargosu gerçekte kg başına ₺9-15, palet ₺9.000.
#  Gemi: her seferde bizim için 5 konteyner yeri; her konteyner kendi navlunu, THC ve beyannamesini öder. Aynı ülkeye bir hafta
#  içinde gönderilen her konteyner alıcı fiyatını %8 kırar (en çok %40). Haftalık ülke kotaları biraz büyüdü.
# Zor oyun: kapasite büyüdü ama birim maliyet düşmüyor; uçak pahalılaştı; gemide çok mal göndermek fiyatı kırar; 5 konteyner
#  için 100 palet gerekir, kiralık depo 60 palet. Kapalıyken nakliye kuralı oyunu biraz kolaylaştırır (karar 6. parçada verilmişti).
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# ---------- kapalıyken nakliye ----------
R("function kaydet(){if(!S)return;try{const z=ZG();S.gun=z.d;S.dk=z.m;",
  "function kaydet(){if(!S)return;try{const z=ZG();S.gun=z.d;S.dk=z.m;if(!document.hidden||!S.kapanis)S.kapanis=Date.now();")
R("const r=JSON.parse(localStorage.getItem(KEY)||'null');if(r&&r.surum===SURUM){",
  "const r=JSON.parse(localStorage.getItem(KEY)||'null');if(r&&r.surum===SURUM){KAPALI0=r.kapanis||0;")
R(" function kaydet(){", r""" let KAPALI0=0;
 // oyun kapalıyken geçen gerçek süre kadar sadece yoldaki araçlar ilerler (takvim durur)
 function kapaliYakala(){if(!S||!KAPALI0)return 0;const ms=Date.now()-KAPALI0;KAPALI0=0;if(!(ms>60000))return 0;
  const dk=Math.min(Math.round(ms/1000*HIZ),60*1440),t=T();let n=0;
  for(const y of S.yolda)if(y.t0>=0&&t>=y.t0){y.tY-=dk;y.t0-=dk;n++}
  for(const x of (S.tomrukYolda||[])){x.t0-=dk;n++}
  for(const x of (S.term||[]))if(t>=x.kalk){x.kalk-=dk;x.varis-=dk;n++}
  S.kapaliSon={dk,n,gun:ZG().d};
  if(n)msg(`Sen yokken ${sure(Math.round(ms/1000*HIZ))} oyun süresi kadar nakliye ilerledi (${n} araç). Takvim ve üretim beklemede kaldı.`);
  return dk}
 if(typeof document!=='undefined')document.addEventListener('visibilitychange',()=>{if(!S)return;if(document.hidden){S.kapanis=Date.now();try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}else{KAPALI0=S.kapanis||0;KAPALI_BEK=1}});
 let KAPALI_BEK=1;
 function kaydet(){""")
R("tick(){if(!S)return;const t=T();", "tick(){if(!S)return;if(KAPALI_BEK){KAPALI_BEK=0;kapaliYakala()}const t=T();")

# ---------- tren ve uçak ----------
R("gar:{donem:1,sehir:['ist','esk','ank','siv','erz','kon','ada','gaz','diy'],kap:40,min:20,",
  "gar:{donem:1,sehir:['ist','esk','ank','siv','erz','kon','ada','gaz','diy'],kap:40,vagonMax:3,min:20,")
R("kap:4,hiz:600,aktarma:120,her:180,palet:4500,sabit:15000}", "kap:12,hiz:600,aktarma:120,her:180,palet:9000,sabit:15000}")
R(" function termTeklif(m,o){const A=TA()[m],kalan=sipKalan(o),stk=stok(o),adet=Math.min(A.kap,kalan,stk),km=Math.round(sKm(o.k)*(m==='gar'?1.1:.85)),t=T();\n  const kalk=m==='gar'?garKalk(t):havaKalk(t),yol=",
  r""" const termTop=(m,kalk)=>(S.term||[]).filter(x=>x.mod===m&&x.kalk===kalk).reduce((a,x)=>a+x.adet,0);
 const termYer=(m,kalk)=>{const A=TA()[m];return(m==='gar'?A.kap*A.vagonMax:A.kap)-termTop(m,kalk)};
 function vagonUcret(adet,A,km){let r=adet,s=0,v=0;while(r>0){const x=Math.min(A.kap,r);s+=Math.max(x,A.min)*km*A.paletKm+A.sabit;r-=x;v++}return{s,v}}
 function termTeklif(m,o){const A=TA()[m],kalan=sipKalan(o),stk=stok(o),km=Math.round(sKm(o.k)*(m==='gar'?1.1:.85)),t=T();
  let kalk=m==='gar'?garKalk(t):havaKalk(t),i=0;while(termYer(m,kalk)<1&&i++<6)kalk=m==='gar'?garKalk(kalk):havaKalk(kalk);
  const yer=termYer(m,kalk),adet=Math.max(0,Math.min(yer,kalan,stk)),vu=vagonUcret(adet,A,km),yol=""")
R("ucret=m==='gar'?Math.round((Math.max(adet,A.min)*km*A.paletKm+A.sabit)/100)*100:adet*A.palet+A.sabit;\n  return{m,o,adet,km,kalk,varis:kalk+yol,ucret,yetmez:adet<1}}",
  "ucret=m==='gar'?Math.round(vu.s/100)*100:adet*A.palet+A.sabit;\n  return{m,o,adet,km,kalk,varis:kalk+yol,ucret,yetmez:adet<1,vagon:vu.v,yer}}")
R("${m==='gar'?'Vagonla':'Uçakla'} gönder · ${tk.adet} palet", "${m==='gar'?`${tk.vagon} vagonla`:'Uçakla'} gönder · ${tk.adet} palet")
R("vagon ${A.gar.kap} palet (en az ${A.gar.min} palet ücreti). Palet-km ₺${String(A.gar.paletKm).replace('.',',')} + ₺${f(A.gar.sabit)} aktarma.",
  "vagon ${A.gar.kap} palet, trende en çok ${A.gar.vagonMax} vagon (${A.gar.kap*A.gar.vagonMax} palet). Ücret vagon başına: palet-km ₺${String(A.gar.paletKm).replace('.',',')} (vagon en az ${A.gar.min} palet öder) + ₺${f(A.gar.sabit)} aktarma. Tren dolarsa yük sonraki trene yazılır.")
R("<dt>Sonraki tren</dt><dd>${saat(garKalk(t))} · ${sure(garKalk(t)-t)} sonra</dd>",
  "<dt>Sonraki tren</dt><dd>${saat(garKalk(t))} · ${sure(garKalk(t)-t)} sonra · boş ${termYer('gar',garKalk(t))} palet</dd>")
R("En hızlı ve en pahalı yol: uçuş başına en çok ${A.hava.kap} palet,", "En hızlı ve en pahalı yol: kargo uçağında kiralanan alan, uçuş başına en çok ${A.hava.kap} palet,")
R("<dt>Sonraki uçuş</dt><dd>${saat(havaKalk(t))}</dd>", "<dt>Sonraki uçuş</dt><dd>${saat(havaKalk(t))} · boş ${termYer('hava',havaKalk(t))} palet</dd>")

# ---------- gemi ----------
R("liman:{donem:3,kont:20,gun:3,saat:10,", "liman:{donem:3,kont:20,gemiKont:5,doyma:.08,doymaMax:.4,gun:3,saat:10,")
R("{k:'IT',n:'İtalya · Trieste',gun:5,usd:700,prim:.38,vergi:0,kota:2},{k:'DE',n:'Almanya · Hamburg',gun:9,usd:950,prim:.45,vergi:0,kota:2},",
  "{k:'IT',n:'İtalya · Trieste',gun:5,usd:700,prim:.38,vergi:0,kota:3},{k:'DE',n:'Almanya · Hamburg',gun:9,usd:950,prim:.45,vergi:0,kota:3},")
R("{k:'GB',n:'İngiltere · Felixstowe',gun:10,usd:1100,prim:.5,vergi:0,kota:1},{k:'RU',n:'Rusya · Novorossiysk',gun:4,usd:800,prim:.32,vergi:.15,kota:3},",
  "{k:'GB',n:'İngiltere · Felixstowe',gun:10,usd:1100,prim:.5,vergi:0,kota:2},{k:'RU',n:'Rusya · Novorossiysk',gun:4,usd:800,prim:.32,vergi:.15,kota:4},")
R("{k:'AE',n:'BAE · Cebel Ali',gun:14,usd:1500,prim:.48,vergi:.05,kota:1},{k:'US',n:'ABD · New York',gun:21,usd:2600,prim:.6,vergi:.1,kota:1}],",
  "{k:'AE',n:'BAE · Cebel Ali',gun:14,usd:1500,prim:.48,vergi:.05,kota:2},{k:'US',n:'ABD · New York',gun:21,usd:2600,prim:.6,vergi:.1,kota:2}],")
R(" function limanTeklif(u,ur){const L=TA().liman,t=T(),kalk=limanKalk(t);",
  " const gemiBos=kalk=>TA().liman.gemiKont-(S.term||[]).filter(x=>x.mod==='liman'&&x.kalk===kalk).length;\n function limanTeklif(u,ur){const L=TA().liman,t=T();let kalk=limanKalk(t),i=0;while(gemiBos(kalk)<1&&i++<6)kalk=limanKalk(kalk);")
R("tl=Math.round(sehirFiyat('ist')*U.oran*tc*U.kont*(1+u.prim)*(1-u.vergi)),",
  "kt=limanKota(u.k),doy=1-Math.min(L.doymaMax,kt*L.doyma),tl=Math.round(sehirFiyat('ist')*U.oran*tc*U.kont*(1+u.prim)*(1-u.vergi)*doy),")
R("kalk,varis:kalk+u.gun*1440,eur,tl,nav,gider:nav+L.thc+L.beyan,kota:limanKota(u.k)}}",
  "kalk,varis:kalk+u.gun*1440,eur,tl,nav,gider:nav+L.thc+L.beyan,kota:kt,doy,bos:gemiBos(kalk)}}")
R("<dt>Sonraki gemi</dt><dd>${sure(limanKalk(t)-t)} sonra</dd>",
  "<dt>Sonraki gemi</dt><dd>${sure(limanKalk(t)-t)} sonra · ${gemiBos(limanKalk(t))}/${L.gemiKont} konteyner yeri boş</dd>")
R("${tk.tc!==1?` · <span class=\"${tk.tc>1?'up':'dn'}\">talep ${tk.tc>1?'+':'−'}%${Math.round(Math.abs(tk.tc-1)*100)}</span>`:''}",
  "${tk.tc!==1?` · <span class=\"${tk.tc>1?'up':'dn'}\">talep ${tk.tc>1?'+':'−'}%${Math.round(Math.abs(tk.tc-1)*100)}</span>`:''}${tk.doy<1?` · <span class=\"dn\">bu hafta ${tk.kota} konteyner gitti, fiyat −%${Math.round((1-tk.doy)*100)}</span>`:''}")
R("Ödeme varışta € olarak döviz hesabına; kur değişir. %${L.gecikme*100} gemi 3 gün gecikir.",
  "Gemide bize ${L.gemiKont} konteyner yeri var; her konteyner ayrı navlun öder. Aynı ülkeye haftada gönderilen her konteyner fiyatı %${L.doyma*100} kırar. Ödeme varışta € olarak döviz hesabına; kur değişir. %${L.gecikme*100} gemi 3 gün gecikir.")
R("msg(`${tk.ad} konteyneri (${tk.kont} palet) limana gitti: gemi ${sure(tk.kalk-T())} sonra kalkar,",
  "msg(`${tk.ad} konteyneri (${tk.kont} palet) limana gitti: gemi ${sure(tk.kalk-T())} sonra kalkar (gemide ${tk.bos-1}/${L.gemiKont} yer kaldı),")
R("termHTML,termGonder,termAcik,", "termHTML,termGonder,termAcik,kapaliYakala:()=>{KAPALI0=S.kapanis||0;return kapaliYakala()},termYer,gemiBos,")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch25 tamam')
