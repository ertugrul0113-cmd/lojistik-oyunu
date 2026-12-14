# v0.5: nakliye firmaları (kiralama, iade, taşımayı firmaya verme), gerçek tır satın alma
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# Filo ekranı: deneme kartları (sahte tank, dönem düğmeleri) yerine gerçek içerik
R("filo:['Filo','Araçlar ve seferler',()=>CORE.filoHTML()+\n  tankTile()+filoBuy()],","filo:['Filo','Araçlar ve firmalar',()=>CORE.filoHTML()],")
R("if(b.dataset.f){const f=b.dataset.f;if(f==='era')",
  "if(b.dataset.f){const f=b.dataset.f;if(f.startsWith('kir:')){if(CORE.kirala(f.slice(4)))syncTrips()}else if(f.startsWith('iade:')){CORE.iade(+f.slice(5))}else if(f.startsWith('tir:')){CORE.tirAl(f.slice(4))}else if(f==='era')")
# boş araç sayısı ve haritadaki firma tırı (gri)
R("const bos=S.araclar.length-S.yolda.filter(y=>t>=y.t0).length;","const bos=S.araclar.length-S.yolda.filter(y=>y.arac&&t>=y.t0).length;")
R("v=addTruck('us',r.seq,{loop:false,oneway:true,sp:0});","v=addTruck(y.firma?'a':'us',r.seq,{loop:false,oneway:true,sp:0});")
# şehir kartı: taşımayı firmaya ver
R("`${gonderBtn(km)}<button class=\"go sec\" data-a=\"zoom\">","`${gonderBtn(km)}${firmaBtn(c,km)}<button class=\"go sec\" data-a=\"zoom\">")
R("function tekHTML(c,km){","""function firmaBtn(c,km){if(!CORE.hazir)return'';const L=CORE.AYAR.firmalar.filter(F=>CORE.firmaAcik(F.id));if(!L.length)return'';
 return`<details class="fv"><summary>Taşımayı firmaya ver</summary>${L.map(F=>{const tk=CORE.firmaTeklif(c.k,km,F.id),ne=tk.mesgul?'aracı başka işte':tk.adet<1?'depoda mal yok':CORE.S().kasa<tk.ucret?'kasa yetmiyor':'';
  return`<button class="go sec" data-a="fver:${F.id}" ${ne?'disabled':''}><b>${F.ad}</b> · ${tk.adet} palet · −₺${fmt(tk.ucret)}<small>${ne||`kâr ₺${fmt(tk.gelir-tk.ucret)} · %${Math.round(F.guven*100)} zamanında`}</small></button>`}).join('')}<p class="hint">Ücret peşin. Firma aracı yükü rampadan alır; geç kalırsa siparişte müşteri %${Math.round(CORE.AYAR.gecIndirim*100)} keser.</p></details>`}
function tekHTML(c,km){""")
R(" if(a==='tesis'){goScr('tesis')}"," if(a&&a.startsWith('fver:')&&sel){const r=route(HOME.k,sel.k);const km=Math.round(r.L*11.1*1.22);if(CORE.firmaGonder(sel.k,sel.n,km,a.slice(5))){syncTrips();showCity(sel)}}\n if(a==='tesis'){goScr('tesis')}")
# sefer kartı: firma taşıması
R("<dt>Mazot</dt><dd class=\"dn\">−₺${fmt(y.mazot)} (ödendi)</dd>","<dt>${y.firma?'Nakliye ücreti':'Mazot'}</dt><dd class=\"dn\">−₺${fmt(y.mazot)} (ödendi)</dd>")
R("<small>${a.firma?a.firma+' · kiralık, şoförlü':'Kendi aracımız'}</small>","<small>${a.firmaIs?'Taşımayı firmaya verdik':a.firma?a.firma+' · kiralık, şoförlü':'Kendi aracımız'}</small>")
R("</style></head><body>","""#card .fv{margin-top:10px;border:1px solid var(--ln);border-radius:10px;padding:6px 10px}#card .fv summary{cursor:pointer;font-size:13px;font-weight:500}
#card .fv .go{display:block;text-align:start;padding:6px 10px;line-height:1.25}#card .fv .go small{display:block;font-size:11px;opacity:.75;font-weight:400}#card .fv .go b{font-weight:600}
.tile .goal{list-style:none;margin:6px 0 0;padding:0;font-size:12px}.tile .goal li{margin:2px 0}.tile .goal .ok{color:#0f8a4f}
</style></head><body>""")
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok5')
