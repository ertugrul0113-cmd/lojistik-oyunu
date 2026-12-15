# v3.4 (2026-12-15): Yapı malzemesi hattı (Bant 7): Çorlu'da briket, gazbeton ve alçıpan.
#  Açılış: Ulusal firma + ₺50M satış (game_patch42: ₺80M). Kurulum ₺10M (krediyle de), ekip ayda ₺240.000, +60 kW.
#  Vardiyada 14 palet (çok üretir, az kazandırır): fiyat keresteden 1,5 kat, palet başına ₺3.400 çimento, kum ve alçı.
#  ZOR OYUN:
#   - Müteahhit siparişleri büyük (10–30 palet): bir sipariş birkaç sefer ister, tırları bağlar.
#   - Siparişlerin %60'ı 60 gün vadeli müteahhit çeki (%10 fazla ama karşılıksız riski %8–25). Nakit geç gelir.
#   - Kış (Aralık–Şubat) şantiyeler yavaşlar: yapı siparişi %30'una iner, fiyat −%10. Kışın üretilen yapı malzemesi depoda bekler.
#   - Ağır yük: yalnız tenteli ya da açık kasa dorseli tır ya da nakliye firması taşır; kamyon ve kapalı kasa olmaz. Pazara satılmaz.
#  Açık kasa dorseye ilk kez gerçek bir iş çıkar. Rakip kereste firmaları teklif vermez.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("  kimya:{fiyat:9000000", "  yapi:{fiyat:10000000,maas:240000,kw:60,palet:14,hammadde:3400,oran:.3,kisOran:.3,kisFiyat:.9,kis:[12,1,2],fiyatOran:1.5,adetler:[10,14,18,24,30],sureC:1.6,cekOran:.6,cekVade:60,cekPrim:1.1,cekRisk:[.08,.15,.25],hedef:{donem:2,ciro:50000000}},\n  kimya:{fiyat:9000000")
# depo ve yük türü
R("o&&o.urun==='kimya'?(S.kimya||0):S.depo,", "o&&o.urun==='kimya'?(S.kimya||0):o&&o.urun==='yapı'?(S.yapi||0):S.depo,")
R("else if(o&&o.urun==='kimya')S.kimya=Math.max(0,(S.kimya||0)-n);else S.depo-=n}", "else if(o&&o.urun==='kimya')S.kimya=Math.max(0,(S.kimya||0)-n);else if(o&&o.urun==='yapı')S.yapi=Math.max(0,(S.yapi||0)-n);else S.depo-=n}")
R("+(S.gida||0)+(S.tekstil||0)+(S.kimya||0);", "+(S.gida||0)+(S.tekstil||0)+(S.kimya||0)+(S.yapi||0);")
R("o.urun==='kimya'?'kimya':null);", "o.urun==='kimya'?'kimya':o.urun==='yapı'?'yapı':null);")
R("mal:['kereste','kâğıt','ambalaj','seramik','kimya']", "mal:['kereste','kâğıt','ambalaj','seramik','kimya','yapı']")
R("mal:['kereste','seramik'],not:'Platform: ağır yük. Mobilya, kâğıt, tekstil taşımaz.'", "mal:['kereste','seramik','yapı'],not:'Platform: ağır yük, yapı malzemesi. Mobilya, kâğıt, tekstil taşımaz.'")
R("   if(tk.adet<1&&tk.o&&tk.o.urun==='kimya'&&tk.a&&!dorseUygun(tk.a,'kimya')){",
  "   if(tk.adet<1&&tk.o&&tk.o.urun==='yapı'&&tk.a&&!dorseUygun(tk.a,'yapı')){msg('Yapı malzemesi ağır yük: yalnız tenteli ya da açık kasa dorseli tırla taşınır, kamyon ve kapalı kasa olmaz');return null}\n   if(tk.adet<1&&tk.o&&tk.o.urun==='kimya'&&tk.a&&!dorseUygun(tk.a,'kimya')){")
# üretim
R("   // kimya bandı (Bant 6): hammadde dolarla", r"""   // yapı bandı (Bant 7): çimento, kum, alçı kasadan; çok üretir, az kazandırır
   if(S.yapiHat){const U=AYAR.yapi;let tb=S.yapiDur?'durdu':!vard?'vardiya':depoTop()>=AYAR.depoKap?'dolu':'calisiyor';
    if(tb!==S.yapiB){const e=S.yapiB;S.yapiB=tb;if(e&&tb==='dolu')msg('Yapı bandı durdu: depo dolu.');emit('bant',S.bant)}
    if(tb==='calisiyor'){S.progY=(S.progY||0)+dm*U.palet/(8*60);while(S.progY>=1&&depoTop()<AYAR.depoKap){S.progY-=1;S.yapi=(S.yapi||0)+1;S.kasa-=U.hammadde;S.toplamGider+=U.hammadde;pl('yapi',-U.hammadde);gs().urY=(gs().urY||0)+1;S.bugun.uretilenY=(S.bugun.uretilenY||0)+1;emit('palet')}}
    {const m=U.maas*(S.maasC||1);pl('maas',-m*dm/(AYAR.ayGun*1440))}}
   // kimya bandı (Bant 6): hammadde dolarla""")
R("+(S.kimHat&&S.kimB==='calisiyor'?AYAR.kimya.kw:0)", "+(S.kimHat&&S.kimB==='calisiyor'?AYAR.kimya.kw:0)+(S.yapiHat&&S.yapiB==='calisiyor'?AYAR.yapi.kw:0)")
R("...(S.kimHat?[['Kimya ekibi ve çevre izni (Bant 6)',", "...(S.yapiHat?[['Yapı malzemesi ekibi (Bant 7)',Math.round(AYAR.yapi.maas*(S.maasC||1))]]:[]),...(S.kimHat?[['Kimya ekibi ve çevre izni (Bant 6)',")
R(" const kimAcik=()=>", " const yapiKis=(g)=>AYAR.yapi.kis.includes(takvimAy(g));\n const kimAcik=()=>")
# siparişler: büyük, çoğu 60 gün vadeli çekle; kışın seyrek ve ucuz
R("  else if(!k&&!ihr&&!buyuk&&S.kimHat&&Math.random()<AYAR.kimya.oran)",
  "  else if(!k&&!ihr&&!buyuk&&S.yapiHat&&Math.random()<AYAR.yapi.oran*(yapiKis()?AYAR.yapi.kisOran:1)){const U=AYAR.yapi;o.urun='yapı';o.adet=o.top=U.adetler[Math.floor(Math.random()*U.adetler.length)];o.fiyat=Math.round(o.fiyat*U.fiyatOran*(yapiKis()?U.kisFiyat:1)/10)*10;o.son=T()+Math.round(AYAR.siparisSure*U.sureC);\n   if(Math.random()<U.cekOran){if(!o.cek)o.fiyat=Math.round(o.fiyat*U.cekPrim/10)*10;o.cek={vade:U.cekVade,risk:U.cekRisk[Math.floor(Math.random()*U.cekRisk.length)]}}}\n  else if(!k&&!ihr&&!buyuk&&S.kimHat&&Math.random()<AYAR.kimya.oran)")
R("o.urun!=='kimya'&&rakipSec", "o.urun!=='kimya'&&o.urun!=='yapı'&&rakipSec")
# liman: yapı malzemesi ağır, konteynerde 18 palet, ucuz; Körfez ve Rusya ister
R(",kimya:{ad:'Kimya',oran:3,kont:18,hat:'kimHat',not:'IBC tank, ADR'}", ",kimya:{ad:'Kimya',oran:3,kont:18,hat:'kimHat',not:'IBC tank, ADR'},'yapı':{ad:'Yapı malzemesi',oran:1.5,kont:18,hat:'yapiHat',not:'ağır, 26 t'}")
R("AE:{kereste:1.1,mobilya:1.2,'gıda':1.25,kimya:1.2}", "AE:{kereste:1.1,mobilya:1.2,'gıda':1.25,kimya:1.2,'yapı':1.3}")
R("RU:{kereste:.85,sunta:1.1,mobilya:1.05,'gıda':1.15,kimya:1.1}", "RU:{kereste:.85,sunta:1.1,mobilya:1.05,'gıda':1.15,kimya:1.1,'yapı':1.1}")
# yatırım
R("  kimya:{ad:'Kimya hattı (Bant 6)',", "  yapi:{ad:'Yapı malzemesi hattı (Bant 7)',fiyat:()=>AYAR.yapi.fiyat,kur:()=>api.yapiKur(),acik:()=>!S.yapiHat},\n  kimya:{ad:'Kimya hattı (Bant 6)',")
# api
R("  kimMaliyet:()=>kimMaliyet(),", r"""  yapiKis:g=>yapiKis(g),
  yapiKur(){const U=AYAR.yapi;if(S.yapiHat)return false;if(!hedefListe(U.hedef).tamam){msg('Yapı malzemesi hattı kilitli: önce hedefi tamamla');return false}if(!api.harca(U.fiyat,'Yapı malzemesi hattı (Bant 7) kurulumu'))return false;S.yapiHat=1;S.yapi=S.yapi||0;msg(`Yapı malzemesi hattı kuruldu: vardiyada ${U.palet} palet, palet başına ₺${f(U.hammadde)} çimento, kum ve alçı. Müteahhitler çoğu zaman ${U.cekVade} gün vadeli çekle öder; kışın şantiyeler yavaşlar.`);kaydet();emit('bant',S.bant);return true},
  yapiDur(){S.yapiDur=S.yapiDur?0:1;msg(S.yapiDur?'Yapı bandı durduruldu: hammadde alınmıyor, ekip maaşı yine ödenir':'Yapı bandı çalışıyor');kaydet();emit('bant',S.bant)},
  yapiHTML(){const U=AYAR.yapi,h=hedefListe(U.hedef),p=x=>'%'+Math.round(x*100),kis=yapiKis(),AY=i=>AYLAR[i-1];
   const mev=`<p>${kis?`<b style="color:var(--a)">Şimdi kış:</b> şantiyeler yavaş, yapı siparişi ${p(U.kisOran)}'una iner, fiyat −${p(1-U.kisFiyat)}.`:`<b style="color:#22a06b">İnşaat sezonu.</b> Kışın (${U.kis.map(AY).join(', ')}) siparişler ${p(U.kisOran)}'una iner, fiyat −${p(1-U.kisFiyat)}.`}</p>`;
   if(!S.yapiHat)return`<div class="tile"><h3>Yapı malzemesi hattı (Bant 7)</h3><p>Çorlu: briket, gazbeton ve alçıpan. Vardiyada ${U.palet} palet ama fiyatı keresteden yalnız ${String(U.fiyatOran).replace('.',',')} kat; palet başına ₺${f(U.hammadde)} çimento, kum ve alçı.</p>${mev}
    <p style="color:var(--a)"><b>Risk:</b> müteahhit siparişleri büyük (${U.adetler[0]}–${U.adetler[U.adetler.length-1]} palet) ve ${p(U.cekOran)}'ı ${U.cekVade} gün vadeli çekle öder (karşılıksız riski ${p(U.cekRisk[0])}–${p(U.cekRisk[U.cekRisk.length-1])}). Ağır yük: yalnız tenteli ya da açık kasa dorseli tır ya da nakliye firması taşır; kamyon olmaz, pazara satılmaz.</p>
    <dl><dt>Kurulum</dt><dd>₺${f(U.fiyat)}</dd><dt>Ekip</dt><dd>ayda ₺${f(U.maas)}</dd><dt>Elektrik</dt><dd>+${U.kw} kW</dd></dl>
    <ul class="goal">${h.r.map(x=>`<li class="${x.v>=x.h?'ok':''}">${x.ad}${x.h>=1e5?` (%${Math.floor(Math.min(1,x.v/x.h)*100)})`:x.h>1?` (${Math.min(x.v,x.h)}/${x.h})`:''}</li>`).join('')}</ul>
    <button class="btn" data-y="yapi" ${h.tamam&&S.kasa>=U.fiyat?'':'disabled'}>${h.tamam?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button>${h.tamam?yatButon('yapi'):''}</div>`;
   const sb={calisiyor:'çalışıyor',vardiya:'vardiya dışı',dolu:'depo dolu'}[S.yapiB]||'bekliyor',dur=S.yapiDur;
   return`<div class="tile"><h3>Yapı malzemesi hattı (Bant 7)</h3><dl><dt>Durum</dt><dd class="${dur?'dn':S.yapiB==='calisiyor'?'up':S.yapiB==='vardiya'?'':'dn'}">${dur?'durduruldu':sb}</dd><dt>Depoda yapı</dt><dd>${S.yapi||0} palet</dd><dt>Bugün</dt><dd>${S.bugun.uretilenY||0} palet</dd><dt>Ortak depo</dt><dd>${depoTop()} / ${AYAR.depoKap} palet</dd></dl>${mev}
    <button class="btn sec" data-y="yapiDur">${dur?'Bandı çalıştır':'Bandı durdur'}</button>
    <p>Kışın satamayacağın yapı malzemesi depoyu doldurur; durdurunca hammadde alınmaz, ekip maaşı yine ödenir.</p></div>`},
  kimMaliyet:()=>kimMaliyet(),""")
R("+api.tekstilHTML()+api.kimyaHTML()", "+api.tekstilHTML()+api.kimyaHTML()+api.yapiHTML()")
R("if(b.dataset.y==='kimya')CORE.kimyaKur();", "if(b.dataset.y==='kimya')CORE.kimyaKur();if(b.dataset.y==='yapi')CORE.yapiKur();if(b.dataset.y==='yapiDur')CORE.yapiDur();")
R("kimya:'Kimya: hammadde ($) ve atık',", "kimya:'Kimya: hammadde ($) ve atık',yapi:'Yapı: çimento, kum, alçı',")
R("+satir('Kimya hattı (Bant 6)',", "+satir('Yapı malzemesi hattı (Bant 7)',AYAR.yapi.hedef,!!S.yapiHat||undefined,S.yapiHat?'kuruldu':`₺${f(AYAR.yapi.fiyat)} · çok üretir, müteahhit çeki, kış`)+satir('Kimya hattı (Bant 6)',")
R("${S.kimHat?' + '+(S.kimya||0)+' kimya':''}", "${S.kimHat?' + '+(S.kimya||0)+' kimya':''}${S.yapiHat?' + '+(S.yapi||0)+' yapı':''}", 2)
R("so.urun==='kimya'?'kimya hattı'", "so.urun==='yapı'?'yapı hattı':so.urun==='kimya'?'kimya hattı'")
# ürün görseli: palet üstünde gri briket yığını ve alçıpan levhalar
R("const URUN_CIZ={", """const URUN_CIZ={
'yapı':`<rect x="4" y="38" width="40" height="5" fill="#a8702f"/><g fill="#b9bcc0" stroke="#7d8288" stroke-width="1"><rect x="6" y="28" width="11" height="10"/><rect x="17" y="28" width="11" height="10"/><rect x="11" y="18" width="11" height="10"/><rect x="22" y="18" width="11" height="10" fill="#c9ccd0"/></g><path d="M9 31h5v4H9zM20 31h5v4h-5zM14 21h5v4h-5z" fill="#8d9298"/><rect x="30" y="16" width="12" height="22" fill="#f1efe8" stroke="#b8b2a2" stroke-width="1"/><path d="M30 21h12M30 26h12M30 31h12" stroke="#d2ccbd" stroke-width="1"/><rect x="28" y="12" width="16" height="3" fill="#f08c1a"/>`,""")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch39 tamam')
