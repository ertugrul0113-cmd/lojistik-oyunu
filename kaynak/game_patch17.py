# v1.7 madde 17: ürün görselleri. Her yük türü için oyunun renklerinde küçük SVG çizim (kereste paleti, tomruk,
# mobilya, kâğıt, tekstil, ambalaj, seramik, gıda). Sipariş kartı, dönüş yükü, Yönetim'deki siparişler ve ilanlar,
# market ve filo "Taşır" satırı kullanır; tesis kartları parent.CORE.urunSvg ile çağırır.
# Oyunu kolaylaştırmaz: yalnızca görsel, sayı değiştirmez.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

SVG=r"""// --- v1.7 ürün görselleri: 48x48 eş ölçekli düz çizimler ---
const URUN_CIZ={
 kereste:`<path d="M4 38h36l4-4H8z" fill="#6b4320"/><rect x="4" y="38" width="36" height="5" fill="#8a5a2b"/><rect x="7" y="39" width="4" height="4" fill="#5a3818"/><rect x="20" y="39" width="4" height="4" fill="#5a3818"/><rect x="33" y="39" width="4" height="4" fill="#5a3818"/><path d="M40 38v5l4-4v-5z" fill="#6b4320"/>
  <path d="M6 14l8-6h30l-8 6z" fill="#f2cf98"/><path d="M36 14l8-6v24l-8 6z" fill="#c98e4c"/><rect x="6" y="14" width="30" height="24" fill="#e2b170"/>
  <g fill="#c48a48">${[0,1,2,3,4].map(r=>[0,1,2,3,4].map(c=>`<rect x="${7.2+c*5.8}" y="${15+r*4.6}" width="5" height="3.8" rx=".6"/>`).join('')).join('')}</g>
  <g fill="none" stroke="#a8702f" stroke-width=".6">${[0,1,2,3,4].map(r=>[0,1,2,3,4].map(c=>`<circle cx="${9.7+c*5.8}" cy="${16.9+r*4.6}" r="1"/>`).join('')).join('')}</g>
  <rect x="19" y="14" width="2.6" height="24" fill="#e3141b"/><path d="M19 14l8-6h2.6l-8 6z" fill="#ff5a5f"/>`,
 tomruk:`${[[6,30],[20,30],[34,30],[13,18],[27,18],[20,6]].map(([x,y])=>`<rect x="${x+2}" y="${y}" width="12" height="11" fill="#7a4e2a"/><rect x="${x+2}" y="${y+1}" width="12" height="2" fill="#94643a"/>`).join('')}
  ${[[6,30],[20,30],[34,30],[13,18],[27,18],[20,6]].map(([x,y])=>`<circle cx="${x+2}" cy="${y+5.5}" r="5.5" fill="#e8bd80" stroke="#6b4320" stroke-width="1.2"/><circle cx="${x+2}" cy="${y+5.5}" r="3" fill="none" stroke="#c48a48" stroke-width=".8"/><circle cx="${x+2}" cy="${y+5.5}" r="1" fill="#a8702f"/>`).join('')}`,
 mobilya:`<path d="M10 26V14l6-4h20v12" fill="#4a7fc8"/><path d="M10 14l6-4h20l-6 4z" fill="#6f9fe0"/><rect x="10" y="14" width="20" height="12" rx="2" fill="#2f5fa3"/>
  <path d="M8 26l6-4h22l-6 4z" fill="#5b8fd6"/><rect x="8" y="26" width="22" height="9" rx="2" fill="#4a7fc8"/><path d="M30 26l6-4v9l-6 4z" fill="#2c5591"/>
  <rect x="5" y="20" width="6" height="15" rx="2" fill="#2c5591"/><rect x="28" y="20" width="6" height="15" rx="2" fill="#2c5591"/>
  <rect x="7" y="35" width="2.4" height="5" fill="#5a3818"/><rect x="29" y="35" width="2.4" height="5" fill="#5a3818"/><rect x="34" y="31" width="2" height="5" fill="#5a3818"/>`,
 'kâğıt':`<rect x="10" y="12" width="26" height="24" fill="#eef1f4"/><rect x="10" y="12" width="26" height="24" fill="url(#ugk)"/><ellipse cx="36" cy="24" rx="6" ry="12" fill="#dfe4ea"/>
  <ellipse cx="10" cy="24" rx="6" ry="12" fill="#fbfcfd" stroke="#c5ccd4" stroke-width=".8"/><ellipse cx="10" cy="24" rx="4.2" ry="8.4" fill="none" stroke="#d8dde3" stroke-width=".6"/><ellipse cx="10" cy="24" rx="2.2" ry="4.4" fill="#a8702f"/><ellipse cx="10" cy="24" rx="1.2" ry="2.4" fill="#5a3818"/>
  <path d="M12 36h24l4 4H16z" fill="#00000014"/>`,
 tekstil:`${[['#e3141b','#ff5a5f',8],['#2f8f6b','#4fc192',19],['#f0a020','#ffc65a',30]].map(([c,a,x])=>`<rect x="${x}" y="12" width="10" height="28" fill="${c}"/><rect x="${x+6}" y="12" width="2" height="28" fill="#00000022"/><ellipse cx="${x+5}" cy="12" rx="5" ry="2.6" fill="${a}"/><ellipse cx="${x+5}" cy="12" rx="1.6" ry=".9" fill="#5a3818"/><ellipse cx="${x+5}" cy="40" rx="5" ry="2.6" fill="${c}"/>`).join('')}
  <path d="M6 40h36" stroke="#00000020" stroke-width="2"/>`,
 ambalaj:`<path d="M6 16l14-7 22 6-14 7z" fill="#e0b47a"/><path d="M6 16l22 6v20L6 36z" fill="#c9965a"/><path d="M28 22l14-7v20l-14 7z" fill="#b07f45"/>
  <path d="M15 11.5l22 6v4l-22-6z" fill="#f2d4a8" opacity=".85"/><path d="M17 19l3 .8v6l-3-.8z" fill="#8a5a2b" opacity=".7"/>
  <path d="M10 33v-5m-1.6 1.6L10 28l1.6 1.6M14 34v-5m-1.6 1.6L14 29l1.6 1.6" stroke="#8a5a2b" stroke-width="1" fill="none" stroke-linecap="round"/>`,
 seramik:`${[0,1,2,3].map(i=>`<g transform="translate(${i%2?2:0} ${30-i*6})"><path d="M6 6l16-6 20 6-16 6z" fill="${i%2?'#e9ecef':'#d86f45'}"/><path d="M6 6l20 6v3L6 9z" fill="${i%2?'#c9ced4':'#b4532d'}"/><path d="M26 12l16-6v3l-16 6z" fill="${i%2?'#aeb5bd':'#97411f'}"/>${i===3?'<path d="M14 3l8 3-6 2.2-8-3zM24 7l8 3" stroke="#ffffff88" stroke-width=".8" fill="none"/>':''}</g>`).join('')}`,
 'gıda':`<path d="M6 20l6-5h28l-6 5z" fill="#d9a066"/><rect x="6" y="20" width="28" height="18" fill="#c48a48"/><path d="M34 20l6-5v18l-6 5z" fill="#a8702f"/>
  <rect x="6" y="26" width="28" height="2" fill="#a8702f"/><rect x="6" y="32" width="28" height="2" fill="#a8702f"/>
  <circle cx="13" cy="17" r="4" fill="#e3141b"/><circle cx="20" cy="16" r="4" fill="#f0a020"/><circle cx="27" cy="17" r="4" fill="#4fae3a"/><path d="M13 13l1-2M20 12l1-2" stroke="#2f6b20" stroke-width="1"/>
  <circle cx="38" cy="10" r="7" fill="#1f7ae0"/><path d="M38 5v10M33.7 7.5l8.6 5M33.7 12.5l8.6-5" stroke="#fff" stroke-width="1.4" stroke-linecap="round"/>`
};
function urunSvg(tur,px){const k=URUN_CIZ[tur]?tur:'ambalaj';return`<svg class="urunG" width="${px||40}" height="${px||40}" viewBox="0 0 48 48" aria-hidden="true">${k==='kâğıt'?'<defs><linearGradient id="ugk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#9aa4ae" stop-opacity=".35"/></linearGradient></defs>':''}${URUN_CIZ[k]}</svg>`}
const urunCip=L=>L.map(m=>`<span class="urunC">${urunSvg(m,18)}${m}</span>`).join('');
window.urunSvg=urunSvg;window.urunCip=urunCip;try{CORE.urunSvg=urunSvg}catch(e){}
function ordHTML(c){"""
R("function ordHTML(c){", SVG)
# sipariş kartı: kereste paleti görseli solda
R("return o?`<div class=\"ord\"><b>${o.buyuk?'Büyük sipariş':'Sipariş'}",
  "return o?`<div class=\"ord urunK\">${urunSvg('kereste',44)}<div><b>${o.buyuk?'Büyük sipariş':'Sipariş'}")
R("<span>${ordSpan(o)}</span></div>`:'<p class=\"hint\">", "<span>${ordSpan(o)}</span></div></div>`:'<p class=\"hint\">")
# dönüş yükü
R("return`<dt>Dönüş yükü</dt><dd>${dt.o.fab} · ${dt.o.adet} palet<small",
  "return`<dt>Dönüş yükü</dt><dd><span class=\"urunC\">${urunSvg(dt.o.tur,22)}${dt.o.fab} · ${dt.o.adet} palet</span><small")
# Yönetim: siparişler ve ilanlar
R("return`<dt>${o.n}${o.buyuk?' · büyük':''}</dt>", "return`<dt><span class=\"urunC\">${urunSvg('kereste',18)}${o.n}${o.buyuk?' · büyük':''}</span></dt>")
R("map(o=>`<dt>${o.fab}</dt><dd>${o.adet} palet · ${sure(o.son-T())}</dd>`)", "map(o=>`<dt><span class=\"urunC\">${urunSvg(o.tur,18)}${o.fab}</span></dt><dd>${o.adet} palet · ${sure(o.son-T())}</dd>`)")
# market ve filo: taşıdığı yükler görselli
R("<dt>Taşır</dt><dd>${o.d.mal.join(', ')}</dd>", "<dt>Taşır</dt><dd class=\"urunL\">${urunCip(o.d.mal)}</dd>")
R("<dt>Taşır</dt><dd>${aracOz(a).d.mal.join(', ')}</dd>", "<dt>Taşır</dt><dd class=\"urunL\">${urunCip(aracOz(a).d.mal)}</dd>")
R("</style></head><body>", r"""/* v1.7 ürün görselleri */
.urunG{flex:none;display:inline-block;vertical-align:middle}
.ord.urunK{display:flex;gap:9px;align-items:center}.ord.urunK>div{min-width:0;flex:1}
.urunC{display:inline-flex;align-items:center;gap:4px;vertical-align:middle}
dd.urunL{display:flex;flex-wrap:wrap;gap:2px 8px;justify-content:flex-end}
dd.urunL .urunC{white-space:nowrap}
@media (max-height:430px){.ord.urunK .urunG{width:34px;height:34px}}
</style></head><body>""")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch17 tamam')
