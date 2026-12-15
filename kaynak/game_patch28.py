# v2.5 yönetim ofisleri (tasarım notlarındaki tablo): kurulum + aylık maaş, karşılığında ölçülebilir etki.
# Sevkiyat ve filo planlama (Bölge, ₺40k, ₺17k/ay): rampada yükleme %15 hızlı.
# Satın alma (Bölge, ₺30k, ₺16k/ay): yerli tomruk %2 ucuz (tedarikçi pazarlığı).
# Teknik servis ve bakım (Ulusal, ₺50k, ₺20k/ay): Bant 1 %3 hızlı; forklift arızası olayında yükleme yavaşlamaz.
# Hukuk ve sigorta (Ulusal, ₺35k, ₺22k/ay): karşılıksız çekte icra tahsil ihtimali %50 → %80; yangın sigortası ek primi yarıya iner.
# Dış ticaret ve gümrük (İhracatçı, ₺60k, ₺25k/ay): beyanname ücretsiz, döviz makası %1 → %0,5, yurt dışı alıcının fiyat kırması %8 → %5.
# Zor oyun: her ofis ancak tesis dolu çalışırken kendini öder (satın alma tek vardiyada ayda ~₺8k net); boşken maaşı zarar.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("  depoSv:[", """  ofisler:{sevkiyat:{ad:'Sevkiyat ve filo planlama',donem:1,kur:40000,maas:17000,etki:'Rampada yükleme %15 hızlı: araç tesisten daha erken çıkar.'},
   satinalma:{ad:'Satın alma',donem:1,kur:30000,maas:16000,etki:'Yerli tomruk %2 ucuz (tedarikçi pazarlığı).'},
   teknik:{ad:'Teknik servis ve bakım',donem:2,kur:50000,maas:20000,etki:'Bant 1 düzenli bakımla %3 hızlı; forklift arızasında yükleme yavaşlamaz.'},
   hukuk:{ad:'Hukuk ve sigorta',donem:2,kur:35000,maas:22000,etki:'Karşılıksız çekte icra tahsil ihtimali %50 → %80; yangın sigortası ek primi yarıya iner.'},
   dis:{ad:'Dış ticaret ve gümrük',donem:3,kur:60000,maas:25000,etki:'Gümrük beyannamesi ücretsiz, döviz makası %1 → %0,5, yurt dışı alıcının fiyat kırması %8 → %5.'}},
  depoSv:[""")
R("function olayUygula(){if(!S)return;const mc=S.maasC||1,t=oT();", "const ofis=k=>!!(S&&S.ofis&&S.ofis[k]);\n function olayUygula(){if(!S)return;const mc=S.maasC||1,t=oT();")
R("  if(S.sigortaEk)AYAR.ayGiderleri.push(['Yangın sigortası ek primi (söndürme sistemi yok)',S.sigortaEk,'ofis']);",
  "  if(S.sigortaEk)AYAR.ayGiderleri.push(['Yangın sigortası ek primi (söndürme sistemi yok)',ofis('hukuk')?Math.round(S.sigortaEk/2):S.sigortaEk,'ofis']);\n  for(const k in AYAR.ofisler)if(ofis(k))AYAR.ayGiderleri.push([`Ofis: ${AYAR.ofisler[k].ad}`,Math.round(AYAR.ofisler[k].maas*mc),'ofis']);\n  AYAR.cek.takipOran=ofis('hukuk')?.8:.5;AYAR.doviz.makas=ofis('dis')?.005:.01;AYAR.terminal.liman.beyan=ofis('dis')?0:4000;AYAR.terminal.liman.doyma=ofis('dis')?.05:.08;")
R("AYAR.tomrukTon=Math.round(OB.tomruk*(aktif('orman')?1.2:1)*(S.tomrukC||1));", "AYAR.tomrukTon=Math.round(OB.tomruk*(aktif('orman')?1.2:1)*(S.tomrukC||1)*(ofis('satinalma')?.98:1));")
R("{let y=OB.yukleme;if(aktif('sayim'))y*=2;if(S.forkliftBit>t)y*=.7;AYAR.yuklemePalet=y}", "{let y=OB.yukleme;if(aktif('sayim'))y*=2;if(S.forkliftBit>t&&!ofis('teknik'))y*=.7;if(ofis('sevkiyat'))y*=.85;AYAR.yuklemePalet=y}")
R("function uretimC(h,t){let c=S.bantBonus||1;", "function uretimC(h,t){let c=(S.bantBonus||1)*(ofis('teknik')?1.03:1);")
R("  depoRafKur(){", r"""  ofisKur(k){const O=AYAR.ofisler[k];if(!O||ofis(k))return false;if((S.donem||0)<O.donem){msg(`${O.ad} ${AYAR.donemler[O.donem].ad} döneminde açılır`);return false}
   if(!api.harca(O.kur,`${O.ad} ofisi kurulumu`,'yatirim'))return false;S.ofis=S.ofis||{};S.ofis[k]=ZG().d;olayUygula();msg(`${O.ad} ofisi kuruldu: ${O.etki} Ayda ₺${f(O.maas)} maaş.`);kaydet();emit('banka');return true},
  ofisKapat(k){if(!ofis(k))return false;delete S.ofis[k];olayUygula();msg(`${AYAR.ofisler[k].ad} ofisi kapatıldı: maaş durdu, kurulum parası geri gelmez.`);kaydet();emit('banka');return true},
  ofisHTML(){const mc=S.maasC||1;return`<div class="tile"><h3>Ofisler</h3><p>Ofisler işi hazırlar; para harcayan kararlar yine sende. Her ofisin kurulum bedeli ve aylık maaşı var, ancak tesis dolu çalışırken kendini öder.</p><dl>${Object.entries(AYAR.ofisler).map(([k,O])=>{const ac=(S.donem||0)>=O.donem,v=ofis(k);
    return`<dt><b>${O.ad}</b>${v?' · <span class="up">açık</span>':''}</dt><dd>${v?`ayda ₺${f(Math.round(O.maas*mc))}`:ac?`₺${f(O.kur)} · ayda ₺${f(Math.round(O.maas*mc))}`:`${AYAR.donemler[O.donem].ad} döneminde`}</dd><dd style="grid-column:1/-1;margin:0 0 4px;color:var(--mut)">${O.etki}</dd><dd style="grid-column:1/-1;margin-bottom:10px">${v?`<button class="btn sec" data-y="ofisKapat:${k}">Kapat</button>`:`<button class="btn" data-y="ofis:${k}" ${ac&&S.kasa>=O.kur?'':'disabled'}>${ac?`Kur · ₺${f(O.kur)}`:'Kilitli'}</button>`}</dd>`}).join('')}</dl></div>`},
  depoRafKur(){""")
R("+api.depoHTML()+api.suntaHTML()", "+api.depoHTML()+api.ofisHTML()+api.suntaHTML()")
R("if(b.dataset.y==='depoRaf')CORE.depoRafKur();", "if(b.dataset.y==='depoRaf')CORE.depoRafKur();if(b.dataset.y.startsWith('ofis:'))CORE.ofisKur(b.dataset.y.slice(5));if(b.dataset.y.startsWith('ofisKapat:'))CORE.ofisKapat(b.dataset.y.slice(10));")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch28 tamam')
