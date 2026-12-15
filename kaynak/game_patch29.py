# v2.6 işçiler: ekip morali, tecrübe, istifa, zam ve ikramiye.
# Moral hedefi: 65 + zam (%5 → +7,5) − vardiya (2 vardiya −10, 3 vardiya −28) − fazla mesai (−10). Moral her gün hedefe 3 puan yaklaşır.
# Etki (Bant 1 hızı): moral <25 ×0,8, <40 ×0,9, >80 ×1,03. Tecrübe 120 günde %5'e kadar hızlandırır.
# İstifa: moral 5 gün üst üste 25'in altında → bir işçi istifa eder, bant 1 gün yarı hızda, tecrübe 30 gün geri gider.
# Zam (%5, %10, %15) bütün bant ekibi maaşını kalıcı artırır. İkramiye: kişi başı ₺5.000, moral +15, 30 günde bir.
# Zamsız geçen her ay hedef −4 (en çok −24): zam artırmak sayacı sıfırlar.
# Zor oyun: 3 vardiya artık morali de düşürür; zam vermezsen bant %10 yavaş. Zam ve ikramiye para ister.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("  ofisler:{", "  ekip:{bas:65,zamEtki:150,vard:[0,-10,-28],mesai:-10,gunluk:3,zamlar:[0,.05,.1,.15],ikramiye:{kisi:5000,etki:15,aralik:30},tecrubeGun:120,tecrubeMax:.05,istifaGun:5,zamsizAy:4,zamsizMax:24},\n  ofisler:{")
R("const mc=S.maasC||1,t=oT();", "const mc=(S.maasC||1)*(1+(S.zam||0)),t=oT();")
R("function uretimC(h,t){let c=(S.bantBonus||1)*(ofis('teknik')?1.03:1);", "function uretimC(h,t){let c=(S.bantBonus||1)*(ofis('teknik')?1.03:1)*ekipC(t);")
R("const ofis=k=>!!(S&&S.ofis&&S.ofis[k]);", r"""const ofis=k=>!!(S&&S.ofis&&S.ofis[k]);
 const ekipKisi=()=>6+(vIdx()-1)*4;
 function moralHedef(){const E=AYAR.ekip;let m=E.bas+(S.zam||0)*E.zamEtki+E.vard[vIdx()-1]+(S.mesai&&vIdx()===1?E.mesai:0)-zamsizC();return Math.max(10,Math.min(95,Math.round(m)))}
 function zamsizC(){const E=AYAR.ekip;if(S.zamGun===undefined)S.zamGun=ZG().d;return Math.min(E.zamsizMax,Math.floor(Math.max(0,ZG().d-(S.zamGun||1))/30)*E.zamsizAy)}
 function ekipInit(){if(S.moral===undefined)S.moral=moralHedef();if(S.tecrube===undefined)S.tecrube=Math.min(AYAR.ekip.tecrubeGun,(S.gun||1)-1)}
 function moralC(){const m=S.moral===undefined?65:S.moral;return m<25?.8:m<40?.9:m>80?1.03:1}
 function ekipC(t){if(!S)return 1;const E=AYAR.ekip;return moralC()*(1+Math.min(1,(S.tecrube||0)/E.tecrubeGun)*E.tecrubeMax)*((S.istifaBit||0)>t?.5:1)}
 function ekipGun(){ekipInit();const E=AYAR.ekip,h=moralHedef();S.moral=S.moral<h?Math.min(h,S.moral+E.gunluk):Math.max(h,S.moral-E.gunluk);S.tecrube=(S.tecrube||0)+1;
  if(S.moral<25){S.dusukMoral=(S.dusukMoral||0)+1;if(S.dusukMoral>=E.istifaGun){S.dusukMoral=0;S.istifaBit=T()+1440;S.tecrube=Math.max(0,S.tecrube-30);S.moral=Math.min(95,S.moral+8);msg('Bir işçi istifa etti: yerine yeni biri alınıyor, bant bugün yarı hızda. Ekibin tecrübesi düştü.')}
   else if(S.dusukMoral===2)msg(`Ekip morali çok düşük (${Math.round(S.moral)}): ${E.istifaGun-S.dusukMoral} gün içinde düzelmezse istifa gelir. Zam, ikramiye ya da daha az vardiya.`)}else S.dusukMoral=0}""")
R("olayGun(dayN);navlunGun();rakipGun();yatKrediGun();", "olayGun(dayN);navlunGun();rakipGun();yatKrediGun();ekipGun();")
R("   <dt>Fazla mesai</dt><dd>${acik?'bugün var':'bugün yok'} · bu ay ${S.mesaiAy}/${M.ayLimit} gün</dd></dl>",
  r"""   <dt>Fazla mesai</dt><dd>${acik?'bugün var':'bugün yok'} · bu ay ${S.mesaiAy}/${M.ayLimit} gün</dd></dl>
   ${(()=>{ekipInit();const E=AYAR.ekip,m=Math.round(S.moral),hd=moralHedef(),mc=moralC(),tc=Math.min(1,(S.tecrube||0)/E.tecrubeGun)*E.tecrubeMax,n=ekipKisi(),ik=n*E.ikramiye.kisi,son=S.ikramiyeGun?ZG().d-S.ikramiyeGun:999,zm=Math.round(AYAR.ayGiderleri.filter(x=>x[2]==='maas').reduce((a,x)=>a+x[1],0)/(1+(S.zam||0)));
    return`<p style="margin:12px 0 4px;font-weight:700">Ekip morali ve tecrübe</p><div class="lvl"><i style="width:${m}%;background:${m<25?'#e3141b':m<40?'#f0a020':'#2f9e5b'}"></i></div>
    <dl><dt>Moral</dt><dd class="${m<40?'dn':m>80?'up':''}">${m} / 100 · ${hd>m?'yükseliyor':hd<m?'düşüyor':'sabit'} (hedef ${hd})</dd><dt>Bant hızına etkisi</dt><dd>${mc===1?'yok':(mc>1?'+':'−')+'%'+Math.round(Math.abs(mc-1)*100)}${tc?` · tecrübe +%${(tc*100).toFixed(1).replace('.',',')}`:''}${(S.istifaBit||0)>T()?' · <span class="dn">istifa: bugün yarı hız</span>':''}</dd>
    <dt>Morali düşüren</dt><dd>${[vIdx()>1?`${vIdx()} vardiya (${E.vard[vIdx()-1]})`:'',S.mesai&&vIdx()===1?`fazla mesai (${E.mesai})`:'',zamsizC()?`${Math.floor((ZG().d-(S.zamGun||1))/30)} aydır zam yok (−${zamsizC()})`:''].filter(Boolean).join(', ')||'yok'}</dd></dl>
    <div class="seg">${E.zamlar.map((z,i)=>`<button data-y="zam${i}" class="${(S.zam||0)===z?'on':''}">${z?`Zam %${z*100}`:'Zam yok'}</button>`).join('')}</div>
    <p>Zam bant ekibi maaşını kalıcı artırır (%5 ≈ ayda ₺${f(Math.round(zm*.05))}), moral hedefini %5 başına 7,5 puan yükseltir; zam yapılmayan her ay hedef 4 puan düşer (en çok 24), zam artırınca sayaç sıfırlanır. Moral 40'ın altında bant %10, 25'in altında %20 yavaşlar; 5 gün 25'in altında kalırsa istifa gelir.</p>
    <button class="btn sec" data-y="ikramiye" ${son<E.ikramiye.aralik||S.kasa<ik?'disabled':''}>${son<E.ikramiye.aralik?`İkramiye ${E.ikramiye.aralik-son} gün sonra verilebilir`:`İkramiye ver · ₺${f(ik)} (${n} kişi) · moral +${E.ikramiye.etki}`}</button>`})()}""")
R("  ofisKur(k){", r"""  zamYap(i){const z=AYAR.ekip.zamlar[i];if(z===undefined)return false;if(z>(S.zam||0))S.zamGun=ZG().d;S.zam=z;olayUygula();msg(z?`Bant ekibine %${z*100} zam yapıldı: moral hedefi ${moralHedef()}.`:'Zam geri alındı: moral düşecek.');kaydet();emit('banka');return true},
  ikramiye(){ekipInit();const E=AYAR.ekip,ik=ekipKisi()*E.ikramiye.kisi;if(S.ikramiyeGun&&ZG().d-S.ikramiyeGun<E.ikramiye.aralik)return false;if(!api.harca(ik,`İkramiye (${ekipKisi()} kişi)`,'maas'))return false;S.ikramiyeGun=ZG().d;S.moral=Math.min(100,S.moral+E.ikramiye.etki);msg(`İkramiye verildi: moral ${Math.round(S.moral)}. Zamanla hedefe (${moralHedef()}) döner.`);kaydet();emit('banka');return true},
  ekipDurum:()=>{ekipInit();return{moral:S.moral,hedef:moralHedef(),c:ekipC(T()),tecrube:S.tecrube}},ekipGunTest:()=>ekipGun(),
  ofisKur(k){""")
R("if(b.dataset.y==='depoRaf')CORE.depoRafKur();", "if(b.dataset.y==='depoRaf')CORE.depoRafKur();if(/^zam\\d$/.test(b.dataset.y))CORE.zamYap(+b.dataset.y.slice(3));if(b.dataset.y==='ikramiye')CORE.ikramiye();")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch29 tamam')
