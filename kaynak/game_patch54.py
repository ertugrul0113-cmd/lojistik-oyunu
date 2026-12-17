# v4.9.2: deneme için oyun açılınca Bant 1B ücretsiz kurulur (S.bant2Ver, bir kez; oyuncu "hedef koyma, şimdi kullanmak istiyorum").
# v4.9.1 DENEME AYARI (oyuncu: "şimdilik koy deneme yapacağım"): kilit yok, kurulum ₺400.000, ekip ₺120.000/ay. Oyunu kolaylaştırır; denemeden sonra
# fiyat ve kilit yeniden ayarlanacak. İlk ayar: Ulusal + Bant 1 seviye 3 + ₺45M satış, ₺14M, ₺190k/ay.
# v4.9 İkinci kereste bandı (Bant 1B): oyuncu "bir bant daha koy" dedi, ikinci kereste bandını seçti.
# Ana binanın kuzeyinde ek salon. Aynı besleme alanından, aynı tomruktan, aynı depoya kereste üretir; seviyesi yok (vardiyada 28 palet).
# Açılış: Ulusal firma + Bant 1 en üst seviyede (3) + ₺45M kereste satışı. Kurulum ₺14M (krediyle de), ekip ayda ₺190.000, +38 kW. Palet ~₺7.350, tomruk ₺3.200: hepsi satılırsa ~7 ayda, talep sınırıyla daha geç öder.
# Kurulunca yerli tomruk tedarikçisi aynı anda 3 tır gönderir (eskiden 2): yoksa iki bant tomruksuz kalır.
# ZOR OYUN: üretim iki katına yakın çıkar ama tomruk, depo ve kereste talebi de iki kat ister. Sipariş yokken depo dolar, ekip maaşı akar;
# 3 vardiyada iki bant tomruğun yetişmediği sınıra dayanır. "Bandı durdur" var, maaş yine ödenir.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("  gida:{fiyat:8000000,", "  bant2:{fiyat:400000,maas:120000,kw:38,palet:28,yerliEk:1,hedef:{}},\n  gida:{fiyat:8000000,")
# tomruk tedarikçisi: ikinci bantla 3 tır
R("AYAR.yerliMax", "yerliMaxN()", 3)
R(" function hedefListe(H){", " function yerliMaxN(){return AYAR.yerliMax+(S&&S.bant2?AYAR.bant2.yerliEk:0)}\n function hedefListe(H){")
R("  if(H.sunta)r.push(", "  if(H.bantSv)r.push({ad:`Bant 1 seviye ${H.bantSv} olsun`,v:S.bantSv||1,h:H.bantSv});\n  if(H.sunta)r.push(")
# üretim: Bant 1 ile aynı besleme alanı, talaş, depo
R("   {const a=depoAylik();if(a)pl('kira'", r"""   // ikinci kereste bandı (Bant 1B): aynı besleme alanından, aynı depoya
   if(!S.bant2Ver){S.bant2Ver=1;if(!S.bant2){S.bant2=1;S.prog2=0;msg('Deneme: ikinci kereste bandı (Bant 1B) kuruldu, ücretsiz. Fabrikanın içinde Bant 1’in yanında.');emit('bant',S.bant)}}
   if(S.bant2){const U=AYAR.bant2;let b2=S.bant2Dur?'durdu':!vard?'vardiya':depoTop()>=AYAR.depoKap?'dolu':S.besleme<AYAR.tomrukPalet?((S.tomruk<AYAR.tomrukPalet&&!S.aktarim)?'tomruk':'besleme'):'calisiyor';
    if(b2!==S.bant2B){const e=S.bant2B;S.bant2B=b2;if(e&&e!=='vardiya'&&b2==='tomruk')msg('Bant 1B durdu: tomruk bitti. İki bant tomruğu iki kat hızlı yer.');emit('bant',S.bant)}
    if(b2==='calisiyor'){S.prog2=(S.prog2||0)+dm*U.palet/(8*60)*uretimC(h,t);while(S.prog2>=1&&S.besleme>=AYAR.tomrukPalet&&depoTop()<AYAR.depoKap){S.prog2-=1;S.depo++;S.talas=Math.min(AYAR.sunta.silo,+((S.talas||0)+AYAR.sunta.talasUret).toFixed(2));S.besleme=+(S.besleme-AYAR.tomrukPalet).toFixed(2);S.bugun.uretilen++;S.bugun.uretilen2=(S.bugun.uretilen2||0)+1;{const g=gs(),E=AYAR.enerji;g.ur++;g.tKul+=AYAR.tomrukPalet;sh().ur++;suKullan(E.suPalet)}emit('palet')}}
    {const m=U.maas*(S.maasC||1);pl('maas',-m*dm/(AYAR.ayGun*1440))}}
   {const a=depoAylik();if(a)pl('kira'""")
R("if(S.suntaHat)L.push(['Bant 2 · sunta'", "if(S.bant2)L.push(['Bant 1B · kereste',S.bant2B==='calisiyor'?AYAR.bant2.kw:0]);if(S.suntaHat)L.push(['Bant 2 · sunta'")
R("...(S.gidaHat?[['Gıda ekibi (Bant 4)'", "...(S.bant2?[['İkinci kereste bandı ekibi (Bant 1B)',Math.round(AYAR.bant2.maas*(S.maasC||1))]]:[]),...(S.gidaHat?[['Gıda ekibi (Bant 4)'")
# yatırım kredisi
R("  gida:{ad:'Gıda hattı (Bant 4)'", "  bant2:{ad:'İkinci kereste bandı (Bant 1B)',fiyat:()=>AYAR.bant2.fiyat,kur:()=>api.bant2Kur(),acik:()=>!S.bant2},\n  gida:{ad:'Gıda hattı (Bant 4)'")
# api
R("  gidaKur(){", r"""  bant2Kur(){const U=AYAR.bant2;if(S.bant2)return false;if(!hedefListe(U.hedef).tamam){msg('İkinci kereste bandı kilitli: önce hedefi tamamla');return false}if(!api.harca(U.fiyat,'İkinci kereste bandı (Bant 1B) kurulumu'))return false;S.bant2=1;S.prog2=0;
   msg(`İkinci kereste bandı kuruldu: vardiyada ${U.palet} palet daha. Aynı besleme alanından tomruk yer; yerli tedarikçi artık aynı anda ${yerliMaxN()} tır gönderir.`);duy('yatirim','bant2');kaydet();emit('bant',S.bant);return true},
  bant2Dur(){S.bant2Dur=S.bant2Dur?0:1;msg(S.bant2Dur?'Bant 1B durduruldu: tomruk yemez, ekip maaşı yine ödenir':'Bant 1B çalışıyor');kaydet();emit('bant',S.bant)},
  bant2HTML(){const U=AYAR.bant2,h=hedefListe(U.hedef),sv=AYAR.bantSv[(S.bantSv||1)-1].palet;
   if(!S.bant2)return`<div class="tile"><h3>İkinci kereste bandı (Bant 1B)</h3><p>Ana binanın yanına ikinci bir kereste bandı. Vardiyada ${U.palet} palet daha üretir (Bant 1 şu an ${sv}). Aynı besleme alanından tomruk yer, aynı depoya koyar, talaş da verir. Kurulunca yerli tedarikçi aynı anda ${AYAR.yerliMax+U.yerliEk} tır gönderir.</p>
    <p style="color:var(--a)"><b>Risk:</b> tomruk ve depo iki kat hızlı tükenir. Kereste siparişi yetmezse depo dolar, iki bant da durur; ekip maaşı yine ödenir.</p>
    <dl><dt>Kurulum</dt><dd>₺${f(U.fiyat)}</dd><dt>Ekip</dt><dd>ayda ₺${f(U.maas)}</dd><dt>Elektrik</dt><dd>+${U.kw} kW</dd><dt>Tomruk</dt><dd>palet başına ${String(AYAR.tomrukPalet).replace('.',',')} ton</dd></dl>
    <ul class="goal">${h.r.map(x=>`<li class="${x.v>=x.h?'ok':''}">${x.ad}${x.h>=1e5?` (%${Math.floor(Math.min(1,x.v/x.h)*100)})`:x.h>1?` (${Math.min(x.v,x.h)}/${x.h})`:''}</li>`).join('')}</ul>
    <button class="btn" data-y="bant2" ${h.tamam&&S.kasa>=U.fiyat?'':'disabled'}>${h.tamam?`Kur · ₺${f(U.fiyat)}`:'Hedef tamamlanınca açılır'}</button>${h.tamam?yatButon('bant2'):''}</div>`;
   const sb={calisiyor:'çalışıyor',vardiya:'vardiya dışı',dolu:'depo dolu',tomruk:'tomruk yok',besleme:'besleme bekliyor',durdu:'durduruldu'}[S.bant2B]||'bekliyor';
   return`<div class="tile"><h3>İkinci kereste bandı (Bant 1B)</h3><dl><dt>Durum</dt><dd class="${S.bant2B==='calisiyor'?'up':S.bant2B==='vardiya'?'':'dn'}">${sb}</dd><dt>Bugün</dt><dd>${S.bugun.uretilen2||0} palet (iki bant ${S.bugun.uretilen||0})</dd><dt>Kapasite</dt><dd>vardiyada ${sv} + ${U.palet} palet</dd><dt>Tomruk tırı</dt><dd>aynı anda en çok ${yerliMaxN()}</dd><dt>Ekip</dt><dd>ayda ₺${f(Math.round(U.maas*(S.maasC||1)))}</dd></dl>
    <button class="btn sec" data-y="bant2Dur">${S.bant2Dur?'Bandı çalıştır':'Bandı durdur (sipariş yokken)'}</button>
    <p>Durdurunca tomruk yemez, ekip maaşı yine ödenir.</p></div>`},
  gidaKur(){""")
R("api.ofisHTML()+api.suntaHTML()", "api.ofisHTML()+api.bant2HTML()+api.suntaHTML()")
R("if(b.dataset.y==='gida')CORE.gidaKur();", "if(b.dataset.y==='gida')CORE.gidaKur();if(b.dataset.y==='bant2')CORE.bant2Kur();if(b.dataset.y==='bant2Dur')CORE.bant2Dur();")
R("    +satir('Sunta hattı (Bant 2)',", "    +satir('İkinci kereste bandı (Bant 1B)',AYAR.bant2.hedef,!!S.bant2||undefined,S.bant2?'kuruldu':`₺${f(AYAR.bant2.fiyat)} · vardiyada ${AYAR.bant2.palet} palet daha, 3 tomruk tırı`)\n    +satir('Sunta hattı (Bant 2)',")
# durum yazısı
R("durum(){const yt=S.tomrukYolda.find(o=>!o.geldi);return{bant:{calisiyor:'Bant 1 çalışıyor',", "durum(){const yt=S.tomrukYolda.find(o=>!o.geldi);return{bant:(S.bant2&&S.bant!=='vardiya'?(S.bant2B==='calisiyor'?'1B çalışıyor · ':'1B '+({durdu:'durduruldu',dolu:'depo dolu',tomruk:'tomruk yok',besleme:'bekliyor'}[S.bant2B]||'')+' · '):'')+({calisiyor:'Bant 1 çalışıyor',")
R("dolu:'Durdu · depo dolu'}[S.bant]||'—',", "dolu:'Durdu · depo dolu'}[S.bant]||'—'),")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch54 tamam')
