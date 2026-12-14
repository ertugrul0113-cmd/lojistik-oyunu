# v1.8 ikinci ürün hattı: sunta (Bant 2). Kereste bandı her palette 0,6 ton talaş bırakır (silo 60 ton);
# sunta hattı palet başına 1,2 ton talaş + ₺900 tutkal harcar, vardiyada 8 palet üretir, aynı vardiya düzeniyle çalışır.
# Açılış: Bölge firması dönemi + ₺6M kereste satışı; kurulum ₺3,5M, ekip ayda ₺85.000, +45 kW.
# Depo ortak (kereste + sunta ≤ depo kapasitesi). Sunta siparişleri şehirlerden ayrı gelir (%35), fiyatı keresteden %20 düşük.
# Zor oyun: hat kendini ancak talaş, depo yeri ve araç yeterse ~10 ayda öder; satılmayan sunta kereste bandını da durdurur.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("  vardiyaDuzen:[", "  sunta:{fiyat:3500000,maas:85000,kw:45,palet:8,talasPalet:1.2,tutkal:900,talasUret:.6,silo:60,talasAl:{ton:20,fiyat:30000},oran:.35,fiyatOran:.8,hedef:{donem:1,ciro:6000000}},\n  vardiyaDuzen:[")
R("  if(H.ciro)r.push(", "  if(H.donem)r.push({ad:`${AYAR.donemler[H.donem].ad} dönemine geç`,v:S.donem||0,h:H.donem});\n  if(H.ciro)r.push(")
# stok yardımcıları
R(" const sipKalan=o=>", " const stok=o=>o&&o.urun==='sunta'?(S.sunta||0):S.depo, stokDus=(o,n)=>{if(o&&o.urun==='sunta')S.sunta=Math.max(0,(S.sunta||0)-n);else S.depo-=n}, depoTop=()=>S.depo+(S.sunta||0);\n const sipKalan=o=>")
# teklif ve gönderme
R("const adet=Math.min(kap,o?sipKalan(o):kap,S.depo);", "const adet=Math.min(kap,o?sipKalan(o):kap,stok(o));")
R("   if(tk.adet<1){msg('Depoda kereste yok. Bant üretince gönderebilirsin.');return null}", "   if(tk.adet<1){msg(`Depoda ${tk.o&&tk.o.urun==='sunta'?'sunta':'kereste'} yok. Bant üretince gönderebilirsin.`);return null}")
R("   S.depo-=tk.adet;S.bugun.giden+=tk.adet;\n", "   stokDus(tk.o,tk.adet);S.bugun.giden+=tk.adet;\n")
R("const y={id:Date.now(),k,n,km,adet:tk.adet,fiyat:tk.fiyat,", "const y={id:Date.now(),urun:tk.o&&tk.o.urun||'kereste',k,n,km,adet:tk.adet,fiyat:tk.fiyat,",2)
R("const adet=Math.min(F.yukKap,o?sipKalan(o):F.yukKap,S.depo);", "const adet=Math.min(F.yukKap,o?sipKalan(o):F.yukKap,stok(o));")
R("   S.depo-=tk.adet;S.bugun.giden+=tk.adet;const yd=", "   stokDus(tk.o,tk.adet);S.bugun.giden+=tk.adet;const yd=")
R("if(S.depo>=Math.min(a.kap,sipKalan(o)))", "if(stok(o)>=Math.min(a.kap,sipKalan(o)))")
# üretim: ortak depo, talaş, sunta bandı
R("if(!vard)b='vardiya';else if(S.depo>=AYAR.depoKap)b='dolu';", "if(!vard)b='vardiya';else if(depoTop()>=AYAR.depoKap)b='dolu';")
R("while(S.prog>=1&&S.besleme>=AYAR.tomrukPalet&&S.depo<AYAR.depoKap){S.prog-=1;S.depo++;",
  "while(S.prog>=1&&S.besleme>=AYAR.tomrukPalet&&depoTop()<AYAR.depoKap){S.prog-=1;S.depo++;S.talas=Math.min(AYAR.sunta.silo,+((S.talas||0)+AYAR.sunta.talasUret).toFixed(2));")
R("kw=E.bazKW+(b==='calisiyor'?E.bantKW:0)+skw", "kw=E.bazKW+(b==='calisiyor'?E.bantKW:0)+(S.suntaHat&&S.suntaB==='calisiyor'?AYAR.sunta.kw:0)+skw")
R("   // yükleyici: dış sahadan iç besleme alanına", r"""   // sunta bandı (Bant 2): aynı vardiya, talaş ve depo yeri ister
   if(S.suntaHat){const U=AYAR.sunta;let sb=!vard?'vardiya':depoTop()>=AYAR.depoKap?'dolu':(S.talas||0)<U.talasPalet?'talas':'calisiyor';
    if(sb!==S.suntaB){const e=S.suntaB;S.suntaB=sb;if(e&&sb==='talas')msg('Sunta bandı durdu: talaş bitti. Talaş al ya da kereste üret.');emit('bant',S.bant)}
    if(sb==='calisiyor'){S.progS=(S.progS||0)+dm*U.palet/(8*60);while(S.progS>=1&&(S.talas||0)>=U.talasPalet&&depoTop()<AYAR.depoKap){S.progS-=1;S.sunta=(S.sunta||0)+1;S.talas=+(S.talas-U.talasPalet).toFixed(2);S.kasa-=U.tutkal;S.toplamGider+=U.tutkal;pl('tutkal',-U.tutkal);gs().urS=(gs().urS||0)+1;S.bugun.uretilenS=(S.bugun.uretilenS||0)+1;emit('palet')}}
    {const m=U.maas*(S.maasC||1);pl('maas',-m*dm/(AYAR.ayGun*1440))}}
   // yükleyici: dış sahadan iç besleme alanına""")
# sunta siparişleri
R("  if(!k&&!ihr&&Math.random()<AYAR.rakipOlasilik){", "  if(!k&&!ihr&&!buyuk&&S.suntaHat&&Math.random()<AYAR.sunta.oran){o.urun='sunta';o.fiyat=Math.round(o.fiyat*AYAR.sunta.fiyatOran/10)*10}\n  if(!k&&!ihr&&Math.random()<AYAR.rakipOlasilik){")
R("·${o.adet} palet kereste".replace('·','· '), "· ${o.adet} palet ${o.urun||'kereste'}")
# ay sonu kalemi
R("...(vardMaas()?[[`Ek vardiya ekipleri", "...(S.suntaHat?[['Sunta hattı ekibi (Bant 2)',Math.round(AYAR.sunta.maas*(S.maasC||1))]]:[]),...(vardMaas()?[[`Ek vardiya ekipleri")
# api
R("  vardiyaBilgi(){", r"""  stokFor:k=>S?stok(api.siparis(k)):0,
  siparisUret:()=>yeniSiparis(),
  suntaKur(){const U=AYAR.sunta;if(S.suntaHat)return false;if(!hedefListe(U.hedef).tamam){msg('Sunta hattı kilitli: önce hedefi tamamla');return false}if(!api.harca(U.fiyat,'Sunta hattı (Bant 2) kurulumu'))return false;S.suntaHat=1;S.sunta=S.sunta||0;S.talas=S.talas||0;msg(`Sunta hattı kuruldu: vardiyada ${U.palet} palet, palet başına ${String(U.talasPalet).replace('.',',')} ton talaş ve ₺${f(U.tutkal)} tutkal. Ekip ayda ₺${f(U.maas)}.`);kaydet();emit('bant',S.bant);return true},
  talasAl(){const A=AYAR.sunta.talasAl;if((S.talas||0)+A.ton>AYAR.sunta.silo){msg('Talaş silosunda yer yok');return false}if(!api.harca(A.fiyat,`Talaş (${A.ton} ton)`,'tutkal'))return false;S.talas=+((S.talas||0)+A.ton).toFixed(2);msg(`${A.ton} ton talaş siloya geldi`);kaydet();emit('bant',S.bant);return true},
  suntaHTML(){const U=AYAR.sunta,h=hedefListe(U.hedef),ac=!!S.suntaHat;
   if(!ac)return`<div class="tile"><h3>Sunta hattı (Bant 2)</h3><p>Kereste bandının talaşından sunta üretir. Vardiyada ${U.palet} palet, palet başına ${String(U.talasPalet).replace('.',',')} ton talaş ve ₺${f(U.tutkal)} tutkal. Sunta siparişleri şehirlerden ayrı gelir, fiyatı keresteden %${Math.round((1-U.fiyatOran)*100)} düşük. Depo ortaktır.</p>
    <dl><dt>Kurulum</dt><dd>₺${f(U.fiyat)}</dd><dt>Ekip</dt><dd>ayda ₺${f(U.maas)}</dd><dt>Elektrik</dt><dd>+${U.kw} kW</dd><dt>Talaş silosu</dt><dd>${f(S.talas||0)} / ${U.silo} ton</dd></dl>
    <ul class="goal">${h.r.map(x=>`<li class="${x.v>=x.h?'ok':''}">${x.ad}${x.h>=1e5?` (%${Math.floor(Math.min(1,x.v/x.h)*100)})`:` (${Math.min(x.v,x.h)}/${x.h})`}</li>`).join('')}</ul>
    <button class="btn" data-y="sunta" ${h.tamam&&S.kasa>=U.fiyat?'':'disabled'}>${h.tamam?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button></div>`;
   const sb={calisiyor:'çalışıyor',vardiya:'vardiya dışı',dolu:'depo dolu',talas:'talaş yok'}[S.suntaB]||'bekliyor';
   return`<div class="tile"><h3>Sunta hattı (Bant 2)</h3><dl><dt>Durum</dt><dd class="${S.suntaB==='calisiyor'?'up':S.suntaB==='vardiya'?'':'dn'}">${sb}</dd><dt>Talaş</dt><dd>${f(Math.floor(S.talas||0))} / ${U.silo} ton · ${Math.floor((S.talas||0)/U.talasPalet)} palete yeter</dd><dt>Depoda sunta</dt><dd>${S.sunta||0} palet</dd><dt>Bugün</dt><dd>${S.bugun.uretilenS||0} palet</dd><dt>Ortak depo</dt><dd>${depoTop()} / ${AYAR.depoKap} palet</dd></dl>
    <p>Kereste bandı her palette ${String(U.talasUret).replace('.',',')} ton talaş bırakır. Yetmezse talaş satın alınır.</p><button class="btn sec" data-y="talas">Talaş al · ${U.talasAl.ton} ton · ₺${f(U.talasAl.fiyat)}</button></div>`},
  vardiyaBilgi(){""")
R("return olayHTML()+gm+mu+ik+sat}", "return olayHTML()+gm+mu+ik+sat+api.suntaHTML()}")
R("if(b.dataset.y.startsWith('olayAl:'))CORE.olayAl(b.dataset.y.slice(7));", "if(b.dataset.y.startsWith('olayAl:'))CORE.olayAl(b.dataset.y.slice(7));if(b.dataset.y==='sunta')CORE.suntaKur();if(b.dataset.y==='talas')CORE.talasAl();")
R("KAT:{satis:'Kereste satışı',", "KAT:{satis:'Kereste ve sunta satışı',tutkal:'Sunta: talaş ve tutkal',")
R("${o.adet} palet kereste · ${o.ihr?'€'+fmt(", "${o.adet} palet ${o.urun||'kereste'} · ${o.ihr?'€'+fmt(")
R("<dt>Depo</dt><dd>${S.depo} / ${CORE.AYAR.depoKap} palet kereste</dd>", "<dt>Depo</dt><dd>${S.depo}${S.suntaHat?' kereste + '+(S.sunta||0)+' sunta':''} / ${CORE.AYAR.depoKap} palet${S.suntaHat?'':' kereste'}</dd>")
R("<dt>Depo</dt><dd>${S.depo} / ${AYAR.depoKap} palet</dd>", "<dt>Depo</dt><dd>${S.depo}${S.suntaHat?' + '+(S.sunta||0)+' sunta':''} / ${AYAR.depoKap} palet</dd>")
# arayüz: sipariş kartı, harita etiketi, gönder düğmesi
R("o.adet} palet kereste</b>", "o.adet} palet ${o.urun||'kereste'}</b>")
R("${urunSvg('kereste',44)}", "${urunSvg(o.urun||'kereste',44)}")
R("<small class=\"o\">Sipariş · ${o.teslim?`kalan ${o.adet}/${o.teslim+o.adet}`:o.adet} palet · ", "<small class=\"o\">Sipariş · ${o.teslim?`kalan ${o.adet}/${o.teslim+o.adet}`:o.adet} palet${o.urun==='sunta'?' sunta':''} · ")
R("if(S.depo<1)return`<button class=\"go\" data-a=\"send\" disabled>Kamyon gönder</button><p class=\"hint\" style=\"color:var(--a)\">Gönderemezsin: depoda kereste yok. Bant üretince gönderebilirsin.</p>`;",
  "{const so=sel&&CORE.siparis(sel.k),su=so&&so.urun==='sunta';if(CORE.stokFor(sel&&sel.k)<1)return`<button class=\"go\" data-a=\"send\" disabled>Kamyon gönder</button><p class=\"hint\" style=\"color:var(--a)\">Gönderemezsin: depoda ${su?'sunta':'kereste'} yok. ${su?'Sunta hattı':'Bant'} üretince gönderebilirsin.</p>`}")
# sunta görseli
R(" 'gıda':`", r""" sunta:`<path d="M5 34l16-7 22 5-16 7z" fill="#6b4320"/>${[0,1,2,3,4].map(i=>`<g transform="translate(0 ${-i*4.6})"><path d="M5 32l16-7 22 5-16 7z" fill="${i%2?'#d9b98a':'#cfa874'}"/><path d="M5 32l22 5v3.6L5 35.6z" fill="#b48a55"/><path d="M27 37l16-7v3.6l-16 7z" fill="#9c7444"/><path d="M8 33l2 .5M13 34.3l1.6.4M18 35.4l2 .5" stroke="#8a6438" stroke-width=".5"/></g>`).join('')}<path d="M15 9.6l4-1.7 3 .7v29l-3-.7-4 1.7z" fill="#e3141b" opacity=".9"/>`,
 'gıda':`""")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch19 tamam')
