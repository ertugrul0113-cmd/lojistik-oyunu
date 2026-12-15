# v3.4 (2026-12-15): Metal hattı (Bant 8): çelik raf sistemleri ve profil.
#  Açılış: İhracatçı dönemi + ₺90M satış (game_patch42: ₺160M). Kurulum ₺14M (krediyle de), ekip ayda ₺260.000, +90 kW (en çok elektrik yakan hat).
#  Vardiyada 6 palet, fiyat keresteden 3,6 kat. Palet başına 0,5 ton sac.
#  ZOR OYUN:
#   - Hammadde stokla: sac bobini (24 t) dolarla peşin alınır ($640/t, kurla değişir, + ₺12.000 nakliye), 3 günde gelir.
#     Otomatik tedarik yok: sac biterse bant durur. Sac sahası en çok 72 ton (yoldakiler dahil). Nakit önden bağlanır.
#   - Uzun ve ağır profil: yalnız açık kasa dorseli tır taşır; kamyon, diğer dorseler ve nakliye firması olmaz. Pazara satılmaz.
#  Siparişlerin %20'si metal (6–16 palet). Rakip kereste firmaları teklif vermez. Liman: 20 palet, DE/US/AE ister.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("  yapi:{fiyat:10000000", "  metal:{fiyat:14000000,maas:260000,kw:90,palet:6,sacPalet:.5,sacUsd:640,bobin:24,nakliye:12000,sure:4320,saha:72,oran:.2,fiyatOran:3.6,adetler:[6,8,10,12,16],hedef:{donem:3,ciro:90000000}},\n  yapi:{fiyat:10000000")
# depo ve yük türü
R("o&&o.urun==='yapı'?(S.yapi||0):S.depo,", "o&&o.urun==='yapı'?(S.yapi||0):o&&o.urun==='metal'?(S.metal||0):S.depo,")
R("else if(o&&o.urun==='yapı')S.yapi=Math.max(0,(S.yapi||0)-n);else S.depo-=n}", "else if(o&&o.urun==='yapı')S.yapi=Math.max(0,(S.yapi||0)-n);else if(o&&o.urun==='metal')S.metal=Math.max(0,(S.metal||0)-n);else S.depo-=n}")
R("+(S.kimya||0)+(S.yapi||0);", "+(S.kimya||0)+(S.yapi||0)+(S.metal||0);")
R("o.urun==='yapı'?'yapı':null);", "o.urun==='yapı'?'yapı':o.urun==='metal'?'metal':null);")
R("o&&(o.urun==='kimya'||", "o&&(o.urun==='kimya'||o.urun==='metal'||")
R("mal:['kereste','seramik','yapı'],not:'Platform: ağır yük, yapı malzemesi. Mobilya, kâğıt, tekstil taşımaz.'", "mal:['kereste','seramik','yapı','metal'],not:'Platform: ağır ve uzun yük. Metal profil yalnız bununla taşınır. Mobilya, kâğıt, tekstil taşımaz.'")
R("   if(tk.adet<1&&tk.o&&tk.o.urun==='yapı'&&tk.a&&!dorseUygun(tk.a,'yapı')){",
  "   if(tk.adet<1&&tk.o&&tk.o.urun==='metal'&&tk.a&&!dorseUygun(tk.a,'metal')){msg('Metal profil uzun ve ağır: yalnız açık kasa dorseli tırla taşınır');return null}\n   if(tk.adet<1&&tk.o&&tk.o.urun==='yapı'&&tk.a&&!dorseUygun(tk.a,'yapı')){")
# üretim ve sac gelişi
R("   // yapı bandı (Bant 7):", r"""   // metal bandı (Bant 8): sac bobini stoktan, bobin dolarla peşin alınır, 3 günde gelir
   if(S.metHat){const U=AYAR.metal;
    if((S.sacYol||[]).length){const gel=S.sacYol.filter(x=>x.t<=t);if(gel.length){S.sacYol=S.sacYol.filter(x=>x.t>t);for(const x of gel){S.sac=+((S.sac||0)+x.ton).toFixed(2);msg(`Sac bobini geldi: ${x.ton} ton. Sahada ${S.sac} ton sac var.`)}}}
    let tb=S.metDur?'durdu':!vard?'vardiya':(S.sac||0)<U.sacPalet?'sac':depoTop()>=AYAR.depoKap?'dolu':'calisiyor';
    if(tb!==S.metB){const e=S.metB;S.metB=tb;if(e&&tb==='sac')msg(`Metal bandı durdu: sac bitti. Bobin ${Math.round(U.sure/1440)} günde gelir.`);if(e&&tb==='dolu')msg('Metal bandı durdu: depo dolu.');emit('bant',S.bant)}
    if(tb==='calisiyor'){S.progT=(S.progT||0)+dm*U.palet/(8*60);while(S.progT>=1&&(S.sac||0)>=U.sacPalet&&depoTop()<AYAR.depoKap){S.progT-=1;S.metal=(S.metal||0)+1;S.sac=+(S.sac-U.sacPalet).toFixed(2);gs().urT=(gs().urT||0)+1;S.bugun.uretilenT=(S.bugun.uretilenT||0)+1;emit('palet')}}
    {const m=U.maas*(S.maasC||1);pl('maas',-m*dm/(AYAR.ayGun*1440))}}
   // yapı bandı (Bant 7):""")
R("+(S.yapiHat&&S.yapiB==='calisiyor'?AYAR.yapi.kw:0)", "+(S.yapiHat&&S.yapiB==='calisiyor'?AYAR.yapi.kw:0)+(S.metHat&&S.metB==='calisiyor'?AYAR.metal.kw:0)")
R("...(S.yapiHat?[['Yapı malzemesi ekibi (Bant 7)',", "...(S.metHat?[['Metal ekibi (Bant 8)',Math.round(AYAR.metal.maas*(S.maasC||1))]]:[]),...(S.yapiHat?[['Yapı malzemesi ekibi (Bant 7)',")
R(" const yapiKis=(g)=>", r""" const sacYolda=()=>(S.sacYol||[]).reduce((a,x)=>a+x.ton,0);
 const sacTeklif=()=>{const U=AYAR.metal,usd=U.bobin*U.sacUsd;return{usd,tl:Math.round(usd*kur('usd')*(1+AYAR.doviz.makas))+U.nakliye,ton:U.bobin,palet:Math.floor(U.bobin/U.sacPalet)}};
 function metalGun(){if(!S.metHat||S.metDur)return;const U=AYAR.metal,gun=U.palet*vIdx()*U.sacPalet;if((S.sac||0)<gun&&!sacYolda())emit('kilit',`Dikkat: sahada ${S.sac||0} ton sac var, metal bandına yarın ${gun} ton lazım ve yolda bobin yok. Bobin ${Math.round(U.sure/1440)} günde gelir: Yönetim > Metal hattı'ndan sac bobini al.`)}
 const yapiKis=(g)=>""")
R("tekstilGun();kilitUyari();", "tekstilGun();metalGun();kilitUyari();")
# siparişler
R("  else if(!k&&!ihr&&!buyuk&&S.yapiHat&&", "  else if(!k&&!ihr&&!buyuk&&S.metHat&&Math.random()<AYAR.metal.oran){const U=AYAR.metal;o.urun='metal';o.adet=o.top=U.adetler[Math.floor(Math.random()*U.adetler.length)];o.fiyat=Math.round(o.fiyat*U.fiyatOran/10)*10}\n  else if(!k&&!ihr&&!buyuk&&S.yapiHat&&")
R("o.urun!=='yapı'&&rakipSec", "o.urun!=='yapı'&&o.urun!=='metal'&&rakipSec")
# liman
R(",'yapı':{ad:'Yapı malzemesi',oran:1.5,kont:18,hat:'yapiHat',not:'ağır, 26 t'}", ",'yapı':{ad:'Yapı malzemesi',oran:1.5,kont:18,hat:'yapiHat',not:'ağır, 26 t'},metal:{ad:'Metal',oran:3.6,kont:20,hat:'metHat',not:'raf ve profil'}")
R("US:{sunta:.95,mobilya:1.15,kimya:1.1}", "US:{sunta:.95,mobilya:1.15,kimya:1.1,metal:1.15}")
R("AE:{kereste:1.1,mobilya:1.2,'gıda':1.25,kimya:1.2,'yapı':1.3}", "AE:{kereste:1.1,mobilya:1.2,'gıda':1.25,kimya:1.2,'yapı':1.3,metal:1.1}")
# yatırım
R("  yapi:{ad:'Yapı malzemesi hattı (Bant 7)',", "  metal:{ad:'Metal hattı (Bant 8)',fiyat:()=>AYAR.metal.fiyat,kur:()=>api.metalKur(),acik:()=>!S.metHat},\n  yapi:{ad:'Yapı malzemesi hattı (Bant 7)',")
# api
R("  yapiKis:g=>yapiKis(g),", r"""  sacTeklif:()=>sacTeklif(),
  metalKur(){const U=AYAR.metal;if(S.metHat)return false;if(!hedefListe(U.hedef).tamam){msg('Metal hattı kilitli: önce hedefi tamamla');return false}if(!api.harca(U.fiyat,'Metal hattı (Bant 8) kurulumu'))return false;S.metHat=1;S.metal=S.metal||0;S.sac=S.sac||0;S.sacYol=S.sacYol||[];msg(`Metal hattı kuruldu: vardiyada ${U.palet} palet. Sahada sac yok: ilk sac bobinini al (${U.bobin} ton, ${Math.round(U.sure/1440)} günde gelir). Metal yalnız açık kasa dorseyle taşınır.`);kaydet();emit('bant',S.bant);return true},
  metalDur(){S.metDur=S.metDur?0:1;msg(S.metDur?'Metal bandı durduruldu: sac harcanmıyor, ekip maaşı yine ödenir':'Metal bandı çalışıyor');kaydet();emit('bant',S.bant)},
  sacAl(){const U=AYAR.metal,tk=sacTeklif();if(!S.metHat)return false;if((S.sac||0)+sacYolda()+U.bobin>U.saha){msg(`Sac sahası dolu: sahada ve yolda en çok ${U.saha} ton olabilir`);return false}
   if(!api.harca(tk.tl,`Sac bobini ${U.bobin} ton ($${f(tk.usd)}) + nakliye`,'metal'))return false;S.sacYol=[...(S.sacYol||[]),{t:T()+U.sure,ton:U.bobin}];msg(`Sac bobini yola çıktı: ${U.bobin} ton, ${Math.round(U.sure/1440)} gün sonra gelir (₺${f(tk.tl)})`);emit('bant',S.bant);return true},
  metalHTML(){const U=AYAR.metal,h=hedefListe(U.hedef),tk=sacTeklif(),pm=Math.round(tk.tl/tk.palet);
   const mal=`<p>Sac bobini ${U.bobin} ton = ${tk.palet} palet: <b>₺${f(tk.tl)}</b> ($${U.sacUsd}/t × kur + ₺${f(U.nakliye)} nakliye), ${Math.round(U.sure/1440)} günde gelir. Palet başına ~₺${f(pm)}. Dolar yükselirse sac da pahalanır.</p>`;
   if(!S.metHat)return`<div class="tile"><h3>Metal hattı (Bant 8)</h3><p>Çelik raf sistemleri ve profil. Vardiyada ${U.palet} palet, fiyatı keresteden ${String(U.fiyatOran).replace('.',',')} kat. En çok elektrik yakan hat: +${U.kw} kW.</p>${mal}
    <p style="color:var(--a)"><b>Risk:</b> sac stokla gelir ve otomatik tedarik yok: bobini önceden, peşin almazsan bant durur. Sac sahası en çok ${U.saha} ton. Metal yalnız açık kasa dorseli tırla taşınır; kamyon, diğer dorseler ve nakliye firması olmaz, pazara satılmaz.</p>
    <dl><dt>Kurulum</dt><dd>₺${f(U.fiyat)}</dd><dt>Ekip</dt><dd>ayda ₺${f(U.maas)}</dd><dt>Elektrik</dt><dd>+${U.kw} kW</dd></dl>
    <ul class="goal">${h.r.map(x=>`<li class="${x.v>=x.h?'ok':''}">${x.ad}${x.h>=1e5?` (%${Math.floor(Math.min(1,x.v/x.h)*100)})`:x.h>1?` (${Math.min(x.v,x.h)}/${x.h})`:''}</li>`).join('')}</ul>
    <button class="btn" data-y="metal" ${h.tamam&&S.kasa>=U.fiyat?'':'disabled'}>${h.tamam?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button>${h.tamam?yatButon('metal'):''}</div>`;
   const sb={calisiyor:'çalışıyor',vardiya:'vardiya dışı',dolu:'depo dolu',sac:'sac bitti'}[S.metB]||'bekliyor',dur=S.metDur,yol=sacYolda(),dolu=(S.sac||0)+yol+U.bobin>U.saha;
   return`<div class="tile"><h3>Metal hattı (Bant 8)</h3><dl><dt>Durum</dt><dd class="${dur?'dn':S.metB==='calisiyor'?'up':S.metB==='vardiya'?'':'dn'}">${dur?'durduruldu':sb}</dd><dt>Sahada sac</dt><dd>${S.sac||0} ton (~${Math.floor((S.sac||0)/U.sacPalet)} palet)</dd><dt>Yolda sac</dt><dd>${yol?yol+' ton · '+(S.sacYol||[]).map(x=>sure(Math.max(0,x.t-T()))).join(', '):'yok'}</dd><dt>Depoda metal</dt><dd>${S.metal||0} palet</dd><dt>Bugün</dt><dd>${S.bugun.uretilenT||0} palet</dd></dl>${mal}
    <button class="btn" data-y="sacAl" ${dolu||S.kasa<tk.tl?'disabled':''}>${dolu?`Saha dolu (en çok ${U.saha} t)`:`Sac bobini al · ₺${f(tk.tl)}`}</button>
    <button class="btn sec" data-y="metDur">${dur?'Bandı çalıştır':'Bandı durdur'}</button>
    <p>Durdurunca sac harcanmaz, ekip maaşı yine ödenir.</p></div>`},
  yapiKis:g=>yapiKis(g),""")
R("+api.kimyaHTML()+api.yapiHTML()", "+api.kimyaHTML()+api.yapiHTML()+api.metalHTML()")
R("if(b.dataset.y==='yapi')CORE.yapiKur();", "if(b.dataset.y==='yapi')CORE.yapiKur();if(b.dataset.y==='metal')CORE.metalKur();if(b.dataset.y==='metDur')CORE.metalDur();if(b.dataset.y==='sacAl')CORE.sacAl();")
R("yapi:'Yapı: çimento, kum, alçı',", "yapi:'Yapı: çimento, kum, alçı',metal:'Metal: sac bobini ($)',")
R("+satir('Yapı malzemesi hattı (Bant 7)',", "+satir('Metal hattı (Bant 8)',AYAR.metal.hedef,!!S.metHat||undefined,S.metHat?'kuruldu':`₺${f(AYAR.metal.fiyat)} · sac stokla, açık kasa dorse`)+satir('Yapı malzemesi hattı (Bant 7)',")
R("${S.yapiHat?' + '+(S.yapi||0)+' yapı':''}", "${S.yapiHat?' + '+(S.yapi||0)+' yapı':''}${S.metHat?' + '+(S.metal||0)+' metal':''}", 2)
R("so.urun==='yapı'?'yapı hattı'", "so.urun==='metal'?'metal hattı':so.urun==='yapı'?'yapı hattı'")
# ürün görseli: palet üstünde mavi-turuncu raf dikmeleri ve gri profil demeti
R("const URUN_CIZ={", """const URUN_CIZ={
metal:`<rect x="4" y="38" width="40" height="5" fill="#a8702f"/><g fill="#9aa3ad" stroke="#5f6872" stroke-width="1"><rect x="5" y="32" width="38" height="3"/><rect x="5" y="28" width="38" height="3"/><rect x="5" y="24" width="38" height="3"/></g><rect x="8" y="8" width="3" height="16" fill="#2f6fd0"/><rect x="22" y="8" width="3" height="16" fill="#2f6fd0"/><rect x="8" y="10" width="17" height="2.5" fill="#f08c1a"/><rect x="8" y="17" width="17" height="2.5" fill="#f08c1a"/><path d="M30 24l6-14 6 14" fill="none" stroke="#5f6872" stroke-width="2"/>`,""")
# kapalıyken sac bobini de tomruk tırı gibi yolda ilerler
R("  for(const x of (S.tomrukYolda||[])){x.t0-=dk;n++}", "  for(const x of (S.tomrukYolda||[])){x.t0-=dk;n++}\n  for(const x of (S.sacYol||[])){x.t-=dk;n++}")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch40 tamam')
