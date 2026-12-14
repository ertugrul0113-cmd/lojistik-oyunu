# v1.9 mobilya hattı (Bant 3): sunta hattının ürününden mobilya üretir.
# Açılış: Ulusal firma dönemi + sunta hattı kurulu + ₺15M satış. Kurulum ₺6M, kalifiye ekip ayda ₺160.000, +30 kW.
# Palet başına 2 palet sunta + ₺2.500 aksesuar ve boya; vardiyada 6 palet. Fiyat keresteden 2,6 kat.
# Siparişlerin %25'i mobilya (4-8 palet), yalnız kapalı kasa dorse ya da kamyonla taşınır, pazara satılmaz.
# Zor oyun: sunta siparişleriyle aynı suntayı paylaşır; talep ve araç yoksa ₺6M yatırım depoda bekler. ~12 ayda öder.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("  sunta:{fiyat:3500000,", "  mobilya:{fiyat:6000000,maas:160000,kw:30,palet:6,suntaPalet:2,aksesuar:2500,oran:.25,fiyatOran:2.6,adetler:[4,5,6,6,8],hedef:{donem:2,ciro:15000000}},\n  sunta:{fiyat:3500000,")
R(" const stok=o=>o&&o.navlun?1e9:o&&o.urun==='sunta'?(S.sunta||0):S.depo, stokDus=(o,n)=>{if(o&&o.navlun)return;if(o&&o.urun==='sunta')S.sunta=Math.max(0,(S.sunta||0)-n);else S.depo-=n}, depoTop=()=>S.depo+(S.sunta||0);",
  " const stok=o=>o&&o.navlun?1e9:o&&o.urun==='sunta'?(S.sunta||0):o&&o.urun==='mobilya'?(S.mob||0):S.depo, stokDus=(o,n)=>{if(o&&o.navlun)return;if(o&&o.urun==='sunta')S.sunta=Math.max(0,(S.sunta||0)-n);else if(o&&o.urun==='mobilya')S.mob=Math.max(0,(S.mob||0)-n);else S.depo-=n}, depoTop=()=>S.depo+(S.sunta||0)+(S.mob||0);\n const yukTur=o=>o&&(o.navlun?o.navlun.tur:o.urun==='mobilya'?'mobilya':null);")
R("const adet=o&&o.navlun&&a&&!dorseUygun(a,o.navlun.tur)?0:", "const adet=yukTur(o)&&a&&!dorseUygun(a,yukTur(o))?0:")
R("   if(tk.adet<1){msg(`Depoda ${tk.o&&tk.o.urun==='sunta'?'sunta':'kereste'} yok.", "   if(tk.adet<1&&tk.o&&tk.o.urun==='mobilya'&&tk.a&&!dorseUygun(tk.a,'mobilya')){msg('Mobilya yalnız kapalı kasa dorse ya da kamyonla taşınır: boştaki araç uymuyor');return null}\n   if(tk.adet<1){msg(`Depoda ${tk.o&&tk.o.urun||'kereste'} yok.")
R("const adet=o&&o.navlun?0:Math.min(F.yukKap,", "const adet=o&&o.navlun?0:o&&o.urun==='mobilya'&&!F.kapali?0:Math.min(F.yukKap,")
# uygun dorseli boş araç önce seçilir
R("function aracBos(km){const L=S.araclar.filter(a=>!S.yolda.some(y=>y.arac===a.id));", "function aracBos(km,tur){const L0=S.araclar.filter(a=>!S.yolda.some(y=>y.arac===a.id)),L1=tur?L0.filter(a=>dorseUygun(a,tur)):L0,L=L1.length?L1:L0;")
R(":donus?aracDonus(k,km):aracBos(km)", ":donus?aracDonus(k,km):aracBos(km,yukTur(o0))")
# üretim
R("   // sunta bandı (Bant 2)", r"""   // mobilya bandı (Bant 3): suntadan, kalifiye ekiple
   if(S.mobHat){const U=AYAR.mobilya;let mb=!vard?'vardiya':(S.sunta||0)<U.suntaPalet?'sunta':'calisiyor';
    if(mb!==S.mobB){const e=S.mobB;S.mobB=mb;if(e&&mb==='sunta')msg('Mobilya bandı durdu: depoda sunta yok.');emit('bant',S.bant)}
    if(mb==='calisiyor'){S.progM=(S.progM||0)+dm*U.palet/(8*60);while(S.progM>=1&&(S.sunta||0)>=U.suntaPalet){S.progM-=1;S.sunta-=U.suntaPalet;S.mob=(S.mob||0)+1;S.kasa-=U.aksesuar;S.toplamGider+=U.aksesuar;pl('mobilya',-U.aksesuar);gs().urM=(gs().urM||0)+1;S.bugun.uretilenM=(S.bugun.uretilenM||0)+1;emit('palet')}}
    {const m=U.maas*(S.maasC||1);pl('maas',-m*dm/(AYAR.ayGun*1440))}}
   // sunta bandı (Bant 2)""")
R("+(S.suntaHat&&S.suntaB==='calisiyor'?AYAR.sunta.kw:0)", "+(S.suntaHat&&S.suntaB==='calisiyor'?AYAR.sunta.kw:0)+(S.mobHat&&S.mobB==='calisiyor'?AYAR.mobilya.kw:0)")
R("...(S.suntaHat?[['Sunta hattı ekibi (Bant 2)',", "...(S.mobHat?[['Mobilya ekibi (Bant 3, kalifiye)',Math.round(AYAR.mobilya.maas*(S.maasC||1))]]:[]),...(S.suntaHat?[['Sunta hattı ekibi (Bant 2)',")
# siparişler
R("  if(!k&&!ihr&&!buyuk&&S.suntaHat&&Math.random()<AYAR.sunta.oran){", "  if(!k&&!ihr&&!buyuk&&S.mobHat&&Math.random()<AYAR.mobilya.oran){const U=AYAR.mobilya;o.urun='mobilya';o.adet=o.top=U.adetler[Math.floor(Math.random()*U.adetler.length)];o.fiyat=Math.round(o.fiyat*U.fiyatOran/10)*10}\n  else if(!k&&!ihr&&!buyuk&&S.suntaHat&&Math.random()<AYAR.sunta.oran){")
# api ve Yönetim kartı
R("  talasAl(){", r"""  mobilyaKur(){const U=AYAR.mobilya;if(S.mobHat)return false;if(!S.suntaHat){msg('Mobilya hattı için önce sunta hattı kurulmalı');return false}if(!hedefListe(U.hedef).tamam){msg('Mobilya hattı kilitli: önce hedefi tamamla');return false}if(!api.harca(U.fiyat,'Mobilya hattı (Bant 3) kurulumu'))return false;S.mobHat=1;S.mob=S.mob||0;msg(`Mobilya hattı kuruldu: vardiyada ${U.palet} palet, palet başına ${U.suntaPalet} palet sunta ve ₺${f(U.aksesuar)} aksesuar. Kalifiye ekip ayda ₺${f(U.maas)}.`);kaydet();emit('bant',S.bant);return true},
  mobilyaHTML(){const U=AYAR.mobilya,h=hedefListe(U.hedef);
   if(!S.mobHat)return`<div class="tile"><h3>Mobilya hattı (Bant 3)</h3><p>Suntadan dolap ve masa üretir. Vardiyada ${U.palet} palet; palet başına ${U.suntaPalet} palet sunta ve ₺${f(U.aksesuar)} aksesuar ve boya. Fiyatı keresteden ${String(U.fiyatOran).replace('.',',')} kat. Mobilya siparişleri ayrı gelir (4–8 palet), yalnız kapalı kasa dorse ya da kamyonla taşınır, pazara satılmaz.</p>
    <dl><dt>Kurulum</dt><dd>₺${f(U.fiyat)}</dd><dt>Kalifiye ekip</dt><dd>ayda ₺${f(U.maas)}</dd><dt>Elektrik</dt><dd>+${U.kw} kW</dd></dl>
    <ul class="goal"><li class="${S.suntaHat?'ok':''}">Sunta hattı kurulu</li>${h.r.map(x=>`<li class="${x.v>=x.h?'ok':''}">${x.ad}${x.h>=1e5?` (%${Math.floor(Math.min(1,x.v/x.h)*100)})`:` (${Math.min(x.v,x.h)}/${x.h})`}</li>`).join('')}</ul>
    <button class="btn" data-y="mobilya" ${h.tamam&&S.suntaHat&&S.kasa>=U.fiyat?'':'disabled'}>${h.tamam&&S.suntaHat?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button></div>`;
   const sb={calisiyor:'çalışıyor',vardiya:'vardiya dışı',sunta:'sunta yok'}[S.mobB]||'bekliyor';
   return`<div class="tile"><h3>Mobilya hattı (Bant 3)</h3><dl><dt>Durum</dt><dd class="${S.mobB==='calisiyor'?'up':S.mobB==='vardiya'?'':'dn'}">${sb}</dd><dt>Depoda sunta</dt><dd>${S.sunta||0} palet · ${Math.floor((S.sunta||0)/U.suntaPalet)} palete yeter</dd><dt>Depoda mobilya</dt><dd>${S.mob||0} palet</dd><dt>Bugün</dt><dd>${S.bugun.uretilenM||0} palet</dd><dt>Ortak depo</dt><dd>${depoTop()} / ${AYAR.depoKap} palet</dd></dl>
    <p>Mobilya bandı suntayı sunta siparişlerinden önce kullanır. Sunta siparişin varsa depoyu izle.</p></div>`},
  talasAl(){""")
R("return olayHTML()+gm+mu+ik+sat+api.suntaHTML()}", "return olayHTML()+gm+mu+ik+sat+api.suntaHTML()+api.mobilyaHTML()}")
R("if(b.dataset.y==='talas')CORE.talasAl();", "if(b.dataset.y==='talas')CORE.talasAl();if(b.dataset.y==='mobilya')CORE.mobilyaKur();")
R("tutkal:'Sunta: talaş ve tutkal',", "tutkal:'Sunta: talaş ve tutkal',mobilya:'Mobilya: aksesuar ve boya',")
# arayüz
R("palet${o.navlun?' navlun':o.urun==='sunta'?' sunta':''}", "palet${o.navlun?' navlun':o.urun&&o.urun!=='kereste'?' '+o.urun:''}")
R("{const so=sel&&CORE.siparis(sel.k),su=so&&so.urun==='sunta';", "{const so=sel&&CORE.siparis(sel.k),su=so&&so.urun&&so.urun!=='kereste'&&!so.navlun;")
R("Gönderemezsin: depoda ${su?'sunta':'kereste'} yok. ${su?'Sunta hattı':'Bant'} üretince", "Gönderemezsin: depoda ${su?so.urun:'kereste'} yok. ${su?(so.urun==='mobilya'?'Mobilya hattı':'Sunta hattı'):'Bant'} üretince")
R("<dt>Depo</dt><dd>${S.depo}${S.suntaHat?' + '+(S.sunta||0)+' sunta':''} / ${AYAR.depoKap} palet</dd>", "<dt>Depo</dt><dd>${S.depo}${S.suntaHat?' + '+(S.sunta||0)+' sunta':''}${S.mobHat?' + '+(S.mob||0)+' mobilya':''} / ${AYAR.depoKap} palet</dd>")
R("<dt>Depo</dt><dd>${S.depo}${S.suntaHat?' kereste + '+(S.sunta||0)+' sunta':''}", "<dt>Depo</dt><dd>${S.depo}${S.suntaHat?' kereste + '+(S.sunta||0)+' sunta':''}${S.mobHat?' + '+(S.mob||0)+' mobilya':''}")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch22 tamam')
