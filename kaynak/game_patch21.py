# v1.8 Terminal: gar (tren), havalimanı (kargo uçağı) ve liman (konteyner ihracatı).
# Gar (Bölge firması): Tekirdağ'dan demiryolu şehirlerine; tren 06:00 ve 18:00'de kalkar, vagon 40 palet, en az 20 palet ücreti,
#   palet-km ₺0,75 + ₺6.000 aktarma (tırın mazotunun yarısı kadar), yavaş, %10 bir gün gecikme. Araç kullanmaz.
# Havalimanı (İhracatçı): en çok 4 palet, palet ₺4.500 + ₺15.000; geç kalacak siparişi kurtarmak için pahalı acil yol.
# Liman (İhracatçı): 20 paletlik konteyner, gemi 3 günde bir 10:00'da, navlun dolarla peşin, THC ve beyanname;
#   ödeme varışta € olarak döviz hesabına (kur riski), ülke başına haftalık kota, %15 üç gün gecikme.
# Zor oyun: hiçbiri bedava kapasite değil; gar ve liman stok bağlar ve bekletir, uçak çok pahalı.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("  navlun:{hedef:{teslim:10},", """  terminal:{
   gar:{donem:1,sehir:['ist','esk','ank','siv','erz','kon','ada','gaz','diy'],kap:40,min:20,kalkis:[6,18],hiz:45,aktarma:180,paletKm:.75,sabit:6000,gecikme:.1},
   hava:{donem:3,sehir:['ist','ank','izm','ant','ada','gaz','tra','diy','erz','van','kon','mug'],kap:4,hiz:600,aktarma:120,her:180,palet:4500,sabit:15000},
   liman:{donem:3,kont:20,gun:3,saat:10,thc:9000,beyan:4000,gecikme:.15,ulke:[
    {k:'IT',n:'İtalya · Trieste',gun:5,usd:700,prim:.38,vergi:0,kota:2},{k:'DE',n:'Almanya · Hamburg',gun:9,usd:950,prim:.45,vergi:0,kota:2},
    {k:'GB',n:'İngiltere · Felixstowe',gun:10,usd:1100,prim:.5,vergi:0,kota:1},{k:'RU',n:'Rusya · Novorossiysk',gun:4,usd:800,prim:.32,vergi:.15,kota:3},
    {k:'AE',n:'BAE · Cebel Ali',gun:14,usd:1500,prim:.48,vergi:.05,kota:1},{k:'US',n:'ABD · New York',gun:21,usd:2600,prim:.6,vergi:.1,kota:1}]}},
  navlun:{hedef:{teslim:10},""")
# yoldaki tren/uçak yükleri sipariş kalanından düşer, siparişi iptalden ve rakipten korur
R("const sipKalan=o=>o.adet-S.yolda.filter(y=>y.sip===o.id&&!y.teslim).reduce((a,y)=>a+y.adet,0);",
  "const sipKalan=o=>o.adet-S.yolda.filter(y=>y.sip===o.id&&!y.teslim).reduce((a,y)=>a+y.adet,0)-(S.term||[]).filter(x=>x.sip===o.id).reduce((a,x)=>a+x.adet,0);\n const sipYolda=o=>S.yolda.some(y=>y.sip===o.id)||(S.term||[]).some(x=>x.sip===o.id);")
R("for(const o of S.siparisler.slice())if(t>o.son&&!S.yolda.some(y=>y.sip===o.id)){", "for(const o of S.siparisler.slice())if(t>o.son&&!sipYolda(o)){")
R("(o.teslim||0)>0||S.yolda.some(y=>y.sip===o.id))continue", "(o.teslim||0)>0||sipYolda(o))continue")
R("seriIsle();rakipIsle();cekIsle();kurIsle();olayTick(t);", "seriIsle();rakipIsle();cekIsle();kurIsle();olayTick(t);termIsle(t);")
R(" function navlunGun(){", r""" // --- Terminal (v1.8): gar, havalimanı, liman ---
 const TA=()=>AYAR.terminal,sKm=k=>(SEHIR.find(x=>x.k===k)||{km:300}).km;
 function sonrakiSaat(t,saatler){const g=Math.floor(t/1440)*1440;for(let i=0;i<3;i++)for(const h of saatler){const x=g+i*1440+h*60;if(x>t)return x}return t+1440}
 const garKalk=t=>sonrakiSaat(t,TA().gar.kalkis),havaKalk=t=>Math.ceil((t+1)/TA().hava.her)*TA().hava.her;
 function limanKalk(t){const L=TA().liman;let g=Math.floor(t/1440);for(let i=0;i<=L.gun+1;i++){const d=g+i;if((d+1)%L.gun===0&&d*1440+L.saat*60>t)return d*1440+L.saat*60}return(g+L.gun)*1440+L.saat*60}
 function termTeklif(m,o){const A=TA()[m],kalan=sipKalan(o),stk=stok(o),adet=Math.min(A.kap,kalan,stk),km=Math.round(sKm(o.k)*(m==='gar'?1.1:.85)),t=T();
  const kalk=m==='gar'?garKalk(t):havaKalk(t),yol=Math.round(km/A.hiz/3*60)+A.aktarma*(m==='gar'?2:1),ucret=m==='gar'?Math.round((Math.max(adet,A.min)*km*A.paletKm+A.sabit)/100)*100:adet*A.palet+A.sabit;
  return{m,o,adet,km,kalk,varis:kalk+yol,ucret,yetmez:adet<1}}
 function limanKota(k){const d=ZG().d;return(S.limanGec||[]).filter(x=>x.k===k&&d-x.d<7).length}
 function limanTeklif(u){const L=TA().liman,t=T(),kalk=limanKalk(t),tl=Math.round(sehirFiyat('ist')*L.kont*(1+u.prim)*(1-u.vergi)),eur=Math.round(tl/kur('eur')),nav=Math.round(u.usd*kur('usd'));
  return{u,kalk,varis:kalk+u.gun*1440,eur,tl,nav,gider:nav+L.thc+L.beyan,kota:limanKota(u.k)}}
 function termAcik(m){return(S.donem||0)>=TA()[m].donem}
 function termGonder(m,a){S.term=S.term||[];
  if(!termAcik(m)){msg(`${m==='gar'?'Gar':m==='hava'?'Havalimanı':'Liman'} ${AYAR.donemler[TA()[m].donem].ad} döneminde açılır`);return false}
  if(m==='liman'){const L=TA().liman,u=L.ulke.find(x=>x.k===a);if(!u)return false;const tk=limanTeklif(u);
   if(tk.kota>=u.kota){msg(`${u.n}: bu haftanın kotası doldu (${u.kota} konteyner)`);return false}
   if(S.depo<L.kont){msg(`Konteyner için depoda ${L.kont} palet kereste gerekir`);return false}
   if(!api.harca(tk.gider,`Konteyner navlunu ${u.n} ($${f(u.usd)}) + liman`,'mazot'))return false;
   S.depo-=L.kont;S.limanGec=[...(S.limanGec||[]).filter(x=>ZG().d-x.d<7),{k:u.k,d:ZG().d}];
   const gec=Math.random()<L.gecikme;S.term.push({id:Date.now()+Math.random(),mod:'liman',k:u.k,n:u.n,adet:L.kont,kalk:tk.kalk,varis:tk.varis+(gec?3*1440:0),eur:tk.eur,gec});
   msg(`Konteyner limana gitti: gemi ${sure(tk.kalk-T())} sonra kalkar, ${u.n} ~${u.gun} gün. Varışta €${f(tk.eur)} döviz hesabına geçer.`);kaydet();emit('terminal');return true}
  const o=S.siparisler.find(x=>String(x.id)===String(a));if(!o||o.navlun)return false;const A=TA()[m];
  if(!A.sehir.includes(o.k)){msg(`${o.n}: ${m==='gar'?'demiryolu':'havalimanı'} yok`);return false}
  const tk=termTeklif(m,o);if(tk.yetmez){msg(sipKalan(o)<1?'Bu siparişin kalanı zaten yolda':`Depoda ${o.urun==='sunta'?'sunta':'kereste'} yok`);return false}
  if(!api.harca(tk.ucret,`${m==='gar'?'Tren vagonu':'Kargo uçağı'} → ${o.n} (${tk.adet} palet)`,'mazot'))return false;
  stokDus(o,tk.adet);S.bugun.giden+=tk.adet;const gec=m==='gar'&&Math.random()<A.gecikme;
  S.term.push({id:Date.now()+Math.random(),mod:m,k:o.k,n:o.n,sip:o.id,adet:tk.adet,fiyat:o.fiyat,urun:o.urun||'kereste',kalk:tk.kalk,varis:tk.varis+(gec?1440:0),gec});
  msg(`${m==='gar'?'Tren':'Uçak'} ${sure(tk.kalk-T())} sonra kalkar: ${o.n} · ${tk.adet} palet · varış ${sure(tk.varis-T())} sonra`);kaydet();emit('terminal');return true}
 function termIsle(t){if(!S.term||!S.term.length)return;for(const x of S.term.slice()){if(t<x.varis)continue;S.term=S.term.filter(z=>z!==x);
   if(x.mod==='liman'){S.doviz=S.doviz||{eur:0,usd:0};S.doviz.eur+=x.eur;S.ciro=(S.ciro||0)+Math.round(x.eur*kur('eur'));S.gecmis.unshift({gun:S.gun,t:`Konteyner ${x.n} vardı · €${f(x.eur)} döviz hesabına`,m:0,kat:'doviz'});msg(`Konteyner ${x.n} limanına vardı${x.gec?' (gemi 3 gün gecikti)':''}: €${f(x.eur)} döviz hesabına geçti`);continue}
   const o=S.siparisler.find(z=>z.id===x.sip);let gel=x.adet*x.fiyat;
   if(!o){const p=Math.round(x.adet*sehirFiyat(x.k)*.85);hareket(`${x.n} ${x.mod==='gar'?'tren':'uçak'} yükü (sipariş kalmamış, pazara)`,p,'satis');S.ciro=(S.ciro||0)+p;msg(`${x.n}: sipariş kalmamıştı, yük pazara ₺${f(p)} satıldı`);continue}
   if(t>o.son){const kes=Math.round(gel*AYAR.gecIndirim);gel-=kes;itibarDeg(AYAR.itibar.gec,'geç teslim');msg(`${o.n} ${x.mod==='gar'?'tren':'uçak'} yükü geç vardı: ₺${f(kes)} kesinti`)}else itibarDeg(AYAR.itibar.zamaninda,'zamanında teslim');
   S.teslimSayisi++;o.birikim=(o.birikim||0)+gel;o.teslim=(o.teslim||0)+x.adet;o.adet-=x.adet;
   if(o.adet<=0){S.siparisler=S.siparisler.filter(z=>z!==o);odemeAl(o,1,`${o.n} siparişi tamamlandı (${o.teslim} palet)`);itibarDeg(o.buyuk?AYAR.itibar.tamamBuyuk:AYAR.itibar.tamam,'sipariş tamamlandı');emit('siparis',null)}
   else msg(`${o.n}: ${x.adet} palet ${x.mod==='gar'?'trenle':'uçakla'} vardı${x.gec?' (tren bir gün gecikti)':''} · kalan ${o.adet}`);acilisKontrol()}
  emit('terminal');kaydet()}
 function termHTML(){const t=T(),A=TA(),kilit=m=>`<p class="hint">${AYAR.donemler[A[m].donem].ad} döneminde açılır.</p>`,saat=x=>`${s2(Math.floor((x%1440)/60))}:${String(x%60).padStart(2,'0')}`;
  const sip=m=>S.siparisler.filter(o=>!o.navlun&&A[m].sehir.includes(o.k)&&sipKalan(o)>0);
  const satir=(m,o)=>{const tk=termTeklif(m,o);return`<dt><span class="urunC">${urunSvg(o.urun||'kereste',18)}${o.n}</span></dt><dd>kalan ${sipKalan(o)} · ${sure(o.son-t)}</dd><dd style="grid-column:1/-1;margin-bottom:8px"><button class="btn${m==='hava'?' sec':''}" data-t="${m}:${o.id}" ${tk.yetmez||S.kasa<tk.ucret?'disabled':''}>${m==='gar'?'Vagonla':'Uçakla'} gönder · ${tk.adet} palet · ₺${f(tk.ucret)} · varış ${sure(tk.varis-t)}</button></dd>`};
  const gar=`<div class="tile"><h3>Gar · tren</h3><p>Tekirdağ'dan demiryolu şehirlerine. Tren ${A.gar.kalkis.map(h=>s2(h)+':00').join(' ve ')}'de kalkar, vagon ${A.gar.kap} palet (en az ${A.gar.min} palet ücreti). Palet-km ₺${String(A.gar.paletKm).replace('.',',')} + ₺${f(A.gar.sabit)} aktarma. Yavaş, %${A.gar.gecikme*100} bir gün gecikir. Araç gerekmez.</p>
   ${termAcik('gar')?`<dl><dt>Sonraki tren</dt><dd>${saat(garKalk(t))} · ${sure(garKalk(t)-t)} sonra</dd>${sip('gar').map(o=>satir('gar',o)).join('')||'<dt>Demiryolu şehrinde sipariş yok</dt><dd></dd>'}</dl>`:kilit('gar')}</div>`;
  const hava=`<div class="tile"><h3>Havalimanı · kargo</h3><p>En hızlı ve en pahalı yol: uçuş başına en çok ${A.hava.kap} palet, palet ₺${f(A.hava.palet)} + ₺${f(A.hava.sabit)}. Süresi dolmak üzere olan siparişi kurtarır.</p>
   ${termAcik('hava')?`<dl><dt>Sonraki uçuş</dt><dd>${saat(havaKalk(t))}</dd>${sip('hava').map(o=>satir('hava',o)).join('')||'<dt>Havalimanlı şehirde sipariş yok</dt><dd></dd>'}</dl>`:kilit('hava')}</div>`;
  const L=A.liman,liman=`<div class="tile"><h3>Liman · konteyner ihracatı</h3><p>Tekirdağ limanından ${L.kont} paletlik konteyner. Gemi ${L.gun} günde bir ${s2(L.saat)}:00'da kalkar. Navlun dolarla peşin + THC ₺${f(L.thc)} + beyanname ₺${f(L.beyan)}. Ödeme varışta € olarak döviz hesabına; kur değişir. %${L.gecikme*100} gemi 3 gün gecikir.</p>
   ${termAcik('liman')?`<dl><dt>Sonraki gemi</dt><dd>${sure(limanKalk(t)-t)} sonra</dd>${L.ulke.map(u=>{const tk=limanTeklif(u);return`<dt>${u.n}</dt><dd>~${u.gun} gün · €${f(tk.eur)}${u.vergi?` (vergi %${u.vergi*100})`:''}</dd><dd style="grid-column:1/-1;margin-bottom:8px"><button class="btn" data-t="liman:${u.k}" ${tk.kota>=u.kota||S.depo<L.kont||S.kasa<tk.gider?'disabled':''}>Konteyner gönder · navlun ₺${f(tk.gider)} · bu hafta ${tk.kota}/${u.kota}</button></dd>`}).join('')}</dl>`:kilit('liman')}</div>`;
  const yol=(S.term||[]).length?`<div class="tile"><h3>Yoldaki yükler</h3><dl>${S.term.map(x=>`<dt>${x.mod==='gar'?'Tren':x.mod==='hava'?'Uçak':'Gemi'} → ${x.n}</dt><dd>${x.adet} palet · ${t<x.kalk?`kalkışa ${sure(x.kalk-t)}`:`varışa ${sure(x.varis-t)}`}</dd>`).join('')}</dl></div>`:'';
  return yol+gar+hava+liman}
 function navlunGun(){""")
R("  siparisUret:()=>yeniSiparis(),", "  siparisUret:()=>yeniSiparis(),termHTML,termGonder,termAcik,termTeklif:(m,id)=>termTeklif(m,S.siparisler.find(o=>o.id===id)),")
# arayüz: ekran, menü düğmesi, tesis kartı
R(" banka:['Banka','Kredi, mevduat, döviz ve çekler',", " terminal:['Terminal','Gar, havalimanı ve liman · Tekirdağ',()=>CORE.hazir?CORE.termHTML():''],\n banka:['Banka','Kredi, mevduat, döviz ve çekler',")
R(""" <button data-s="banka"><svg""", """ <button data-s="terminal"><svg viewBox="0 0 24 24"><path d="M3 17h18l-2 3H5zM6 17V9h12v8M9 9V6h6v3M9 13h2M13 13h2"/></svg>Terminal</button>
 <button data-s="banka"><svg""")
R("$('#rail').addEventListener('click',e=>{", "$('#scrB').addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(!b||b.disabled)return;const[m,a]=b.dataset.t.split(':');CORE.termGonder(m,a);if(cur==='terminal')$('#scrB').innerHTML=SCR.terminal[2]()});\n$('#rail').addEventListener('click',e=>{",1)
R("""<p>Dokununca terminal ekranı açılır: solda konteyner bilgileri, ortada 3D araç, sağda konteyner listesi.</p>""", """<p>Terminal ekranından ${f.kind==='gar'?'vagon':f.kind==='port'?'konteyner':'kargo'} ayırtılır.</p>""")
R("""'<a class="go" href="https://claude.ai/artifact/QaJD3SyFNiCv1mLXShieyg" target="_blank" rel="noopener">Terminal ekranını aç (gar örneği)</a>'""", """'<button class="go" data-a="term">Terminal ekranını aç</button>'""")
R(" if(a==='zoomf'&&card._f){", " if(a==='term'){card.hidden=true;goScr('terminal')}\n if(a==='zoomf'&&card._f){")
R(" const open=f.kind==='gar'?era>=1:era>=3;", " const open=CORE.hazir?CORE.termAcik(f.kind==='port'?'liman':f.kind==='air'?'hava':'gar'):false;")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch21 tamam')
