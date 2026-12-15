# v3.2 (2026-12-15):
# 1) Tekstil hattı (Bant 5): Çorlu-Çerkezköy tekstili (gömlek, örme). Kereste zincirinden bağımsız.
#    Açılış: Ulusal firma + ₺18M kereste satışı. Kurulum ₺7M, ekip ayda ₺200.000 (dikiş, çok işçi), +35 kW.
#    Palet başına ₺5.500 iplik ve kumaş (üretirken kasadan); vardiyada 8 palet. Fiyat keresteden 2,8 kat.
#    Kapalı kasa dorse ya da kamyonla taşınır; nakliye firması (kapalı kasası yok) ve pazar yok; rakip kereste firmaları teklif vermez.
#    ZOR OYUN: koleksiyon sezonu. Şubat–Nisan ve Ağustos–Ekim sezonda siparişlerin %30'u tekstil ve fiyat +%15;
#    sezon dışında oran dörtte bir, fiyat −%15. Sezon bitince depoda kalan tekstilin %30'u palet ₺3.000'e outlet'e gider.
#    Sezon başı ve sonu 7 gün önce duyurulur. Limandan ihracat (Almanya, İngiltere, İtalya ister).
# 2) Erken oyun kilidi uyarısı: kasa bir tır tomruğa yetmiyor ve tomruk yarına yetmiyorsa her gün açık uyarı ve çıkış yolları.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("  gida:{fiyat:8000000,", "  tekstil:{fiyat:7000000,maas:200000,kw:35,palet:8,hammadde:5500,oran:.3,disOran:.25,fiyatOran:2.8,sezonFiyat:1.15,disFiyat:.85,adetler:[5,6,8,10,12],sezon:[2,3,4,8,9,10],outlet:.3,outletFiyat:3000,hedef:{donem:2,ciro:18000000}},\n  gida:{fiyat:8000000,")
# depo ve yük türü
R("o&&o.urun==='gıda'?(S.gida||0):S.depo,", "o&&o.urun==='gıda'?(S.gida||0):o&&o.urun==='tekstil'?(S.tekstil||0):S.depo,")
R("else if(o&&o.urun==='gıda')S.gida=Math.max(0,(S.gida||0)-n);else S.depo-=n}", "else if(o&&o.urun==='gıda')S.gida=Math.max(0,(S.gida||0)-n);else if(o&&o.urun==='tekstil')S.tekstil=Math.max(0,(S.tekstil||0)-n);else S.depo-=n}")
R("+(S.gida||0);", "+(S.gida||0)+(S.tekstil||0);")
R("o.urun==='gıda'?'gıda':null);", "o.urun==='gıda'?'gıda':o.urun==='tekstil'?'tekstil':null);")
R("o&&o.urun==='mobilya'&&!F.kapali?0:", "o&&(o.urun==='mobilya'||o.urun==='tekstil')&&!F.kapali?0:")
R("   if(tk.adet<1&&tk.o&&tk.o.urun==='gıda'&&tk.a&&!dorseUygun(tk.a,'gıda')){",
  "   if(tk.adet<1&&tk.o&&tk.o.urun==='tekstil'&&tk.a&&!dorseUygun(tk.a,'tekstil')){msg('Tekstil yalnız kapalı kasa dorse ya da kamyonla taşınır: boştaki araç uymuyor');return null}\n   if(tk.adet<1&&tk.o&&tk.o.urun==='gıda'&&tk.a&&!dorseUygun(tk.a,'gıda')){")
# üretim
R("   // gıda bandı (Bant 4): süt ve ambalaj kasadan", r"""   // tekstil bandı (Bant 5): iplik ve kumaş kasadan
   if(S.tekHat){const U=AYAR.tekstil;let tb=S.tekDur?'durdu':!vard?'vardiya':depoTop()>=AYAR.depoKap?'dolu':'calisiyor';
    if(tb!==S.tekB){const e=S.tekB;S.tekB=tb;if(e&&tb==='dolu')msg('Tekstil bandı durdu: depo dolu.');emit('bant',S.bant)}
    if(tb==='calisiyor'){S.progX=(S.progX||0)+dm*U.palet/(8*60);while(S.progX>=1){S.progX-=1;S.tekstil=(S.tekstil||0)+1;S.kasa-=U.hammadde;S.toplamGider+=U.hammadde;pl('tekstil',-U.hammadde);gs().urX=(gs().urX||0)+1;S.bugun.uretilenX=(S.bugun.uretilenX||0)+1;emit('palet')}}
    {const m=U.maas*(S.maasC||1);pl('maas',-m*dm/(AYAR.ayGun*1440))}}
   // gıda bandı (Bant 4): süt ve ambalaj kasadan""")
R("+(S.gidaHat&&(S.gidaB==='calisiyor'||(S.gida||0)>0)?AYAR.gida.kw:0)", "+(S.gidaHat&&(S.gidaB==='calisiyor'||(S.gida||0)>0)?AYAR.gida.kw:0)+(S.tekHat&&S.tekB==='calisiyor'?AYAR.tekstil.kw:0)")
R("...(S.gidaHat?[['Gıda ekibi (Bant 4)',", "...(S.tekHat?[['Tekstil ekibi (Bant 5)',Math.round(AYAR.tekstil.maas*(S.maasC||1))]]:[]),...(S.gidaHat?[['Gıda ekibi (Bant 4)',")
R("ekipGun();gidaGun();", "ekipGun();gidaGun();tekstilGun();kilitUyari();")
R(" function gidaGun(){", r""" const tekSezon=(g)=>AYAR.tekstil.sezon.includes(takvimAy(g));
 const tekOran=()=>AYAR.tekstil.oran*(tekSezon()?1:AYAR.tekstil.disOran);
 function tekSezonYazi(){const U=AYAR.tekstil,d=ZG().d,gun=((d-1)%AYAR.ayGun)+1,ay=takvimAy();let n=0,a=ay;const ic=tekSezon();while(U.sezon.includes(a)===ic&&n<12){n++;a=a%12+1}
  const kal=(n-1)*AYAR.ayGun+(AYAR.ayGun-gun+1);return{ic,kal,metin:ic?`Sezon içi: sipariş bol, fiyat +%${Math.round((U.sezonFiyat-1)*100)} · sezon ${kal} gün sonra biter`:`Sezon dışı: sipariş az, fiyat −%${Math.round((1-U.disFiyat)*100)} · yeni sezon ${kal} gün sonra`}}
 function tekstilGun(){if(!S.tekHat)return;const U=AYAR.tekstil,ay=takvimAy(),z=tekSezonYazi();
  if(S.tekAy&&S.tekAy!==ay&&U.sezon.includes(S.tekAy)&&!U.sezon.includes(ay)&&(S.tekstil||0)>0){const n=Math.floor(S.tekstil*U.outlet);if(n>0){S.tekstil-=n;const p=n*U.outletFiyat;hareket(`Sezon sonu: ${n} palet tekstil outlet'e`,p,'satis');S.tekOutlet=(S.tekOutlet||0)+n;msg(`Sezon bitti: depodaki ${n} palet tekstil outlet'e palet ₺${f(U.outletFiyat)}'den gitti (+₺${f(p)})`)}}
  S.tekAy=ay;if(z.kal===7)msg(z.ic?`Tekstil sezonu 7 gün sonra bitiyor: depoda kalan tekstilin %${Math.round(U.outlet*100)}'i outlet'e gidecek (${S.tekstil||0} palet var)`:'Tekstil sezonu 7 gün sonra başlıyor: siparişler artacak, fiyat +%'+Math.round((U.sezonFiyat-1)*100))}
 function kilitUyari(){const b=Math.round(AYAR.tomrukTir*AYAR.tomrukTon),ih=AYAR.bantPaletVardiya*vIdx()*AYAR.tomrukPalet;
  if(S.kasa<b&&S.tomruk<ih&&!yerliYolda()&&!(S.tomrukYolda||[]).length)emit('kilit',`Dikkat: kasa (₺${f(Math.max(0,Math.round(S.kasa)))}) bir tır tomruğa (₺${f(b)}) yetmiyor ve tomruk yarına yetmez; bant duracak. Çıkış: depodaki keresteyi pazara gönder (ödeme teslimde gelir), Banka'dan kredi al ya da bitmek üzere olan siparişi tamamla (ödeme sipariş bitince gelir).`)}
 function gidaGun(){""")
R("msg('Otomatik tedarik: kasa tomruğa yetmiyor, sipariş verilemedi')}", "msg(`Otomatik tedarik: kasa tomruğa yetmiyor (bir tır ₺${f(b)}), sipariş verilemedi. Keresteyi pazara gönder ya da Banka'dan kredi al.`)}")
# siparişler
R("  else if(!k&&!ihr&&!buyuk&&S.gidaHat&&Math.random()<AYAR.gida.oran){",
  "  else if(!k&&!ihr&&!buyuk&&S.tekHat&&Math.random()<tekOran()){const U=AYAR.tekstil;o.urun='tekstil';o.adet=o.top=U.adetler[Math.floor(Math.random()*U.adetler.length)];o.fiyat=Math.round(o.fiyat*U.fiyatOran*(tekSezon()?U.sezonFiyat:U.disFiyat)/10)*10}\n  else if(!k&&!ihr&&!buyuk&&S.gidaHat&&Math.random()<AYAR.gida.oran){")
R("o.urun!=='gıda'&&rakipSec(c.k)", "o.urun!=='gıda'&&o.urun!=='tekstil'&&rakipSec(c.k)")
# liman
R("'gıda':{ad:'Gıda',oran:2.2,kont:20,hat:'gidaHat',not:'frigo konteyner'}},", "'gıda':{ad:'Gıda',oran:2.2,kont:20,hat:'gidaHat',not:'frigo konteyner'},tekstil:{ad:'Tekstil',oran:2.8,kont:16,hat:'tekHat',not:'hacimli'}},")
R("talep:{IT:{mobilya:.85,sunta:.95},DE:{mobilya:1.1,sunta:1.05},GB:{mobilya:1.1},", "talep:{IT:{mobilya:.85,sunta:.95,tekstil:1.05},DE:{mobilya:1.1,sunta:1.05,tekstil:1.15},GB:{mobilya:1.1,tekstil:1.1},")
# yatırım
R("  gida:{ad:'Gıda hattı (Bant 4)',", "  tekstil:{ad:'Tekstil hattı (Bant 5)',fiyat:()=>AYAR.tekstil.fiyat,kur:()=>api.tekstilKur(),acik:()=>!S.tekHat},\n  gida:{ad:'Gıda hattı (Bant 4)',")
# api
R("  gidaKur(){", r"""  tekSezon:()=>tekSezonYazi(),
  tekstilKur(){const U=AYAR.tekstil;if(S.tekHat)return false;if(!hedefListe(U.hedef).tamam){msg('Tekstil hattı kilitli: önce hedefi tamamla');return false}if(!api.harca(U.fiyat,'Tekstil hattı (Bant 5) kurulumu'))return false;S.tekHat=1;S.tekstil=S.tekstil||0;S.tekAy=takvimAy();msg(`Tekstil hattı kuruldu: vardiyada ${U.palet} palet, palet başına ₺${f(U.hammadde)} iplik ve kumaş. ${tekSezonYazi().metin}.`);kaydet();emit('bant',S.bant);return true},
  tekstilDur(){S.tekDur=S.tekDur?0:1;msg(S.tekDur?'Tekstil bandı durduruldu: iplik alınmıyor':'Tekstil bandı çalışıyor');kaydet();emit('bant',S.bant)},
  tekstilHTML(){const U=AYAR.tekstil,h=hedefListe(U.hedef),p=x=>'%'+Math.round(x*100),z=tekSezonYazi(),AY=i=>AYLAR[i-1];
   const sez=`<p style="color:${z.ic?'#22a06b':'var(--a)'}"><b>${z.metin}</b></p>`;
   if(!S.tekHat)return`<div class="tile"><h3>Tekstil hattı (Bant 5)</h3><p>Çorlu-Çerkezköy tekstili: gömlek ve örme. Vardiyada ${U.palet} palet; palet başına ₺${f(U.hammadde)} iplik ve kumaş. Fiyatı keresteden ${String(U.fiyatOran).replace('.',',')} kat. Yalnız kapalı kasa dorse ya da kamyonla taşınır, pazara satılmaz, rakip kereste firmaları teklif vermez.</p>
    <p style="color:var(--a)"><b>Risk: koleksiyon sezonu.</b> ${AY(2)}–${AY(4)} ve ${AY(8)}–${AY(10)} sezonda sipariş bol, fiyat +${p(U.sezonFiyat-1)}. Sezon dışında sipariş dörtte bir, fiyat −${p(1-U.disFiyat)}. Sezon bitince depoda kalan tekstilin ${p(U.outlet)}'u palet ₺${f(U.outletFiyat)}'den outlet'e gider.</p>${sez}
    <dl><dt>Kurulum</dt><dd>₺${f(U.fiyat)}</dd><dt>Ekip</dt><dd>ayda ₺${f(U.maas)}</dd><dt>Elektrik</dt><dd>+${U.kw} kW</dd></dl>
    <ul class="goal">${h.r.map(x=>`<li class="${x.v>=x.h?'ok':''}">${x.ad}${x.h>=1e5?` (%${Math.floor(Math.min(1,x.v/x.h)*100)})`:x.h>1?` (${Math.min(x.v,x.h)}/${x.h})`:''}</li>`).join('')}</ul>
    <button class="btn" data-y="tekstil" ${h.tamam&&S.kasa>=U.fiyat?'':'disabled'}>${h.tamam?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button>${h.tamam?yatButon('tekstil'):''}</div>`;
   const sb={calisiyor:'çalışıyor',vardiya:'vardiya dışı',dolu:'depo dolu'}[S.tekB]||'bekliyor',dur=S.tekDur;
   return`<div class="tile"><h3>Tekstil hattı (Bant 5)</h3>${sez}<dl><dt>Durum</dt><dd class="${dur?'dn':S.tekB==='calisiyor'?'up':S.tekB==='vardiya'?'':'dn'}">${dur?'durduruldu':sb}</dd><dt>Depoda tekstil</dt><dd>${S.tekstil||0} palet</dd><dt>Bugün</dt><dd>${S.bugun.uretilenX||0} palet</dd><dt>Outlet'e giden (toplam)</dt><dd>${S.tekOutlet||0} palet</dd><dt>Ortak depo</dt><dd>${depoTop()} / ${AYAR.depoKap} palet</dd></dl>
    <button class="btn sec" data-y="tekDur">${dur?'Bandı çalıştır':'Bandı durdur (sezon dışında)'}</button>
    <p>Durdurunca iplik alınmaz, ekip maaşı yine ödenir.</p></div>`},
  gidaKur(){""")
R("+api.gidaHTML()", "+api.gidaHTML()+api.tekstilHTML()")
R("if(b.dataset.y==='gidaDur')CORE.gidaDur();", "if(b.dataset.y==='gidaDur')CORE.gidaDur();if(b.dataset.y==='tekstil')CORE.tekstilKur();if(b.dataset.y==='tekDur')CORE.tekstilDur();")
R("gida:'Gıda: süt ve ambalaj',", "gida:'Gıda: süt ve ambalaj',tekstil:'Tekstil: iplik ve kumaş',")
R("+satir('Gıda hattı (Bant 4)',", "+satir('Tekstil hattı (Bant 5)',AYAR.tekstil.hedef,!!S.tekHat||undefined,S.tekHat?'kuruldu':`₺${f(AYAR.tekstil.fiyat)} · koleksiyon sezonu, kapalı kasa ister`)+satir('Gıda hattı (Bant 4)',")
R("${S.gidaHat?' + '+(S.gida||0)+' gıda':''}", "${S.gidaHat?' + '+(S.gida||0)+' gıda':''}${S.tekHat?' + '+(S.tekstil||0)+' tekstil':''}", 2)
R("so.urun==='gıda'?'gıda hattı':'sunta hattı'", "so.urun==='gıda'?'gıda hattı':so.urun==='tekstil'?'tekstil hattı':'sunta hattı'")
R("CORE.on.rakip=r=>{", "CORE.on.kilit=m=>{notify({t:'Bant duracak: tomruk parası yok',s:m,u:1,go:()=>goScr('banka')})};CORE.on.rakip=r=>{")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch37 tamam')
