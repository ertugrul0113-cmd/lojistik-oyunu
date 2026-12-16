/* ===== v4.2 Terminal: kalkış panosu, sevkiyat planı, canlı takip, yolda kararlar (tren, uçak, gemi) ===== */
(()=>{
const S_=()=>CORE.S(),f=n=>Math.round(n).toLocaleString('tr-TR'),T=()=>CORE.T();
const IK={gar:'🚆',hava:'✈️',liman:'🚢'},AD={gar:'Tren',hava:'Uçak',liman:'Gemi'},YER={gar:'Halkalı Lojistik Garı',hava:'İstanbul Havalimanı kargo',liman:'Tekirdağ Limanı'};
const css=document.createElement('style');css.textContent=`
.tkW{grid-column:1/-1}
.tkPano{background:#121519;color:#f1c40f;border-radius:12px;padding:10px 12px;font:600 12px/1.25 ui-monospace,Menlo,Consolas,monospace;grid-column:1/-1}
.tkPano h3{color:#fff!important;font:700 13px/1.2 inherit;margin:0 0 6px;letter-spacing:.04em}
.tkPano table{width:100%;border-collapse:collapse}.tkPano td,.tkPano th{padding:4px 6px;text-align:left;white-space:nowrap}
.tkPano th{color:#8a939d;font-size:10px;font-weight:600;border-bottom:1px solid #2b3138}.tkPano tr+tr td{border-top:1px solid #20252b}
.tkPano .dl{display:inline-block;width:64px;height:7px;background:#2b3138;border-radius:4px;overflow:hidden;vertical-align:middle;margin-right:5px}.tkPano .dl i{display:block;height:100%;background:#f1c40f}
.tkPano .ok{color:#52d68a}.tkPano .uy{color:#ff8a5c}.tkPano .blink{animation:tkB 1s steps(2) infinite}@keyframes tkB{50%{opacity:.35}}
.tkK{grid-column:1/-1;background:#fff;border:1px solid var(--ln);border-radius:14px;padding:10px 12px;margin-bottom:2px}
.tkK .bs{display:flex;gap:8px;align-items:center;font-weight:700;font-size:13px}.tkK .bs em{font-style:normal;margin-left:auto;font-size:11px;padding:2px 8px;border-radius:99px;background:#eef1f3;color:#333}
.tkK .bs em.yol{background:#e3f6ec;color:#12804f}.tkK .bs em.bek{background:#fff4d6;color:#8a6100}.tkK .bs em.gec{background:#ffe3e4;color:#c4121a}
.tkHat{position:relative;height:46px;margin:8px 6px 2px}
.tkHat .cz{position:absolute;left:0;right:0;top:20px;height:4px;background:#dfe3e7;border-radius:2px}.tkHat .cz i{display:block;height:100%;background:#2a6df4;border-radius:2px;transition:width .5s}
.tkHat .d{position:absolute;top:16px;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:#fff;border:3px solid #c4cad0;box-sizing:border-box}
.tkHat .d.g{border-color:#2a6df4;background:#2a6df4}.tkHat .d.t{border-color:#16191d}
.tkHat .d span{position:absolute;top:13px;left:50%;transform:translateX(-50%);font-size:9.5px;color:#69717b;white-space:nowrap;font-weight:600}
.tkHat .d:nth-of-type(even) span{top:-15px}.tkHat .d.ilk span{left:-4px;transform:none}.tkHat .d.son span{left:auto;right:-4px;transform:none}
.tkHat .ar{position:absolute;top:3px;margin-left:-13px;font-size:22px;line-height:1;transition:left .5s;filter:drop-shadow(0 2px 2px #0003)}
.tkHat .ar.bk{animation:tkSalla .9s ease-in-out infinite}@keyframes tkSalla{50%{transform:translateY(-2px)}}
.tkK .gr{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:14px;font-size:11px}.tkK .gr div{background:#f5f6f7;border-radius:8px;padding:5px 7px}.tkK .gr b{display:block;font-size:12.5px;color:#16191d}
.tkK .gr .up b{color:#12804f}.tkK .gr .dn b{color:#c4121a}
.tkK .kp{display:flex;gap:3px;align-items:center;margin-top:8px;font-size:11px;color:#69717b}.tkK .kp i{width:18px;height:11px;border-radius:2px;background:#dfe3e7}.tkK .kp i.b{background:#e3141b}.tkK .kp i.d{background:#9aa4ad}
.tkK .lg{margin:8px 0 0;padding:0;list-style:none;font-size:11.5px;color:#333}.tkK .lg li{padding:2px 0}.tkK .lg li b{color:#69717b;font-weight:600;margin-right:6px;font-variant-numeric:tabular-nums}.tkK .lg li.u{color:#c4121a}
#tkChip{position:fixed;z-index:59;right:max(10px,env(safe-area-inset-right));bottom:calc(max(32px,calc(env(safe-area-inset-bottom) + 26px)) + 112px);background:#fff;border:0;border-radius:999px;padding:7px 12px;font:600 13px/1 inherit;box-shadow:0 4px 14px #0003;cursor:pointer}
body.testHiz #tkChip{bottom:calc(max(32px,calc(env(safe-area-inset-bottom) + 26px)) + 162px)}
@media (max-height:430px){#tkChip{bottom:calc(max(18px,calc(env(safe-area-inset-bottom) + 14px)) + 74px);padding:6px 10px;font-size:12px}body.testHiz #tkChip{bottom:calc(max(18px,calc(env(safe-area-inset-bottom) + 14px)) + 112px)}.tkK .gr{grid-template-columns:repeat(2,1fr)}}
#plK{position:fixed;inset:0;z-index:92;display:grid;place-items:center;background:#0007}
#plK .k{background:#fff;border-radius:18px;width:min(560px,94vw);max-height:92dvh;overflow:auto;padding:14px 16px;box-shadow:0 20px 60px #0005}
#plK h3{margin:0 0 2px;font-size:16px}#plK .alt{color:#69717b;font-size:12px;margin-bottom:8px}
#plK .zc{display:grid;grid-template-columns:auto 1fr;gap:3px 10px;font-size:12.5px;margin:8px 0}#plK .zc b{font-variant-numeric:tabular-nums}
#plK .hk{border-radius:10px;padding:8px 10px;font-size:12.5px;margin:8px 0}#plK .hk.ok{background:#e3f6ec;color:#0d6b41}#plK .hk.no{background:#ffe3e4;color:#a50e15}
#plK table{width:100%;font-size:12.5px;border-collapse:collapse}#plK td{padding:3px 0}#plK td+td{text-align:right;font-variant-numeric:tabular-nums}#plK tr.t td{border-top:1px solid #ddd;font-weight:700;padding-top:5px}
#plK .kr{font-size:11.5px;color:#69717b;margin:6px 0}#plK .bt{display:flex;gap:8px;margin-top:10px}#plK .bt button{flex:1;border:0;border-radius:12px;padding:12px;font:600 14px/1 inherit;cursor:pointer}
#plK .bt .ev{background:#e3141b;color:#fff}#plK .bt .ha{background:#eef1f3;color:#16191d}
#tmK{position:fixed;z-index:90;left:50%;bottom:max(14px,env(safe-area-inset-bottom));transform:translateX(-50%);width:min(520px,calc(100vw - 24px));background:#fff;border-radius:16px;box-shadow:0 14px 44px #0004;padding:12px 14px}
#tmK h4{margin:0 0 2px;font-size:13px;color:#2a6df4}#tmK p{margin:0 0 8px;font-size:13px;color:#222;line-height:1.4}
#tmK .s{display:grid;grid-template-columns:1fr 1fr;gap:8px}#tmK .s button{border:1px solid #ddd;background:#f7f7f8;border-radius:12px;padding:8px 10px;text-align:left;font:inherit;font-size:12px;cursor:pointer;color:#222}
#tmK .s button b{display:block;font-size:13px;margin-bottom:2px}#tmK small{color:#888;font-size:11px}`;
document.head.appendChild(css);

/* ---------- rotalar: duraklar (gerçek hatlara yakın) ---------- */
const GAR={ist:['Çerkezköy','Halkalı'],esk:['Halkalı','İzmit','Bilecik','Eskişehir'],ank:['Halkalı','İzmit','Eskişehir','Polatlı','Ankara'],
 siv:['Halkalı','Eskişehir','Ankara','Kayseri','Sivas'],erz:['Halkalı','Ankara','Sivas','Erzincan','Erzurum'],kon:['Halkalı','Eskişehir','Afyon','Konya'],
 ada:['Halkalı','Eskişehir','Konya','Ulukışla','Adana'],gaz:['Halkalı','Konya','Adana','Osmaniye','Gaziantep'],diy:['Halkalı','Ankara','Sivas','Malatya','Diyarbakır']};
const DENIZ={IT:['Çanakkale Boğazı','Ege','Mora','Adriyatik','Trieste'],DE:['Çanakkale Boğazı','Akdeniz','Cebelitarık','Biskay','Hamburg'],GB:['Çanakkale Boğazı','Akdeniz','Cebelitarık','Manş','Felixstowe'],
 RU:['İstanbul Boğazı','Karadeniz','Kerç açığı','Novorossiysk'],AE:['Çanakkale Boğazı','Akdeniz','Süveyş Kanalı','Kızıldeniz','Umman','Cebel Ali'],US:['Çanakkale Boğazı','Akdeniz','Cebelitarık','Atlantik','New York']};
function duraklar(x){if(x.mod==='gar')return['Tesis',...(GAR[x.k]||['Halkalı',x.n])];if(x.mod==='hava')return['Tesis','İST kargo','Uçuş',x.n+' havalimanı',x.n];return['Tesis','Tekirdağ Limanı',...(DENIZ[x.k]||['Açık deniz',x.n])]}
const sehirAd=x=>x.mod==='liman'?(x.n||'').split('·').pop().trim():x.n;
const varisG=x=>{const t=T();return x.gec&&(x.gecAc||t>=gecAn(x))?x.varis:(x.varis0||x.varis)};
const gecAn=x=>x.kalk+((x.varis0||x.varis)-x.kalk)*.45;
const gecD=x=>x.varis-(x.varis0||x.varis);

/* ---------- takip kartı ---------- */
function takipHTML(x){const t=T(),D=duraklar(x),v=varisG(x),gon=Math.min(x.gon||x.kalk-60,x.kalk-1),top=v-gon,pK=(x.kalk-gon)/top,p=Math.max(0,Math.min(1,(t-gon)/top));
 const yer=i=>i===0?0:i===1?pK:pK+(1-pK)*(i-1)/(D.length-2);
 const dHTML=D.map((d,i)=>`<div class="d ${p>=yer(i)?'g':''} ${i===1?'t':''} ${i===0?'ilk':i===D.length-1?'son':''}" style="left:${(yer(i)*100).toFixed(1)}%"><span>${d}</span></div>`).join('');
 let dur,ds='yol',yerS;
 if(t<x.kalk){dur=x.kalk-t<60?'Yükleniyor':'Terminalde';ds='bek';yerS=`${YER[x.mod]} · kalkışa ${CORE.sure(x.kalk-t)} (${CORE.saat(x.kalk)})`}
 else{let i=1;while(i<D.length-1&&p>=yer(i+1))i++;yerS=i>=D.length-1?`${D[D.length-1]}: boşaltılıyor`:`${D[i]} geçti → ${D[i+1]}`;dur='Yolda'}
 if(x.gec&&t>=gecAn(x)){ds='gec';dur='Gecikmede'}
 const kal=Math.max(0,v-t),U=CORE.AYAR.terminal;
 let para='';if(x.mod==='liman'){const kr=(S_().kur||{}).eur||CORE.AYAR.doviz.eur,tl=Math.round(x.eur*kr);para=`<div><span>Navlun+liman</span><b>₺${f(x.gider||0)}</b></div><div class="up"><span>Varışta</span><b>€${f(x.eur)} ≈ ₺${f(tl)}</b></div>`}
 else{const gel=x.adet*(x.fiyat||0);para=`<div><span>Ücret</span><b>₺${f(x.ucret||0)}</b></div><div class="${gel-(x.ucret||0)>=0?'up':'dn'}"><span>Gelir · kâr</span><b>₺${f(gel)} · ₺${f(gel-(x.ucret||0))}</b></div>`}
 const o=x.sip&&S_().siparisler.find(z=>z.id===x.sip);const yetis=o?(v<=o.son?`<div class="up"><span>Sipariş</span><b>yetişir</b></div>`:`<div class="dn"><span>Sipariş</span><b>geç kalır −%${Math.round(CORE.AYAR.gecIndirim*100)}</b></div>`):'';
 let kp='';if(x.mod==='gar'){const v=Math.ceil(x.adet/U.gar.kap);kp=`<div class="kp">Vagonların: ${Array.from({length:U.gar.vagonMax},(_,i)=>`<i class="${i<v?'b':''}"></i>`).join('')} ${x.adet} palet</div>`}
 else if(x.mod==='hava'){kp=`<div class="kp">Uçakta: ${Array.from({length:U.hava.kap},(_,i)=>`<i class="${i<x.adet?'b':''}" style="width:9px"></i>`).join('')} ${x.adet}/${U.hava.kap} palet</div>`}
 else{const n=(S_().term||[]).filter(z=>z.mod==='liman'&&z.kalk===x.kalk);kp=`<div class="kp">Gemide: ${Array.from({length:U.liman.gemiKont},(_,i)=>`<i class="${n[i]===x?'b':i<n.length?'d':''}"></i>`).join('')} konteyner yeri · bu konteyner ${x.adet} palet</div>`}
 const lg=seyir(x,D,yer,gon,top).slice(-4).reverse().map(l=>`<li class="${l.u?'u':''}"><b>${CORE.saat(l.t)}</b>${l.m}</li>`).join('');
 return`<div class="tkK" data-id="${x.id}"><div class="bs">${IK[x.mod]} ${AD[x.mod]} → ${sehirAd(x)} <span style="font-weight:500;color:#69717b">${x.adet} palet ${urunAd(x)}</span><em class="${ds}">${dur}</em></div>
  <div class="tkHat"><div class="cz"><i style="width:${(p*100).toFixed(1)}%"></i></div>${dHTML}<div class="ar ${t>=x.kalk&&p<1?'bk':''}" style="left:${(p*100).toFixed(1)}%">${IK[x.mod]}</div></div>
  <div style="font-size:12px;color:#333;margin-top:14px">📍 ${yerS}</div>
  <div class="gr"><div><span>Varış</span><b>${CORE.sure(kal)} sonra</b></div><div><span>Saat</span><b>Gün ${Math.floor(v/1440)+1} · ${CORE.saat(v)}</b></div>${para}${yetis}</div>${kp}<ul class="lg">${lg}</ul></div>`}
const urunAd=x=>{const u=x.urun||'kereste',L=CORE.AYAR.terminal.liman.urun[u];return(L?L.ad:u).toLocaleLowerCase('tr')};
function seyir(x,D,yer,gon,top){const t=T(),L=[{t:x.gon||gon,m:`Sevkiyat planlandı: ${x.adet} palet kamyonla terminale yola çıktı`}];
 if(t>=x.kalk-60&&x.kalk-60>(x.gon||gon))L.push({t:x.kalk-60,m:x.mod==='liman'?'Konteyner vince alındı, gemiye yükleniyor':x.mod==='hava'?'X-ray ve paletleme tamam, uçağa yükleniyor':'Vagona yükleniyor'});
 if(t>=x.kalk)L.push({t:x.kalk,m:x.mod==='liman'?'Gemi limandan ayrıldı':x.mod==='hava'?'Uçak kalktı':'Tren kalktı'});
 for(let i=2;i<D.length-1;i++){const ti=gon+yer(i)*top;if(t>=ti)L.push({t:ti,m:(x.mod==='hava'&&D[i]==='Uçuş')?'Seyir irtifasında':`${D[i]} geçildi`})}
 if(x.gec&&t>=gecAn(x)){const g=gecD(x);L.push({t:gecAn(x),u:1,m:`⚠ ${x.mod==='liman'?'Liman yoğunluğu: gemi':'Hat arızası: tren'} ${CORE.sure(g)} gecikecek`})}
 for(const l of (x.log||[]))L.push(l);return L.sort((a,b)=>a.t-b.t)}

/* ---------- kalkış panosu ---------- */
function panoHTML(){const S=S_(),t=T(),A=CORE.AYAR.terminal,R=[];const ac=m=>(S.donem||0)>=A[m].donem;
 const dol=(m,k)=>(S.term||[]).filter(x=>x.mod===m&&x.kalk===k).reduce((a,x)=>a+x.adet,0);
 if(ac('gar')){let k=CORE.garKalk(t);for(let i=0;i<2;i++){const c=A.gar.kap*A.gar.vagonMax,d=dol('gar',k);R.push({k,ik:'🚆',ne:'Yük treni · Halkalı → Anadolu',d,c,b:`${d}/${c} palet`});k=CORE.garKalk(k)}}
 if(ac('hava')){let k=CORE.havaKalk(t);for(let i=0;i<2;i++){const c=A.hava.kap,d=dol('hava',k);R.push({k,ik:'✈️',ne:'Kargo uçuşu · İST',d,c,b:`${d}/${c} palet`});k=CORE.havaKalk(k)}}
 if(ac('liman')){const k=CORE.limanKalk(t),c=A.liman.gemiKont,d=(S.term||[]).filter(x=>x.mod==='liman'&&x.kalk===k).length;R.push({k,ik:'🚢',ne:'Konteyner gemisi · Tekirdağ',d,c,b:`${d}/${c} konteyner`})}
 if(!R.length)return'';R.sort((a,b)=>a.k-b.k);
 const dur=r=>{const k=r.k-t;if(r.d>=r.c)return'<span class="uy">DOLU</span>';if(k<30)return'<span class="uy blink">KAPI KAPANIYOR</span>';if(k<120)return'<span class="ok">YÜKLENİYOR</span>';return'<span>ZAMANINDA</span>'};
 return`<div class="tkPano"><h3>KALKIŞLAR · DEPARTURES</h3><table><tr><th>SAAT</th><th></th><th>SEFER</th><th>DOLULUK</th><th>KALAN</th><th>DURUM</th></tr>${R.map(r=>`<tr><td>${CORE.saat(r.k)}${Math.floor(r.k/1440)!==Math.floor(t/1440)?` <small style="color:#8a939d">+${Math.floor(r.k/1440)-Math.floor(t/1440)}g</small>`:''}</td><td>${r.ik}</td><td>${r.ne}</td><td><span class="dl"><i style="width:${Math.round(r.d/r.c*100)}%"></i></span>${r.b}</td><td>${CORE.sure(r.k-t)}</td><td>${dur(r)}</td></tr>`).join('')}</table></div>`}

/* ---------- Terminal ekranı: eski ekranın üstüne pano ve takip ---------- */
const eskiHTML=CORE.termHTML;
function takipler(){const L=(S_().term||[]).slice().sort((a,b)=>varisG(a)-varisG(b));return L.length?`<div class="tile tkW"><h3>Yoldaki sevkiyatlar · canlı takip</h3>${L.map(takipHTML).join('')}</div>`:''}
CORE.termHTML=function(){let h=eskiHTML.apply(this,arguments);const i=h.indexOf('<div class="tile"><h3>Gar · tren</h3>');if(i>0)h=h.slice(i);
 return`<div id="tkPanoW" class="tkW">${panoHTML()}</div><div id="tkTakipW" class="tkW">${takipler()}</div>`+h};
setInterval(()=>{if(!CORE.hazir)return;const a=document.getElementById('tkTakipW'),b=document.getElementById('tkPanoW');if(a&&a.isConnected){const h=takipler();if(a._h!==h){a.innerHTML=h;a._h=h}}if(b&&b.isConnected){const h=panoHTML();if(b._h!==h){b.innerHTML=h;b._h=h}}chip()},500);

/* ---------- haritada küçük gösterge ---------- */
function chip(){const S=S_(),L=S.term||[];let c=document.getElementById('tkChip');if(!L.length){if(c)c.hidden=true;return}
 if(!c){c=document.createElement('button');c.id='tkChip';c.onclick=()=>goScr('terminal');document.body.appendChild(c)}
 const n=m=>L.filter(x=>x.mod===m).length,h=['gar','hava','liman'].filter(n).map(m=>`${IK[m]} ${n(m)}`).join(' · ');const sc=document.getElementById('scr');c.hidden=!!(sc&&!sc.hidden);if(c.textContent!==h)c.textContent=h}

/* ---------- gönderme: önce sevkiyat planı ---------- */
document.addEventListener('click',e=>{const b=e.target.closest('#scrB [data-t]');if(!b||b.disabled)return;e.stopPropagation();e.preventDefault();const[m,a,u]=b.dataset.t.split(':');planGoster(m,a,u)},true);
function planGoster(m,a,u){const S=S_(),t=T(),A=CORE.AYAR.terminal;let ic='',bas='',alt='';
 if(m==='liman'){const tk=CORE.limanTeklif(a,u);if(!tk)return;const kr=(S.kur||{}).eur||CORE.AYAR.doviz.eur,L=A.liman;
  bas=`🚢 Konteyner planı · ${tk.u.n}`;alt=`${tk.kont} palet ${tk.ad.toLocaleLowerCase('tr')} · 40'lık konteyner · ${(DENIZ[a]||[]).join(' → ')}`;
  ic=`<div class="zc"><span>Şimdi</span><b>Kamyonla Tekirdağ Limanı'na</b><span>Gemi kalkışı</span><b>Gün ${Math.floor(tk.kalk/1440)+1} · ${CORE.saat(tk.kalk)} · ${CORE.sure(tk.kalk-t)} sonra</b><span>Varış</span><b>~${tk.u.gun} gün deniz · ${CORE.sure(tk.varis-t)} sonra</b></div>
  <table>${(()=>{const dp=CORE.dolarPlan(tk.u.usd,0);return dp.kul?`<tr><td>Navlun: $${f(dp.kul)} dolar hesabından${dp.tl?' + kalanı ₺':''}</td><td>−₺${f(dp.tl)} · −$${f(dp.kul)}</td></tr>`:`<tr><td>Navlun ($${f(tk.u.usd)} × kur)</td><td>−₺${f(tk.nav)}</td></tr>`})()}<tr><td>Liman (THC) ve beyanname</td><td>−₺${f(L.thc+L.beyan)}</td></tr><tr><td>Varışta ödeme (€${f(tk.eur)}, bugünkü kurla)</td><td>+₺${f(tk.eur*kr)}</td></tr><tr class="t"><td>Tahmini kâr (kur değişir)</td><td>₺${f(tk.eur*kr-tk.gider)}</td></tr></table>
  <p class="kr">Gemide ${tk.bos}/${L.gemiKont} konteyner yeri boş · bu hafta ${tk.u.n.split(' ·')[0]}'ya ${tk.kota}/${tk.u.kota} konteyner${tk.doy<1?` (doyma: fiyat −%${Math.round((1-tk.doy)*100)})`:''}${tk.u.vergi?` · gümrük vergisi %${tk.u.vergi*100}`:''} · %${L.gecikme*100} ihtimalle gemi 3 gün gecikir · yolda fırtına ya da gümrük kararı çıkabilir.</p>`}
 else{const o=S.siparisler.find(x=>String(x.id)===String(a)),tk=o&&CORE.termTeklif(m,o.id);if(!tk)return;const gel=tk.adet*o.fiyat,yet=tk.varis<=o.son,kes=Math.round(gel*CORE.AYAR.gecIndirim);
  bas=`${IK[m]} ${m==='gar'?'Tren':'Uçak'} planı · ${o.n}`;alt=`${tk.adet} palet ${urunAd(o)} · ${duraklar({mod:m,k:o.k,n:o.n}).join(' → ')}`;
  const ti=CORE.sehirListe().find(c=>c.k===o.k),tir=ti?CORE.teklif(o.k,ti.km,false):null;
  const tirS=tir&&tir.a?`Tırla: ${tir.a.ad} boşta, ${tir.adet} palet, varış ~${CORE.sure(tir.dur+tir.adet*CORE.AYAR.yuklemePalet)}, mazot ₺${f(tir.mazot)}`:'Tırla: boşta araç yok';
  ic=`<div class="zc"><span>Şimdi</span><b>Kamyonla terminale: ${YER[m]}</b><span>Kalkış</span><b>Gün ${Math.floor(tk.kalk/1440)+1} · ${CORE.saat(tk.kalk)} · ${CORE.sure(tk.kalk-t)} sonra</b><span>Varış</span><b>${CORE.sure(tk.varis-t)} sonra</b><span>Sipariş süresi</span><b>${CORE.sure(Math.max(0,o.son-t))} sonra doluyor</b></div>
  <div class="hk ${yet?'ok':'no'}">${yet?`✓ Yetişir: süre dolmadan ${CORE.sure(o.son-tk.varis)} önce varır.`:`✗ Geç kalır: süreden ${CORE.sure(tk.varis-o.son)} sonra varır, müşteri ₺${f(kes)} keser, itibar düşer.`}</div>
  <table><tr><td>${m==='gar'?`${tk.vagon} vagon · palet-km ₺${String(A.gar.paletKm).replace('.',',')} × ${tk.km} km + aktarma`:`${tk.adet} palet × ₺${f(A.hava.palet)} + ₺${f(A.hava.sabit)}`}</td><td>−₺${f(tk.ucret)}</td></tr><tr><td>Gelir (${tk.adet} × ₺${f(o.fiyat)})</td><td>+₺${f(yet?gel:gel-kes)}</td></tr><tr class="t"><td>Kâr</td><td>₺${f((yet?gel:gel-kes)-tk.ucret)}</td></tr></table>
  <p class="kr">${m==='gar'?`Trende ${tk.yer} palet yer var · %${A.gar.gecikme*100} ihtimalle bir gün gecikir · `:`Uçakta ${tk.yer} palet yer var · `}yolda karar çıkabilir · ${tirS}</p>`}
 const d=document.createElement('div');d.id='plK';d.innerHTML=`<div class="k"><h3>${bas}</h3><div class="alt">${alt}</div>${ic}<div class="bt"><button class="ha">Vazgeç</button><button class="ev">Gönder</button></div></div>`;document.body.appendChild(d);
 d.onclick=e=>{if(e.target===d||e.target.closest('.ha')){d.remove();return}if(e.target.closest('.ev')){d.remove();if(CORE.termGonder(m,a,u)){window.oyunSes&&oyunSes(m==='liman'?'siparis':'korna');goScr('terminal')}}}}

/* ---------- yolda kararlar (tren, uçak, gemi) ---------- */
const TK={gar:[
  x=>({t:'Hat bakımı',s:`Tren ${sonDurak(x)} sonrasında hat bakımına girdi.`,o:[{b:'Treni bekle',d:360},{b:'Yükü kamyona aktar',d:90,tl:Math.round(x.adet*150+4000)}]}),
  x=>({t:'Vagon arızası',s:'Vagonun freni ısındı, yük başka vagona alınacak.',o:[{b:'Demiryolu aktarsın',d:180},{b:'Hızlı aktarma ekibi',d:40,tl:3500}]})],
 hava:[
  x=>({t:'X-ray kontrolü',s:'Kargo kontrolünde paletlerden biri ayrıldı, uçak bekleyemiyor.',o:[{b:'Sonraki uçağa kalsın',d:180},{b:'Ekspres kontrol öde',d:0,tl:4000}]}),
  x=>({t:'Varışta sis',s:`${x.n} havalimanında sis var, iniş gecikebilir.`,o:[{b:'Havada beklesin',d:120},{b:'Yakın havalimanına in, kamyonla getir',d:60,tl:6000}]})],
 liman:[
  x=>({t:'Fırtına uyarısı',s:`${sonDurak(x)} açıklarında fırtına bekleniyor.`,o:[{b:'Limanda bekle',d:1440},{b:'Rotayı değiştir',d:360,tl:Math.round(((S_().kur||{}).usd||CORE.AYAR.doviz.usd)*450/100)*100,ne:'yakıt ek ücreti'}]}),
  x=>({t:'Gümrükte belge',s:`${sehirAd(x)} gümrüğü ek belge istedi.`,o:[{b:'Normal işlem',d:2880},{b:'Ekspres gümrük müşaviri',d:0,tl:15000}]})]};
function sonDurak(x){const D=duraklar(x),t=T(),p=(t-x.kalk)/((x.varis0||x.varis)-x.kalk);return D[Math.max(2,Math.min(D.length-2,1+Math.floor(p*(D.length-2))))]}
let TMK=null;
function tmYaz(o){const p=[];p.push(o.d>0?'+'+CORE.sure(o.d):'süre aynı');if(o.tl)p.push(`₺${f(o.tl)}${o.ne?' '+o.ne:''}`);return p.join(' · ')}
function tmKontrol(){if(!CORE.hazir)return;const S=S_(),t=T(),L=S.term||[];
 const bek=L.find(x=>x.karar&&x.karar.sec===undefined);
 if(bek){if(t>=bek.karar.son)tmVer(bek,0,true);else if(!TMK||TMK.x!==bek)tmGoster(bek);return}
 if(TMK){TMK.el.remove();TMK=null}
 if(document.getElementById('yolK')||t-(S.yolKararT||-999)<60)return;
 for(const x of L){if(x.kd||t<x.kalk)continue;const p=(t-x.kalk)/((x.varis0||x.varis)-x.kalk);if(p<.25||p>.6)continue;x.kd=1;if(Math.random()>=.4)continue;
  const F=TK[x.mod],o=F[Math.floor(Math.random()*F.length)](x);x.karar={at:t,son:t+60,o};S.yolKararT=t;CORE.kaydet();window.oyunAtlaBitir&&oyunAtlaBitir(`${AD[x.mod].toLowerCase()} yolunda karar gerekiyor`);window.oyunSes&&oyunSes('telsiz');tmGoster(x);return}}
function tmGoster(x){if(TMK)TMK.el.remove();const K=x.karar,d=document.createElement('div');d.id='tmK';d.setAttribute('role','dialog');
 d.innerHTML=`<h4>${IK[x.mod]} ${AD[x.mod]} → ${sehirAd(x)} · ${K.o.t}</h4><p>${K.o.s}</p><div class="s">${K.o.o.map((o,i)=>`<button data-i="${i}"><b>${o.b}</b>${tmYaz(o)}</button>`).join('')}</div><small>Cevap vermezsen ${CORE.sure(Math.max(0,K.son-T()))} sonra “${K.o.o[0].b}” seçilir.</small>`;
 document.body.appendChild(d);d.onclick=e=>{const b=e.target.closest('[data-i]');if(b)tmVer(x,+b.dataset.i)};TMK={el:d,x}}
function tmVer(x,i,oto){const K=x.karar,o=K.o.o[i];K.sec=i;if(o.tl)CORE.yolOde(o.tl,`${AD[x.mod]} → ${sehirAd(x)}: ${o.b.toLowerCase()}`);
 if(o.d){x.varis+=o.d;if(x.varis0)x.varis0+=o.d}x.log=[...(x.log||[]),{t:T(),u:o.d>=360?1:0,m:`${K.o.t}: ${o.b.toLowerCase()}${o.d?` (+${CORE.sure(o.d)})`:''}${o.tl?` · ₺${f(o.tl)}`:''}${oto?' · cevap gelmedi':''}`}];
 toast(`${oto?'Cevap gelmedi: ':''}${K.o.t} · ${o.b}`);if(TMK){TMK.el.remove();TMK=null}CORE.kaydet()}

/* ---------- kalkış ve varış haberleri ---------- */
setInterval(()=>{if(!CORE.hazir)return;const t=T();for(const x of (S_().term||[])){if(t>=x.kalk&&!x.kalktiH){x.kalktiH=1;if(t-x.kalk<120){window.oyunSes&&oyunSes(x.mod==='liman'?'motor':'korna');toast(`${IK[x.mod]} ${AD[x.mod]} kalktı → ${sehirAd(x)} · varış ${CORE.sure(varisG(x)-t)} sonra`)}}}
 tmKontrol()},300);
CORE.dinle((e,x)=>{if(e!=='termVaris'||!x)return;window.oyunAtlaBitir&&oyunAtlaBitir(`${AD[x.mod].toLowerCase()} vardı`);window.oyunSes&&oyunSes('teslim');
 if(x.mod==='liman'){window.oyunUcur&&oyunUcur(x.eur,`€${f(x.eur)} döviz`);notify({t:`🚢 Konteyner vardı: ${sehirAd(x)}`,s:`${x.adet} palet ${urunAd(x)} · €${f(x.eur)} döviz hesabına geçti${x.gec?' · gemi gecikmişti':''}`,go:()=>goScr('banka')})}
 else notify({t:`${IK[x.mod]} ${AD[x.mod]} vardı: ${x.n}`,s:`${x.adet} palet ${urunAd(x)} teslim edildi${x.gec?' · tren gecikmişti':''}`,go:()=>goScr('terminal')})});
})();
