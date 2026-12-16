/* ===== v4.3 Döviz ve Merkez Bankası: Banka'nın başında piyasa bölümü, üst çubukta kur, döviz penceresi ===== */
(()=>{
const S_=()=>CORE.S(),f=n=>Math.round(n).toLocaleString('tr-TR'),k2=x=>(+x).toFixed(2).replace('.',','),y1=x=>String(+(+x).toFixed(1)).replace('.',',');
const css=document.createElement('style');css.textContent=`
.pyW{grid-column:1/-1;display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px}
.pyW .tile h3{display:flex;justify-content:space-between;align-items:center}
.py-b{font-size:22px;font-weight:800;color:var(--ink);font-variant-numeric:tabular-nums;line-height:1.1}.py-b small{font-size:12px;font-weight:600;color:var(--mut)}
.py-d{font-size:12px;font-weight:700}.py-d.up{color:#12804f}.py-d.dn{color:#c4121a}.py-d.es{color:#69717b}
.py-r{display:flex;justify-content:space-between;align-items:flex-end;gap:8px;padding:6px 0}.py-r+.py-r{border-top:1px solid var(--ln)}
.py-r svg{flex:none;width:92px;height:30px}.py-s{font-size:11.5px;color:var(--mut);line-height:1.4;margin:6px 0 0}
.py-l{list-style:none;margin:4px 0 0;padding:0;font-size:12px}.py-l li{display:flex;gap:6px;padding:3px 0;align-items:baseline}.py-l li i{font-style:normal;flex:none;width:18px;text-align:center}
.py-l li em{font-style:normal;margin-left:auto;font-size:10.5px;color:var(--mut);white-space:nowrap}.py-l li.k{color:#9aa4ad}
.py-al{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}.py-al .btn{font-size:12px;padding:7px 8px;width:auto;flex:1 1 40%;margin:0;line-height:1.25}
.py-mb{display:flex;gap:10px;align-items:center}.py-mb .py-b{font-size:28px}
.py-k{display:inline-block;margin-top:6px;padding:4px 9px;border-radius:99px;font-size:11.5px;font-weight:700;background:#fff4d6;color:#8a6100}.py-k.up{background:#ffe3e4;color:#a50e15}.py-k.dn{background:#e3f6ec;color:#0d6b41}
body:has(#pop:not([hidden])) #gorK{display:none}
#dovizB small{font-weight:600;opacity:.75;margin-left:4px;font-size:.8em}`;
document.head.appendChild(css);

function cizgi(v,renk){if(!v||v.length<2)return'<svg viewBox="0 0 92 30"></svg>';const lo=Math.min(...v),hi=Math.max(...v),r=hi-lo||1;
 const p=v.map((x,i)=>`${(i/(v.length-1)*90+1).toFixed(1)},${(28-(x-lo)/r*26).toFixed(1)}`).join(' ');return`<svg viewBox="0 0 92 30" aria-hidden="true"><polyline points="${p}" fill="none" stroke="${renk}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg>`}
function degis(g){if(!g||g.length<2)return{d:0,y:0};const a=g[g.length-2],b=g[g.length-1],c=g[0];return{d:(b/a-1)*100,y:(b/c-1)*100}}
const dY=x=>`<span class="py-d ${x>0.005?'up':x<-0.005?'dn':'es'}">${x>0.005?'▲':x<-0.005?'▼':'■'} %${y1(Math.abs(x))}</span>`;
function kurlar(){const S=S_(),D=CORE.AYAR.doviz;return{eur:(S.kur||{}).eur||D.eur,usd:(S.kur||{}).usd||D.usd}}

function piyasaHTML(){const S=S_(),K=kurlar(),E=(S.doviz||{}).eur||0,U=(S.doviz||{}).usd||0,b=S.banka,d=Math.floor(CORE.T()/1440)+1,A=CORE.AYAR,mk=A.doviz.makas;
 const ge=degis(S.kurGec),gu=degis(S.usdGec);
 const hesap=`<div class="tile"><h3>Döviz hesabım</h3>
  <div class="py-r"><div><div class="py-b">€${f(E)}</div><small style="color:var(--mut)">≈ ₺${f(E*K.eur)}</small></div></div>
  <div class="py-r"><div><div class="py-b">$${f(U)}</div><small style="color:var(--mut)">≈ ₺${f(U*K.usd)}</small></div></div>
  <div class="py-al">${[1000,5000,20000].map(m=>`<button class="btn sec" data-dv="al:${m}" ${S.kasa<m*K.usd*(1+mk)?'disabled':''}>$${f(m)} al<small style="display:block;font-weight:400;opacity:.75">₺${f(m*K.usd*(1+mk))}</small></button>`).join('')}${U>=1?`<button class="btn sec" data-dv="sat:${Math.floor(U)}">$${f(U)} sat<small style="display:block;font-weight:400;opacity:.75">+₺${f(Math.floor(U)*K.usd*(1-mk))}</small></button>`:''}</div>
  <p class="py-s">Dolar giderleri (kimya hammaddesi, sac bobini, gemi navlunu) önce dolar hesabından ödenir, yetmeyen kısmı o günkü kurla ₺'den.</p>
  ${E>0?`<button class="btn" data-d="boz:all">€${f(E)} bozdur · +₺${f(E*K.eur*(1-mk))}</button>${E>=2000?` <button class="btn sec" data-d="boz:half">Yarısını bozdur</button>`:''}`:''}
  <p class="py-s">Alırken ve bozdururken banka %${y1(mk*100)} makas keser. Ay sonu ödemesi ₺ ister. Dolar faiz getirmez; mevduattaki ₺ getirir.</p></div>`;
 const kur=`<div class="tile"><h3>Kurlar <small style="font-weight:600;color:var(--mut)">bugün · 30 gün</small></h3>
  <div class="py-r"><div><div class="py-b">₺${k2(K.eur)} <small>€1</small></div>${dY(ge.d)} <span class="py-s">30 günde ${ge.y>=0?'+':'−'}%${y1(Math.abs(ge.y))}</span></div>${cizgi(S.kurGec,'#2a6df4')}</div>
  <div class="py-r"><div><div class="py-b">₺${k2(K.usd)} <small>$1</small></div>${dY(gu.d)} <span class="py-s">30 günde ${gu.y>=0?'+':'−'}%${y1(Math.abs(gu.y))}</span></div>${cizgi(S.usdGec,'#12804f')}</div>
  <p class="py-s">Kur her gün değişir. € yükselirse hesaptaki euro değerlenir; $ yükselirse sac, kimya hammaddesi ve gemi navlunu pahalanır; ucuzken dolar alıp hesapta tutabilirsin.</p></div>`;
 const kf=CORE.krediFaiz?CORE.krediFaiz():null,mf=CORE.mevFaiz?CORE.mevFaiz():null;
 const kr=b.karar?`<span class="py-k ${b.karar.d>0?'up':b.karar.d<0?'dn':''}">Açıklandı: ${b.karar.gun-d} gün sonra ${b.karar.d?`%${b.politika} → %${b.politika+b.karar.d}`:'faiz sabit kalacak'}</span>`:'';
 const mb=`<div class="tile"><h3>Merkez Bankası</h3>
  <div class="py-mb"><div><div class="py-b">%${b.politika}</div><small style="color:var(--mut)">politika faizi</small></div>${b.sonKarar?`<div class="py-s">Son karar gün ${b.sonKarar.gun}:<br><b>${b.sonKarar.d?(b.sonKarar.d>0?'+':'')+b.sonKarar.d+' puan':'sabit'}</b></div>`:''}</div>${kr}
  <ul class="py-l"><li><i>📅</i>Sonraki karar<em>${b.karar?`${b.karar.gun-d} gün sonra`:`ayın 15'i · 8'inde duyurulur`}</em></li>${kf!=null?`<li><i>🏦</i>Bugün kredi faizi<em>%${kf} yıllık</em></li>`:''}${mf!=null?`<li><i>💰</i>Mevduat faizi<em>%${mf} yıllık</em></li>`:''}</ul>
  <p class="py-s">Faiz yeni kredileri, eksi bakiyeyi ve mevduatı etkiler; imzalanmış kredinin faizi değişmez.</p></div>`;
 const ihr=CORE.ihracatAcik?CORE.ihracatAcik():(S.donem||0)>=3,lim=(S.donem||0)>=A.terminal.liman.donem,ac=(x)=>x?'':' class="k"';
 const nere=`<div class="tile"><h3>Döviz nereden gelir, nereye gider</h3>
  <ul class="py-l"><li${ac(ihr)}><i>€</i>İhracat siparişi (İstanbul, %${Math.round((A.doviz.ihrPrim-1)*100)} primli)<em>${ihr?'açık':'İhracatçı + itibar '+A.itibar.ihracatMin}</em></li>
  <li${ac(lim)}><i>€</i>Liman konteyneri (Terminal)<em>${lim?'açık':A.donemler[A.terminal.liman.donem].ad}</em></li>
  <li><i>$</i>Banka'dan dolar al (%${y1(mk*100)} makas)<em>gelir</em></li>
  <li><i>$</i>Kimya hammaddesi ($${A.kimya.usd}/palet)<em>gider</em></li>
  <li><i>$</i>Sac bobini ($${A.metal.sacUsd}/ton) ve gemi navlunu<em>gider</em></li></ul>
  ${lim?'<button class="btn sec" onclick="goScr(\'terminal\')">Terminal\'e git</button>':''}
  <p class="py-s">€ kazanırsın, $ harcarsın. Dolar hesabında para varsa önce o kullanılır.</p></div>`;
 return`<div class="pyW">${hesap}${kur}${mb}${nere}</div>`}

/* Banka ekranı: piyasa bölümü başa, eski Merkez Bankası ve Döviz hesabı kartları kalkar */
const eskiB=CORE.bankaHTML,eskiD=CORE.dovizHTML;
CORE.bankaHTML=function(){let h=eskiB.apply(this,arguments);h=h.replace(/<div class="tile"><h3>Merkez Bankası<\/h3>[\s\S]*?<\/p><\/div>/,'');return piyasaHTML()+h};
CORE.dovizHTML=function(){const h=eskiD.apply(this,arguments),i=h.indexOf('<div class="tile"><h3>Çekler</h3>');return i>=0?h.slice(i):h};
window.piyasaHTML=piyasaHTML;
document.addEventListener('click',e=>{const b=e.target.closest('#scrB [data-dv]');if(!b||b.disabled)return;const[a,m]=b.dataset.dv.split(':');const ok=a==='al'?CORE.dolarAl(+m):CORE.dolarSat(+m);if(ok){window.oyunSes&&oyunSes(a==='al'?'gider':'para');const B=document.getElementById('scrB'),y=B.scrollTop;goScr('banka');B.scrollTop=y}});
/* üst çubukta döviz kutusuna dokununca açılan pencere */
CORE.dovizPop=function(){const S=S_(),K=kurlar(),E=(S.doviz||{}).eur||0,U=(S.doviz||{}).usd||0,b=S.banka,ge=degis(S.kurGec),gu=degis(S.usdGec),C=(S.cekler||[]).filter(c=>!c.son);
 return`<b class="t">Döviz ve piyasa</b><dl><dt>Euro hesabı</dt><dd>€${f(E)} ≈ ₺${f(E*K.eur)}</dd><dt>Dolar hesabı</dt><dd>$${f(U)}</dd><dt>€1</dt><dd>₺${k2(K.eur)} ${dY(ge.d)}</dd><dt>$1</dt><dd>₺${k2(K.usd)} ${dY(gu.d)}</dd><dt>Merkez Bankası</dt><dd>%${b.politika}${b.karar?` → %${b.politika+b.karar.d} (${b.karar.gun-(Math.floor(CORE.T()/1440)+1)} gün)`:''}</dd><dt>Elde çek</dt><dd>${C.length} · ₺${f(C.filter(c=>!c.kirdi).reduce((a,c)=>a+c.tutar,0))}</dd></dl><button onclick="closePop();goScr('banka')" style="width:100%;margin-top:8px;border:0;border-radius:10px;background:#16191d;color:#fff;font:600 13px Rubik,sans-serif;padding:10px;cursor:pointer">Banka'da aç: kurlar, bozdurma, faiz →</button>`};


/* üst çubuktaki döviz kutusu: bakiye ve kur */
setInterval(()=>{if(!CORE.hazir)return;const S=S_(),d=document.getElementById('dovizB');if(!d)return;const E=(S.doviz||{}).eur||0,U=(S.doviz||{}).usd||0,K=kurlar();
 const nc=(S.cekler||[]).filter(c=>!c.son).length,h=`€${f(E)}${U?` · $${f(U)}`:''}${nc?` · ${nc} çek`:''}<small>€₺${k2(K.eur)} · $₺${k2(K.usd)}</small>`;if(d._h!==h){d.innerHTML=h;d._h=h}},700);
})();
