# v4.5 Tesisteki Enerji ve Su kartları gerçek oyun verisiyle (CORE.enerjiAnlik, CORE.tankBilgi, topla).
# Eskiden oyunda da bağımsız bir deneme simülasyonu gösteriyordu (rüzgâr, batarya, "Kurulabilecekler (deneme)",
# 10.000 L tank, 1.500 L'de kendiliğinden dolan mazot). Oyuncu "üretilen tüketimden fazla ama satış sıfır" diye
# not etti: kart oyunun hesabıyla tutmuyordu. Artık anlık tüketim dökümü, güneş, şebekeye satış (neden sıfır
# olduğu yazılı), bugünkü kWh, haftalık fatura ve mazot tankı (doldur, otomatik, büyüt) gerçek veriden.
# Parent CORE yoksa (tesis tek başına açılırsa) eski deneme kartı kalır.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("function resCard(k){cardK=k;sel=-1;markFlow(-1);const en=k==='en';",
r"""function pTl(n){return'₺'+Math.round(n).toLocaleString('tr-TR')}
function pEnBody(){const e=P.enerjiAnlik(),b=P.topla(P.gunler(1)),S=P.S(),A=P.AYAR,kw=x=>x.toFixed(x<10&&x%1?1:0).replace('.',',')+' kW';
 const neden=!e.gunes?'Güneş paneli kurulu değil: elektriğin hepsi şebekeden.':e.pv<=0?'Gece: güneş üretmiyor, hepsi şebekeden.':e.satis>0?`Güneş tüketimden ${kw(e.satis)} fazla: fazlası şebekeye ₺${String(e.satFiyat).replace('.',',')}/kWh satılıyor.`:`Güneş ${kw(e.pv)} üretiyor ama tesis ${kw(e.kw)} çekiyor: fazla yok, satış sıfır. Satış ancak üretim tüketimi geçince olur (bant durunca, vardiya bitince, yazın öğleden sonra). Bu mevsimde tepe ${kw(e.tepe)}.`;
 const fat=S.fatura.kwh*e.kwhFiyat-(S.fatura.sat||0)*e.satFiyat;
 return`<div class="big2"><div><small>Tesis çekiyor</small><b>${kw(e.kw)}</b></div><div><small>Güneşten</small><b>${e.gunes?kw(e.pv):'yok'}</b></div><div><small>Şebekeye satılan</small><b>${kw(e.satis)}</b></div></div>
 <p class="${e.satis>0?'ok':'warn0'}">${neden}</p>
 <dl>${e.L.map(x=>`<dt>${x[0]}</dt><dd>${x[1]?kw(x[1]):'duruyor'}</dd>`).join('')}<dt>Şebekeden alınan (şu an)</dt><dd>${kw(e.sebeke)}</dd></dl>
 <h3>Bugün</h3><dl><dt>Harcanan</dt><dd>${Math.round(b.kwh).toLocaleString('tr-TR')} kWh</dd>${e.gunes?`<dt>Güneşten üretilen</dt><dd>${Math.round(b.pv).toLocaleString('tr-TR')} kWh</dd><dt>Şebekeye satılan</dt><dd>${Math.round(b.pvSat).toLocaleString('tr-TR')} kWh</dd>`:''}<dt>Şebekeden alınan</dt><dd>${Math.round(b.sebeke).toLocaleString('tr-TR')} kWh</dd><dt>Bu hafta fatura (şimdiye kadar)</dt><dd>${pTl(fat)}</dd><dt>Elektrik fiyatı</dt><dd>₺${String(e.kwhFiyat).replace('.',',')} / kWh</dd></dl>`}
function pTank(){const t=P.tankBilgi(),f=x=>Math.round(x).toLocaleString('tr-TR');
 if(!t.var)return`<h3>Mazot tankı</h3><p>Kurulu değil. Kurulunca seferler mazotu tanktan, toptan %8 ucuza alır. Sol üstteki <b>Büyüt</b> panelinde hedefi görünür.</p>`;
 const N=t.sonraki,h=N&&N.hedef,yz=Math.round(t.L/t.kap*100);
 return`<h3>Mazot tankı · ${f(t.kap)} L</h3><div class="pbar"><i style="width:${yz}%;background:${t.L<t.esik?'#f0a020':'#2a6df4'}"></i></div>
 <dl><dt>Tankta</dt><dd>${f(t.L)} / ${f(t.kap)} L · %${yz}</dd><dt>Toptan fiyat</dt><dd>₺${t.birim.toFixed(1).replace('.',',')} / L (pompa ₺${t.pompa.toFixed(1).replace('.',',')})</dd><dt>Otomatik doldurma</dt><dd>${t.oto?`açık · ${f(t.esik)} L altında`:'kapalı'}</dd>${t.aylik?`<dt>Bakım ve sigorta</dt><dd>ayda ${pTl(t.aylik)}</dd>`:''}</dl>
 ${t.not?`<p class="warn">Otomatik dolmadı: ${t.not}.</p>`:''}
 <div class="row2"><button class="go" data-p="doldur">Doldur · ${pTl((t.kap-t.L)*t.birim)}</button><button class="go sec" data-p="oto">Otomatik: ${t.oto?'açık':'kapalı'}</button></div>
 ${N?`<p style="margin-top:8px"><b>Büyük tank: ${f(N.kap)} L</b> · ${pTl(N.fiyat)}, ayda ${pTl(N.aylik)}. Mazot zammı duyurulunca önceden doldurursun; ama para tankta yatar.</p>${h.tamam?`<button class="go" data-p="buyut">Tankı büyüt · ${pTl(N.fiyat)}</button>`:`<p class="kil">🔒 ${h.r.map(x=>`${x.ad} (${x.h>=1e5?'%'+Math.floor(Math.min(1,x.v/x.h)*100):Math.min(x.v,x.h)+'/'+x.h})`).join(' · ')}</p>`}`:'<p>Tank en büyük boyda.</p>'}`}
function pSuBody(){const b=P.topla(P.gunler(1)),S=P.S(),A=P.AYAR,E=A.enerji,ku=!!S.yat.kuyu;
 return`<div class="big2"><div><small>Bugün su</small><b>${b.su.toFixed(1).replace('.',',')} m³</b></div><div><small>Kuyudan</small><b>${ku?b.suKuyu.toFixed(1).replace('.',','):'yok'}</b></div><div><small>Bu hafta fatura</small><b>${pTl(S.fatura.su*E.suFiyat)}</b></div></div>
 <dl><dt>Temel kullanım</dt><dd>günde ${E.suBaz} m³</dd><dt>Üretim</dt><dd>palet başına ${String(E.suPalet).replace('.',',')} m³</dd><dt>Şebeke suyu</dt><dd>₺${E.suFiyat} / m³</dd></dl>
 <p>${ku?'Kuyu suyun çoğunu karşılıyor; pompası elektrik harcar.':'Su kuyusu kurulu değil: suyun hepsi şebekeden. Büyüt panelinde hedefi görünür.'}</p>`}
function pResCard(k){cardK=k;sel=-1;markFlow(-1);const en=k==='en';
 card.innerHTML=`<div class="hd"><div><small>Tekirdağ tesisi · gerçek veriler</small><b>${en?'Enerji ve mazot':'Su'}</b></div><button class="x" aria-label="Kapat">×</button></div><div id="rb">${en?pEnBody():pSuBody()}</div><div id="rbT">${en?pTank():''}</div>`;
 card.classList.add('wide');card.hidden=false;card.querySelector('.x').onclick=()=>{showCard(-1)};pTankBag()}
function pTankBag(){const T=document.getElementById('rbT');if(!T)return;T.querySelectorAll('[data-p]').forEach(b=>b.onclick=()=>{const a=b.dataset.p;if(a==='doldur')P.tankDoldur();else if(a==='oto')P.otoMazot(!P.S().otoMazot);else if(a==='buyut')P.tankBuyut();T.innerHTML=pTank();pTankBag()})}
function resCard(k){if(P&&(k==='en'||k==='su')){pResCard(k);return}cardK=k;sel=-1;markFlow(-1);const en=k==='en';""")
R("function resTick(){if(!cardK||card.hidden)return;const b=$('#rb');if(!b)return;",
  "function resTick(){if(!cardK||card.hidden)return;const b=$('#rb');if(!b)return;if(P&&(cardK==='en'||cardK==='su')){b.innerHTML=cardK==='en'?pEnBody():pSuBody();return}")
R("</head>","<style>#card .pbar{height:8px;border-radius:4px;background:#0001;overflow:hidden;margin:4px 0 6px}#card .pbar i{display:block;height:100%;border-radius:4px}#card p.kil{font-size:12px;color:#7a5b00;background:#fff6dc;border-radius:8px;padding:6px 8px}#card p.warn0{font-size:12px;color:#555;background:#f3f5f7;border-radius:8px;padding:6px 8px}</style>\n</head>")
R("const btns=mode==='out'&&P?[['Fabrikaya gir',()=>iceGir(),'main']]","const btns=mode==='out'&&P?[['Enerji ve mazot',()=>goRes('en')],['Fabrikaya gir',()=>iceGir(),'main']]")
R(":root{color-scheme:light;--a:#e3141b;",":root{color-scheme:light;--a:#2563eb;")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch26 tamam')
