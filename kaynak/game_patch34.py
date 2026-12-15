# v3.1 gıda hattı (Bant 4): Trakya süt ürünleri (peynir, yoğurt). Kereste zincirinden bağımsız, kendi riski var.
# Açılış: Ulusal firma + ₺12M kereste satışı + frigorifik dorseli bir araç. Kurulum ₺8M, ekip ayda ₺180.000, +40 kW (soğuk oda).
# Palet başına ₺4.500 süt ve ambalaj (kasadan, üretirken); vardiyada 10 palet. Fiyat keresteden 2,2 kat.
# Siparişlerin %25'i gıda (6-12 palet), yalnız frigorifik dorseyle taşınır (nakliye firmasına verilmez, kamyon taşımaz),
# süresi %25 kısa (soğuk zincir), pazara satılmaz. Rakipler (kereste firmaları) gıdaya teklif vermez.
# ZOR OYUN: depodaki gıdanın her gün %8'i bozulur (raf ömrü): siparişsiz üretim para yakar. Frigo dorse bakımı ve yakıtı pahalı.
# Limandan gıda ihracatı (frigo konteyner, 20 palet). Ayrıca test için CORE.sehirListe().
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("  mobilya:{fiyat:6000000,", "  gida:{fiyat:8000000,maas:180000,kw:40,palet:10,hammadde:4500,oran:.25,fiyatOran:2.2,adetler:[6,8,10,12,12],bozulma:.08,sureC:.75,hedef:{donem:2,ciro:12000000,frigo:1}},\n  mobilya:{fiyat:6000000,")
# depo ve yük türü
R("o&&o.urun==='mobilya'?(S.mob||0):S.depo,", "o&&o.urun==='mobilya'?(S.mob||0):o&&o.urun==='gıda'?(S.gida||0):S.depo,")
R("else if(o&&o.urun==='mobilya')S.mob=Math.max(0,(S.mob||0)-n);else S.depo-=n}", "else if(o&&o.urun==='mobilya')S.mob=Math.max(0,(S.mob||0)-n);else if(o&&o.urun==='gıda')S.gida=Math.max(0,(S.gida||0)-n);else S.depo-=n}")
R("depoTop=()=>S.depo+(S.sunta||0)+(S.mob||0);", "depoTop=()=>S.depo+(S.sunta||0)+(S.mob||0)+(S.gida||0);")
R("const yukTur=o=>o&&(o.navlun?o.navlun.tur:o.urun==='mobilya'?'mobilya':null);", "const yukTur=o=>o&&(o.navlun?o.navlun.tur:o.urun==='mobilya'?'mobilya':o.urun==='gıda'?'gıda':null);")
R("const adet=o&&o.navlun?0:o&&o.urun==='mobilya'&&!F.kapali?0:", "const adet=o&&o.navlun?0:o&&o.urun==='gıda'?0:o&&o.urun==='mobilya'&&!F.kapali?0:")
R("   if(tk.adet<1&&tk.o&&tk.o.urun==='mobilya'&&tk.a&&!dorseUygun(tk.a,'mobilya')){",
  "   if(tk.adet<1&&tk.o&&tk.o.urun==='gıda'&&tk.a&&!dorseUygun(tk.a,'gıda')){msg('Gıda yalnız frigorifik dorseyle taşınır: boştaki araç uymuyor');return null}\n   if(tk.adet<1&&tk.o&&tk.o.urun==='mobilya'&&tk.a&&!dorseUygun(tk.a,'mobilya')){")
# üretim
R("   // mobilya bandı (Bant 3): suntadan, kalifiye ekiple", r"""   // gıda bandı (Bant 4): süt ve ambalaj kasadan
   if(S.gidaHat){const U=AYAR.gida;let gb=!vard?'vardiya':depoTop()>=AYAR.depoKap?'dolu':'calisiyor';
    if(gb!==S.gidaB){const e=S.gidaB;S.gidaB=gb;if(e&&gb==='dolu')msg('Gıda bandı durdu: depo dolu.');emit('bant',S.bant)}
    if(gb==='calisiyor'){S.progG=(S.progG||0)+dm*U.palet/(8*60);while(S.progG>=1){S.progG-=1;S.gida=(S.gida||0)+1;S.kasa-=U.hammadde;S.toplamGider+=U.hammadde;pl('gida',-U.hammadde);gs().urG=(gs().urG||0)+1;S.bugun.uretilenG=(S.bugun.uretilenG||0)+1;emit('palet')}}
    {const m=U.maas*(S.maasC||1);pl('maas',-m*dm/(AYAR.ayGun*1440))}}
   // mobilya bandı (Bant 3): suntadan, kalifiye ekiple""")
R("+(S.mobHat&&S.mobB==='calisiyor'?AYAR.mobilya.kw:0)", "+(S.mobHat&&S.mobB==='calisiyor'?AYAR.mobilya.kw:0)+(S.gidaHat&&(S.gidaB==='calisiyor'||(S.gida||0)>0)?AYAR.gida.kw:0)")
R("...(S.mobHat?[['Mobilya ekibi (Bant 3, kalifiye)',", "...(S.gidaHat?[['Gıda ekibi (Bant 4)',Math.round(AYAR.gida.maas*(S.maasC||1))]]:[]),...(S.mobHat?[['Mobilya ekibi (Bant 3, kalifiye)',")
# bozulma (yeni günde)
R("rakipGun();yatKrediGun();ekipGun();", "rakipGun();yatKrediGun();ekipGun();gidaGun();")
R(" function hedefListe(H){", """ function gidaGun(){if(!S.gidaHat||!(S.gida>0))return;S.gidaBozK=(S.gidaBozK||0)+S.gida*AYAR.gida.bozulma;const n=Math.min(S.gida,Math.floor(S.gidaBozK));if(n<1)return;S.gidaBozK-=n;S.gida-=n;S.gidaBoz=(S.gidaBoz||0)+n;
  msg(`${n} palet gıda bozuldu (raf ömrü, ₺${f(n*AYAR.gida.hammadde)} hammadde boşa gitti): depoda ${S.gida} palet kaldı`)}
 function hedefListe(H){""")
R("  if(H.itibar)r.push(", "  if(H.frigo)r.push({ad:'Frigorifik dorseli bir aracın olsun',v:S.araclar.some(a=>dorseUygun(a,'gıda'))?1:0,h:1});\n  if(H.itibar)r.push(")
# siparişler
R("  else if(!k&&!ihr&&!buyuk&&S.suntaHat&&Math.random()<AYAR.sunta.oran){",
  "  else if(!k&&!ihr&&!buyuk&&S.gidaHat&&Math.random()<AYAR.gida.oran){const U=AYAR.gida;o.urun='gıda';o.adet=o.top=U.adetler[Math.floor(Math.random()*U.adetler.length)];o.fiyat=Math.round(o.fiyat*U.fiyatOran/10)*10}\n  else if(!k&&!ihr&&!buyuk&&S.suntaHat&&Math.random()<AYAR.sunta.oran){")
R("{const x=!k&&!ihr&&rakipSec(c.k);", "{const x=!k&&!ihr&&o.urun!=='gıda'&&rakipSec(c.k);")
R("  if(mg&&c.k===mg.p.k&&!buyuk){o.adet=o.top=Math.round(o.adet*1.2)}S.siparisler.push(o);",
  "  if(o.urun==='gıda')o.son=T()+Math.round((o.son-T())*AYAR.gida.sureC);\n  if(mg&&c.k===mg.p.k&&!buyuk){o.adet=o.top=Math.round(o.adet*1.2)}S.siparisler.push(o);")
# liman: frigo konteyner
R("mobilya:{ad:'Mobilya',oran:2.6,kont:12,hat:'mobHat',not:'hacimli'}},", "mobilya:{ad:'Mobilya',oran:2.6,kont:12,hat:'mobHat',not:'hacimli'},'gıda':{ad:'Gıda',oran:2.2,kont:20,hat:'gidaHat',not:'frigo konteyner'}},")
R("RU:{kereste:.85,sunta:1.1,mobilya:1.05},AE:{kereste:1.1,mobilya:1.2}", "RU:{kereste:.85,sunta:1.1,mobilya:1.05,'gıda':1.15},AE:{kereste:1.1,mobilya:1.2,'gıda':1.25}")
# yatırım kredisi
R("  mobilya:{ad:'Mobilya hattı (Bant 3)',fiyat:()=>AYAR.mobilya.fiyat,kur:()=>api.mobilyaKur(),acik:()=>!S.mobHat&&!!S.suntaHat},",
  "  mobilya:{ad:'Mobilya hattı (Bant 3)',fiyat:()=>AYAR.mobilya.fiyat,kur:()=>api.mobilyaKur(),acik:()=>!S.mobHat&&!!S.suntaHat},\n  gida:{ad:'Gıda hattı (Bant 4)',fiyat:()=>AYAR.gida.fiyat,kur:()=>api.gidaKur(),acik:()=>!S.gidaHat},")
# api: kur ve Yönetim kartı, şehir listesi
R("  talasAl(){", r"""  sehirListe:()=>SEHIR,
  gidaKur(){const U=AYAR.gida;if(S.gidaHat)return false;if(!hedefListe(U.hedef).tamam){msg('Gıda hattı kilitli: önce hedefi tamamla');return false}if(!api.harca(U.fiyat,'Gıda hattı (Bant 4) kurulumu'))return false;S.gidaHat=1;S.gida=S.gida||0;msg(`Gıda hattı kuruldu: vardiyada ${U.palet} palet süt ürünü, palet başına ₺${f(U.hammadde)} süt ve ambalaj. Depodaki gıdanın her gün %${Math.round(U.bozulma*100)}'i bozulur.`);kaydet();emit('bant',S.bant);return true},
  gidaHTML(){const U=AYAR.gida,h=hedefListe(U.hedef),p=x=>'%'+Math.round(x*100);
   if(!S.gidaHat)return`<div class="tile"><h3>Gıda hattı (Bant 4)</h3><p>Trakya çiftliklerinden gelen sütle peynir ve yoğurt üretir. Vardiyada ${U.palet} palet; palet başına ₺${f(U.hammadde)} süt ve ambalaj. Fiyatı keresteden ${String(U.fiyatOran).replace('.',',')} kat. Gıda siparişleri ayrı gelir (6–12 palet), süresi ${p(1-U.sureC)} kısadır, yalnız frigorifik dorseyle taşınır, pazara satılmaz. Rakip kereste firmaları gıdaya teklif vermez.</p>
    <p style="color:var(--a)"><b>Risk:</b> depodaki gıdanın her gün ${p(U.bozulma)}'i bozulur. Sipariş yokken üretmek para yakar.</p>
    <dl><dt>Kurulum</dt><dd>₺${f(U.fiyat)}</dd><dt>Ekip</dt><dd>ayda ₺${f(U.maas)}</dd><dt>Elektrik</dt><dd>+${U.kw} kW (soğuk oda, stok varken hep çalışır)</dd></dl>
    <ul class="goal">${h.r.map(x=>`<li class="${x.v>=x.h?'ok':''}">${x.ad}${x.h>=1e5?` (%${Math.floor(Math.min(1,x.v/x.h)*100)})`:x.h>1?` (${Math.min(x.v,x.h)}/${x.h})`:''}</li>`).join('')}</ul>
    <button class="btn" data-y="gida" ${h.tamam&&S.kasa>=U.fiyat?'':'disabled'}>${h.tamam?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button>${h.tamam?yatButon('gida'):''}</div>`;
   const sb={calisiyor:'çalışıyor',vardiya:'vardiya dışı',dolu:'depo dolu'}[S.gidaB]||'bekliyor',dur=S.gidaDur;
   return`<div class="tile"><h3>Gıda hattı (Bant 4)</h3><dl><dt>Durum</dt><dd class="${dur?'dn':S.gidaB==='calisiyor'?'up':S.gidaB==='vardiya'?'':'dn'}">${dur?'durduruldu':sb}</dd><dt>Depoda gıda</dt><dd>${S.gida||0} palet · yarın ~${Math.floor((S.gida||0)*U.bozulma+(S.gidaBozK||0))} palet bozulur</dd><dt>Bugün</dt><dd>${S.bugun.uretilenG||0} palet</dd><dt>Bozulan (toplam)</dt><dd>${S.gidaBoz||0} palet</dd><dt>Ortak depo</dt><dd>${depoTop()} / ${AYAR.depoKap} palet</dd></dl>
    <button class="btn sec" data-y="gidaDur">${dur?'Bandı çalıştır':'Bandı durdur (sipariş yokken)'}</button>
    <p>Durdurunca süt alınmaz, ekip maaşı yine ödenir. Gıda siparişine boştaki frigorifik dorseli aracı gönder.</p></div>`},
  gidaDur(){S.gidaDur=S.gidaDur?0:1;msg(S.gidaDur?'Gıda bandı durduruldu: süt alınmıyor':'Gıda bandı çalışıyor');kaydet();emit('bant',S.bant)},
  talasAl(){""")
# durdurulmuş bant üretmez
R("let gb=!vard?'vardiya':depoTop()>=AYAR.depoKap?'dolu':'calisiyor';", "let gb=S.gidaDur?'durdu':!vard?'vardiya':depoTop()>=AYAR.depoKap?'dolu':'calisiyor';")
R("api.suntaHTML()+api.mobilyaHTML()", "api.suntaHTML()+api.mobilyaHTML()+api.gidaHTML()")
R("b.dataset.y==='mobilya')CORE.mobilyaKur();", "b.dataset.y==='mobilya')CORE.mobilyaKur();if(b.dataset.y==='gida')CORE.gidaKur();if(b.dataset.y==='gidaDur')CORE.gidaDur();")
R("mobilya:'Mobilya: aksesuar ve boya',", "mobilya:'Mobilya: aksesuar ve boya',gida:'Gıda: süt ve ambalaj',")
R("satir('Mobilya hattı (Bant 3)',AYAR.mobilya.hedef,!!S.mobHat||undefined,S.mobHat?'kuruldu':`₺${f(AYAR.mobilya.fiyat)} · sunta hattı da gerekir`)",
  "satir('Mobilya hattı (Bant 3)',AYAR.mobilya.hedef,!!S.mobHat||undefined,S.mobHat?'kuruldu':`₺${f(AYAR.mobilya.fiyat)} · sunta hattı da gerekir`)+satir('Gıda hattı (Bant 4)',AYAR.gida.hedef,!!S.gidaHat||undefined,S.gidaHat?'kuruldu':`₺${f(AYAR.gida.fiyat)} · süt ürünleri, frigo dorse ister, stok bozulur`)")
# depo yazıları
R("${S.mobHat?' + '+(S.mob||0)+' mobilya':''} / ${AYAR.depoKap} palet</dd>", "${S.mobHat?' + '+(S.mob||0)+' mobilya':''}${S.gidaHat?' + '+(S.gida||0)+' gıda':''} / ${AYAR.depoKap} palet</dd>")
R("${S.mobHat?' + '+(S.mob||0)+' mobilya':''} / ${CORE.AYAR.depoKap} palet", "${S.mobHat?' + '+(S.mob||0)+' mobilya':''}${S.gidaHat?' + '+(S.gida||0)+' gıda':''} / ${CORE.AYAR.depoKap} palet")
# şehir kartı: gıda deposu boşsa doğru yazı
R("${su?(so.urun==='mobilya'?'mobilya hattı':'sunta hattı'):'bant'}", "${su?(so.urun==='mobilya'?'mobilya hattı':so.urun==='gıda'?'gıda hattı':'sunta hattı'):'bant'}")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch34 tamam')
