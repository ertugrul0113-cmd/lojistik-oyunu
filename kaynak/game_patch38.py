# v3.3 (2026-12-15): Kimya hattı (Bant 6): Ergene OSB boya, vernik ve tutkal.
#  Açılış: Ulusal firma + sunta hattı kurulu + ₺20M kereste satışı. Kurulum ₺9M, ekip ve çevre izni ayda ₺250.000, +50 kW.
#  Vardiyada 6 palet. Hammadde dolarla: palet başına $110 (kurla değişir) + ₺400 atık bertarafı. Fiyat keresteden 3 kat.
#  ZOR OYUN:
#   - Tehlikeli madde (ADR): yalnız kendi tırınla, tenteli ya da kapalı kasa dorseyle; kamyon ve nakliye firması taşımaz, pazar yok.
#   - Yangın yönetmeliği: depoda en çok 30 palet kimya; dolunca bant durur (satamazsan üretemezsin).
#   - Dolar kuru yükseldikçe hammadde pahalanır; kartta bugünkü palet maliyeti yazar.
#   - Bağlantı: bant çalışırken sunta tutkalı yarı fiyata (₺900→₺450), mobilya aksesuarı ₺600 ucuz. Bandı durdurursan indirim de gider.
#  Siparişlerin %20'si kimya (4–10 palet), rakip kereste firmaları teklif vermez. Liman: 18 palet (IBC tank), RU/AE/US ister.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("  tekstil:{fiyat:7000000", "  kimya:{fiyat:9000000,maas:220000,izin:30000,kw:50,palet:6,usd:110,atik:400,depoMax:30,oran:.2,fiyatOran:3,adetler:[4,6,6,8,10],tutkalC:.5,aksesuarInd:600,hedef:{donem:2,sunta:1,ciro:20000000}},\n  tekstil:{fiyat:7000000")
# hedef: sunta hattı kurulu
R("  if(H.frigo)r.push", "  if(H.sunta)r.push({ad:'Sunta hattı kurulu olsun',v:S.suntaHat?1:0,h:1});\n  if(H.frigo)r.push")
# depo ve yük türü
R("o&&o.urun==='tekstil'?(S.tekstil||0):S.depo,", "o&&o.urun==='tekstil'?(S.tekstil||0):o&&o.urun==='kimya'?(S.kimya||0):S.depo,")
R("else if(o&&o.urun==='tekstil')S.tekstil=Math.max(0,(S.tekstil||0)-n);else S.depo-=n}", "else if(o&&o.urun==='tekstil')S.tekstil=Math.max(0,(S.tekstil||0)-n);else if(o&&o.urun==='kimya')S.kimya=Math.max(0,(S.kimya||0)-n);else S.depo-=n}")
R("+(S.gida||0)+(S.tekstil||0);", "+(S.gida||0)+(S.tekstil||0)+(S.kimya||0);")
R("o.urun==='tekstil'?'tekstil':null);", "o.urun==='tekstil'?'tekstil':o.urun==='kimya'?'kimya':null);")
R("o&&(o.urun==='mobilya'||o.urun==='tekstil')&&!F.kapali?0:", "o&&(o.urun==='kimya'||(o.urun==='mobilya'||o.urun==='tekstil')&&!F.kapali)?0:")
R("mal:['kereste','kâğıt','ambalaj','seramik']", "mal:['kereste','kâğıt','ambalaj','seramik','kimya']")
R("kisa:'Kapalı kasa',fiyat:145000,kap:20,hiz:1,yakit:1.03,bakim:0,mal:['kereste','mobilya','kâğıt','tekstil','ambalaj']", "kisa:'Kapalı kasa',fiyat:145000,kap:20,hiz:1,yakit:1.03,bakim:0,mal:['kereste','mobilya','kâğıt','tekstil','ambalaj','kimya']")
R("   if(tk.adet<1&&tk.o&&tk.o.urun==='tekstil'&&tk.a&&!dorseUygun(tk.a,'tekstil')){",
  "   if(tk.adet<1&&tk.o&&tk.o.urun==='kimya'&&tk.a&&!dorseUygun(tk.a,'kimya')){msg('Kimya tehlikeli madde (ADR): yalnız tenteli ya da kapalı kasa dorseli tırla taşınır, kamyon olmaz');return null}\n   if(tk.adet<1&&tk.o&&tk.o.urun==='tekstil'&&tk.a&&!dorseUygun(tk.a,'tekstil')){")
# sinerji: kimya bandı açıkken tutkal ve aksesuar ucuz
R("S.kasa-=U.tutkal;S.toplamGider+=U.tutkal;pl('tutkal',-U.tutkal);", "{const tt=Math.round(U.tutkal*(kimAcik()?AYAR.kimya.tutkalC:1));S.kasa-=tt;S.toplamGider+=tt;pl('tutkal',-tt)}")
R("S.kasa-=U.aksesuar;S.toplamGider+=U.aksesuar;pl('mobilya',-U.aksesuar);", "{const ak=U.aksesuar-(kimAcik()?AYAR.kimya.aksesuarInd:0);S.kasa-=ak;S.toplamGider+=ak;pl('mobilya',-ak)}")
# üretim
R("   // tekstil bandı (Bant 5): iplik ve kumaş kasadan", r"""   // kimya bandı (Bant 6): hammadde dolarla, atık bertarafı; depoda en çok depoMax palet
   if(S.kimHat){const U=AYAR.kimya;let tb=S.kimDur?'durdu':!vard?'vardiya':(S.kimya||0)>=U.depoMax?'sinir':depoTop()>=AYAR.depoKap?'dolu':'calisiyor';
    if(tb!==S.kimB){const e=S.kimB;S.kimB=tb;if(e&&tb==='sinir')msg(`Kimya bandı durdu: depoda ${U.depoMax} palet kimya var (yangın yönetmeliği sınırı). Kimya siparişine tır gönder.`);if(e&&tb==='dolu')msg('Kimya bandı durdu: depo dolu.');emit('bant',S.bant)}
    if(tb==='calisiyor'){S.progK=(S.progK||0)+dm*U.palet/(8*60);while(S.progK>=1){S.progK-=1;S.kimya=(S.kimya||0)+1;const hm=kimMaliyet();S.kasa-=hm;S.toplamGider+=hm;pl('kimya',-hm);gs().urK=(gs().urK||0)+1;S.bugun.uretilenK=(S.bugun.uretilenK||0)+1;emit('palet')}}
    {const m=U.maas*(S.maasC||1);pl('maas',-m*dm/(AYAR.ayGun*1440))}}
   // tekstil bandı (Bant 5): iplik ve kumaş kasadan""")
R("+(S.tekHat&&S.tekB==='calisiyor'?AYAR.tekstil.kw:0)", "+(S.tekHat&&S.tekB==='calisiyor'?AYAR.tekstil.kw:0)+(S.kimHat&&S.kimB==='calisiyor'?AYAR.kimya.kw:0)")
R("...(S.tekHat?[['Tekstil ekibi (Bant 5)',", "...(S.kimHat?[['Kimya ekibi ve çevre izni (Bant 6)',Math.round(AYAR.kimya.maas*(S.maasC||1))+AYAR.kimya.izin]]:[]),...(S.tekHat?[['Tekstil ekibi (Bant 5)',")
R(" const tekSezon=(g)=>", " const kimAcik=()=>!!(S.kimHat&&!S.kimDur);\n const kimMaliyet=()=>Math.round(AYAR.kimya.usd*((S.kur&&S.kur.usd)||AYAR.doviz.usd))+AYAR.kimya.atik;\n const tekSezon=(g)=>")
# siparişler
R("  else if(!k&&!ihr&&!buyuk&&S.tekHat", "  else if(!k&&!ihr&&!buyuk&&S.kimHat&&Math.random()<AYAR.kimya.oran){const U=AYAR.kimya;o.urun='kimya';o.adet=o.top=U.adetler[Math.floor(Math.random()*U.adetler.length)];o.fiyat=Math.round(o.fiyat*U.fiyatOran/10)*10}\n  else if(!k&&!ihr&&!buyuk&&S.tekHat")
R("o.urun!=='tekstil'&&rakipSec", "o.urun!=='tekstil'&&o.urun!=='kimya'&&rakipSec")
# liman
R("tekstil:{ad:'Tekstil',oran:2.8,kont:16,hat:'tekHat',not:'hacimli'}", "tekstil:{ad:'Tekstil',oran:2.8,kont:16,hat:'tekHat',not:'hacimli'},kimya:{ad:'Kimya',oran:3,kont:18,hat:'kimHat',not:'IBC tank, ADR'}")
R("US:{sunta:.95,mobilya:1.15}", "US:{sunta:.95,mobilya:1.15,kimya:1.1}")
R("RU:{kereste:.85,sunta:1.1,mobilya:1.05,'gıda':1.15},AE:{kereste:1.1,mobilya:1.2,'gıda':1.25}", "RU:{kereste:.85,sunta:1.1,mobilya:1.05,'gıda':1.15,kimya:1.1},AE:{kereste:1.1,mobilya:1.2,'gıda':1.25,kimya:1.2}")
# yatırım
R("  tekstil:{ad:'Tekstil hattı (Bant 5)',", "  kimya:{ad:'Kimya hattı (Bant 6)',fiyat:()=>AYAR.kimya.fiyat,kur:()=>api.kimyaKur(),acik:()=>!S.kimHat},\n  tekstil:{ad:'Tekstil hattı (Bant 5)',")
# api
R("  tekSezon:()=>", r"""  kimMaliyet:()=>kimMaliyet(),
  kimyaKur(){const U=AYAR.kimya;if(S.kimHat)return false;if(!hedefListe(U.hedef).tamam){msg('Kimya hattı kilitli: önce hedefi tamamla');return false}if(!api.harca(U.fiyat,'Kimya hattı (Bant 6) kurulumu'))return false;S.kimHat=1;S.kimya=S.kimya||0;msg(`Kimya hattı kuruldu: vardiyada ${U.palet} palet, palet maliyeti bugün ₺${f(kimMaliyet())} (dolarla). Depoda en çok ${U.depoMax} palet kimya durabilir. Sunta tutkalı artık yarı fiyata.`);kaydet();emit('bant',S.bant);return true},
  kimyaDur(){S.kimDur=S.kimDur?0:1;msg(S.kimDur?'Kimya bandı durduruldu: hammadde alınmıyor, sunta tutkalı ve mobilya aksesuarı indirimi kalktı':'Kimya bandı çalışıyor');kaydet();emit('bant',S.bant)},
  kimyaHTML(){const U=AYAR.kimya,h=hedefListe(U.hedef),usd=(S.kur&&S.kur.usd)||AYAR.doviz.usd;
   const mal=`<p>Bugünkü palet maliyeti: <b>₺${f(kimMaliyet())}</b> ($${U.usd} × ₺${String(usd).replace('.',',')} + ₺${f(U.atik)} atık bertarafı). Dolar yükselirse maliyet de yükselir.</p>`;
   if(!S.kimHat)return`<div class="tile"><h3>Kimya hattı (Bant 6)</h3><p>Ergene OSB: boya, vernik ve tutkal. Vardiyada ${U.palet} palet. Fiyatı keresteden ${U.fiyatOran} kat.</p>${mal}
    <p style="color:var(--a)"><b>Risk: tehlikeli madde.</b> Yalnız kendi tırınla, tenteli ya da kapalı kasa dorseyle taşınır; kamyon ve nakliye firması taşımaz, pazara satılmaz. Yangın yönetmeliği: depoda en çok ${U.depoMax} palet kimya; dolunca bant durur.</p>
    <p style="color:#22a06b">Bant çalışırken sunta tutkalı yarı fiyata, mobilya aksesuarı ₺${f(U.aksesuarInd)} ucuz.</p>
    <dl><dt>Kurulum</dt><dd>₺${f(U.fiyat)}</dd><dt>Ekip ve çevre izni</dt><dd>ayda ₺${f(U.maas+U.izin)}</dd><dt>Elektrik</dt><dd>+${U.kw} kW</dd></dl>
    <ul class="goal">${h.r.map(x=>`<li class="${x.v>=x.h?'ok':''}">${x.ad}${x.h>=1e5?` (%${Math.floor(Math.min(1,x.v/x.h)*100)})`:x.h>1?` (${Math.min(x.v,x.h)}/${x.h})`:''}</li>`).join('')}</ul>
    <button class="btn" data-y="kimya" ${h.tamam&&S.kasa>=U.fiyat?'':'disabled'}>${h.tamam?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button>${h.tamam?yatButon('kimya'):''}</div>`;
   const sb={calisiyor:'çalışıyor',vardiya:'vardiya dışı',dolu:'depo dolu',sinir:`${U.depoMax} palet sınırı`}[S.kimB]||'bekliyor',dur=S.kimDur;
   return`<div class="tile"><h3>Kimya hattı (Bant 6)</h3><dl><dt>Durum</dt><dd class="${dur?'dn':S.kimB==='calisiyor'?'up':S.kimB==='vardiya'?'':'dn'}">${dur?'durduruldu':sb}</dd><dt>Depoda kimya</dt><dd>${S.kimya||0} / ${U.depoMax} palet</dd><dt>Bugün</dt><dd>${S.bugun.uretilenK||0} palet</dd><dt>Ortak depo</dt><dd>${depoTop()} / ${AYAR.depoKap} palet</dd></dl>${mal}
    <button class="btn sec" data-y="kimDur">${dur?'Bandı çalıştır':'Bandı durdur'}</button>
    <p>Durdurunca hammadde alınmaz, ekip maaşı ve izin yine ödenir; sunta tutkalı ve aksesuar indirimi de durur.</p></div>`},
  tekSezon:()=>""")
R("+api.tekstilHTML()", "+api.tekstilHTML()+api.kimyaHTML()")
R("if(b.dataset.y==='tekstil')CORE.tekstilKur();", "if(b.dataset.y==='tekstil')CORE.tekstilKur();if(b.dataset.y==='kimya')CORE.kimyaKur();if(b.dataset.y==='kimDur')CORE.kimyaDur();")
R("tekstil:'Tekstil: iplik ve kumaş',", "tekstil:'Tekstil: iplik ve kumaş',kimya:'Kimya: hammadde ($) ve atık',")
R("+satir('Tekstil hattı (Bant 5)',", "+satir('Kimya hattı (Bant 6)',AYAR.kimya.hedef,!!S.kimHat||undefined,S.kimHat?'kuruldu':`₺${f(AYAR.kimya.fiyat)} · tehlikeli madde, dolarla hammadde`)+satir('Tekstil hattı (Bant 5)',")
R("${S.tekHat?' + '+(S.tekstil||0)+' tekstil':''}", "${S.tekHat?' + '+(S.tekstil||0)+' tekstil':''}${S.kimHat?' + '+(S.kimya||0)+' kimya':''}", 2)
R("so.urun==='tekstil'?'tekstil hattı'", "so.urun==='kimya'?'kimya hattı':so.urun==='tekstil'?'tekstil hattı'")
# ürün görseli: palet üstünde IBC tank, mavi varil, turuncu tehlike işareti
R("const URUN_CIZ={", """const URUN_CIZ={
kimya:`<rect x="4" y="38" width="40" height="5" fill="#a8702f"/><rect x="6" y="14" width="22" height="24" rx="2" fill="#eef2f5" stroke="#8a949e" stroke-width="1.5"/><path d="M6 22h22M6 30h22M13 14v24M21 14v24" stroke="#8a949e" stroke-width="1"/><rect x="14" y="10" width="6" height="4" fill="#5b636b"/><rect x="30" y="18" width="12" height="20" rx="2" fill="#2f6fd0"/><path d="M30 24h12M30 32h12" stroke="#1d4e99" stroke-width="1.5"/><path d="M17 20l5 5-5 5-5-5z" fill="#f08c1a" stroke="#fff" stroke-width=".8"/>`,""")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch38 tamam')
