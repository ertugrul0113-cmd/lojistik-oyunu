# v2.1 denge ayarları, rakip özeti ve limandan bütün ürünlerin ihracatı.
# DENGE: rakibin kendi şehri (Akın: Bursa, Boğaz: İstanbul) ilk dönemde şube bonusu vermez; bonus rakip Bölge firması
#  olunca ya da yeni açtığı şubelerde başlar (Bursa'da erken oyunda rakip teklifi ~%45'ten ~%32'ye iner).
#  Gar biraz pahalandı: palet-km ₺0,75 → ₺0,90 (araç gerektirmediği için tırdan fazla ucuzdu).
# RAKİP ÖZETİ: üst çubukta "Rakipler" düğmesi; açılan kartta rakiplerin dönemi, büyümesi, şubeleri, açılacak şubeler,
#  fiyat savaşı ve siparişlerimize verdikleri teklifler (kaç dakika içinde sefere başlamak gerektiği). Haritada ve tesiste görünür.
# İHRACAT: limandan kereste, sunta ve mobilya konteyneri gönderilir. Ürünü oyuncu seçer. Her ürünün konteyner kapasitesi
#  ve fiyat oranı AYAR.terminal.liman.urun'da; ülkelerin ürüne göre talep farkı AYAR.terminal.liman.talep'te.
#  Yeni bir ürün (gıda, tekstil...) eklenince sadece bu iki listeye bir satır eklemek yeter (stok(o) o ürünü tanıdığı sürece).
#  Mobilya hacimli: konteynere 12 palet sığar ama fiyatı keresteden 2,6 kat. Kota ülke başına haftalık, ürünler kotayı paylaşır.
# Zor oyun: ihracat yeni gelir yolu ama kotalı, navlun peşin, ödeme € (kur riski), mobilya ve sunta yurt içi siparişlerle aynı
#  stoktan gider. Rakip kartı sadece bilgi verir, kolaylaştırmaz. Bursa ayarı erken oyunu biraz kolaylaştırır (oyuncuya söylendi).
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# --- denge ---
R("paletKm:.75,", "paletKm:.9,")
R(" function rakipSec(k){", " const subeEtkin=(id,R_,k)=>R_.sube.includes(k)&&(k!==AYAR.rakipBuyu.ev[id]||R_.donem>=1);\n function rakipSec(k){")
R("if(R_.sube.includes(k))p+=B.sube;", "if(subeEtkin(r.id,R_,k))p+=B.sube;")
R("sb=x.R_.sube.includes(c.k)", "sb=subeEtkin(r.id,x.R_,c.k)")

# --- liman: ürün seçimi ---
R("    {k:'AE',n:'BAE · Cebel Ali',gun:14,usd:1500,prim:.48,vergi:.05,kota:1},{k:'US',n:'ABD · New York',gun:21,usd:2600,prim:.6,vergi:.1,kota:1}]}},",
  """    {k:'AE',n:'BAE · Cebel Ali',gun:14,usd:1500,prim:.48,vergi:.05,kota:1},{k:'US',n:'ABD · New York',gun:21,usd:2600,prim:.6,vergi:.1,kota:1}],
   urun:{kereste:{ad:'Kereste',oran:1,kont:20},sunta:{ad:'Sunta',oran:.8,kont:20,hat:'suntaHat'},mobilya:{ad:'Mobilya',oran:2.6,kont:12,hat:'mobHat'}},
   talep:{IT:{mobilya:.85,sunta:.95},DE:{mobilya:1.1,sunta:1.05},GB:{mobilya:1.1},RU:{kereste:.85,sunta:1.1,mobilya:1.05},AE:{kereste:1.1,mobilya:1.2},US:{sunta:.95,mobilya:1.15}}}},""")
R("function limanTeklif(u){const L=TA().liman,t=T(),kalk=limanKalk(t),tl=Math.round(sehirFiyat('ist')*L.kont*(1+u.prim)*(1-u.vergi)),",
  "const limanUrunler=()=>Object.entries(TA().liman.urun).filter(([k,U])=>!U.hat||S[U.hat]||stok({urun:k})>0).map(([k])=>k);\n function limanTeklif(u,ur){const L=TA().liman,t=T(),kalk=limanKalk(t);ur=L.urun[ur]?ur:'kereste';const U=L.urun[ur],tc=(L.talep[u.k]||{})[ur]||1,tl=Math.round(sehirFiyat('ist')*U.oran*tc*U.kont*(1+u.prim)*(1-u.vergi)),")
R("  return{u,kalk,varis:kalk+u.gun*1440,eur,tl,nav,gider:nav+L.thc+L.beyan,kota:limanKota(u.k)}}",
  "  return{u,ur,ad:U.ad,kont:U.kont,tc,stok:stok({urun:ur}),kalk,varis:kalk+u.gun*1440,eur,tl,nav,gider:nav+L.thc+L.beyan,kota:limanKota(u.k)}}")
R(" function termGonder(m,a){S.term=S.term||[];", " function termGonder(m,a,ur){S.term=S.term||[];")
R("const tk=limanTeklif(u);\n   if(tk.kota>=u.kota)", "const tk=limanTeklif(u,ur);\n   if(tk.kota>=u.kota)")
R("   if(S.depo<L.kont){msg(`Konteyner için depoda ${L.kont} palet kereste gerekir`);return false}",
  "   if(tk.stok<tk.kont){msg(`Konteyner için depoda ${tk.kont} palet ${tk.ad.toLocaleLowerCase('tr')} gerekir (var: ${tk.stok})`);return false}")
R("   S.depo-=L.kont;S.limanGec=", "   stokDus({urun:tk.ur},tk.kont);S.bugun.giden+=tk.kont;S.limanGec=")
R("S.term.push({id:Date.now()+Math.random(),mod:'liman',k:u.k,n:u.n,adet:L.kont,", "S.term.push({id:Date.now()+Math.random(),mod:'liman',k:u.k,n:u.n,adet:tk.kont,urun:tk.ur,")
R("msg(`Konteyner limana gitti: gemi", "msg(`${tk.ad} konteyneri (${tk.kont} palet) limana gitti: gemi")
R("S.gecmis.unshift({gun:S.gun,t:`Konteyner ${x.n} vardı", "S.gecmis.unshift({gun:S.gun,t:`${x.urun&&x.urun!=='kereste'?(TA().liman.urun[x.urun]||{ad:''}).ad+' konteyneri':'Konteyner'} ${x.n} vardı")
# liman kartı: ürün düğmeleri, ülke başına seçilen ürünün fiyatı
R("""  const L=A.liman,liman=`<div class="tile"><h3>Liman · konteyner ihracatı</h3><p>Tekirdağ limanından ${L.kont} paletlik konteyner.""",
  """  const L=A.liman,LU=limanUrunler(),lu=LU.includes(S.limanUrun)?S.limanUrun:'kereste',LD=L.urun[lu],
   uSec=`<div class="luS">${LU.map(k=>`<button class="${k===lu?'on':''}" data-lu="${k}"><span class="urunC">${urunSvg(k,16)}${L.urun[k].ad}</span><small>${stok({urun:k})} palet · konteyner ${L.urun[k].kont}</small></button>`).join('')}</div>`,
   liman=`<div class="tile"><h3>Liman · konteyner ihracatı</h3>${termAcik('liman')?uSec:''}<p>Tekirdağ limanından ${LD.ad.toLocaleLowerCase('tr')} konteyneri: ${LD.kont} palet${lu==='mobilya'?' (mobilya hacimli, az sığar)':''}.""")
R("""L.ulke.map(u=>{const tk=limanTeklif(u);return`<dt>${u.n}</dt><dd>~${u.gun} gün · €${f(tk.eur)}${u.vergi?` (vergi %${u.vergi*100})`:''}</dd><dd style="grid-column:1/-1;margin-bottom:8px"><button class="btn" data-t="liman:${u.k}" ${tk.kota>=u.kota||S.depo<L.kont||S.kasa<tk.gider?'disabled':''}>""",
  """L.ulke.map(u=>{const tk=limanTeklif(u,lu);return`<dt>${u.n}</dt><dd>~${u.gun} gün · €${f(tk.eur)}${u.vergi?` (vergi %${u.vergi*100})`:''}${tk.tc!==1?` · <span class="${tk.tc>1?'up':'dn'}">talep ${tk.tc>1?'+':'−'}%${Math.round(Math.abs(tk.tc-1)*100)}</span>`:''}</dd><dd style="grid-column:1/-1;margin-bottom:8px"><button class="btn" data-t="liman:${u.k}:${lu}" ${tk.kota>=u.kota||tk.stok<tk.kont||S.kasa<tk.gider?'disabled':''}>""")
R("Konteyner gönder · navlun ₺${f(tk.gider)}", "${tk.stok<tk.kont?`Depoda ${tk.stok}/${tk.kont} palet`:'Konteyner gönder'} · navlun ₺${f(tk.gider)}")
R("""${S.term.map(x=>`<dt>${x.mod==='gar'?'Tren':x.mod==='hava'?'Uçak':'Gemi'} → ${x.n}</dt><dd>${x.adet} palet ·""",
  """${S.term.map(x=>`<dt>${x.mod==='gar'?'Tren':x.mod==='hava'?'Uçak':'Gemi'} → ${x.n}</dt><dd>${x.adet} palet${x.urun&&x.urun!=='kereste'?' '+(A.liman.urun[x.urun]||{ad:''}).ad.toLocaleLowerCase('tr'):''} ·""")
R("termHTML,termGonder,termAcik,", "termHTML,termGonder,termAcik,limanTeklif:(k,ur)=>limanTeklif(TA().liman.ulke.find(x=>x.k===k),ur),limanUrunler,limanUrunSec(k){S.limanUrun=k},")
R("""$('#scrB').addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(!b||b.disabled)return;const[m,a]=b.dataset.t.split(':');CORE.termGonder(m,a);""",
  """$('#scrB').addEventListener('click',e=>{const lb=e.target.closest('[data-lu]');if(lb){CORE.limanUrunSec(lb.dataset.lu);if(cur==='terminal')$('#scrB').innerHTML=SCR.terminal[2]();return}const b=e.target.closest('[data-t]');if(!b||b.disabled)return;const[m,a,u]=b.dataset.t.split(':');CORE.termGonder(m,a,u);""")
R("/* v2.0 rakipler */\n", """/* v2.1 liman ürünleri ve rakip özeti */
.luS{display:flex;gap:6px;flex-wrap:wrap;margin:4px 0 8px}.luS button{flex:1 1 0;min-width:96px;border:1px solid #0002;background:#fff;border-radius:8px;padding:6px 8px;font:inherit;text-align:left;cursor:pointer}.luS button.on{border-color:var(--a,#e3141b);box-shadow:inset 0 0 0 1px var(--a,#e3141b)}.luS small{display:block;color:var(--mut);font-size:.85em}
.rpR{display:flex;justify-content:space-between;gap:8px;font-size:12px;padding:3px 0;border-top:1px solid #0001}.rpR.dn{color:var(--a,#e3141b)}.rpG{height:4px;border-radius:2px;background:#0001;margin:3px 0 2px}.rpG i{display:block;height:100%;border-radius:2px;background:#3c4a63}
#rakipBtn.uy b{color:var(--a,#e3141b)}#pop.rk{max-height:calc(100vh - 96px);overflow:auto;width:290px}
/* v2.0 rakipler */
""")

# --- rakip özeti: üst çubuk düğmesi ve açılır kart ---
R("  rakipDurum:()=>(", r"""  rakipKisa(){const t=T(),n=S.siparisler.filter(o=>o.rakip&&!(o.teslim||0)&&!sipYolda(o)).length,sv=S.fiyatSavas;
   return{t:sv?(t<sv.bas?`savaş ${sure(sv.bas-t)} sonra`:'fiyat savaşı'):n?`${n} rakip teklifi`:'teklif yok',uy:!!sv||n>0}},
  rakipPop(){const t=T(),D_=RD(),sn=k=>(SEHIR.find(c=>c.k===k)||{n:k}).n,sv=S.fiyatSavas;
   const tek=S.siparisler.filter(o=>o.rakip&&!(o.teslim||0)&&!sipYolda(o)).sort((a,b)=>a.rakip.t-b.rakip.t);
   const rk=AYAR.rakipler.map(r=>{const R_=D_[r.id],pl=(S.rakipPlan||[]).filter(p=>p.id===r.id),y=Math.round((R_.guc%1)*100);
    return`<div style="margin:6px 0 8px"><div class="rpR" style="border:0;font-size:13px"><b>${r.ad}</b><span>${AYAR.donemler[R_.donem].ad}</span></div><div class="rpG"><i style="width:${R_.donem<3?y:100}%"></i></div>
     <div class="rpR" style="border:0;color:var(--mut)"><span>${R_.donem<3?`${AYAR.donemler[R_.donem+1].ad} olmaya %${y}`:'en büyük dönemde'}</span><span>${S.rakipAldi&&S.rakipAldi[r.id]?`bizden ${S.rakipAldi[r.id]} sipariş aldı`:''}</span></div>
     <div class="rpR"><span>Şubeler</span><span>${R_.sube.map(sn).join(', ')}</span></div>${pl.map(p=>`<div class="rpR dn"><span>Yeni şube: ${sn(p.k)}</span><span>${sure(Math.max(0,p.t-t))} sonra</span></div>`).join('')}</div>`}).join('');
   return`<b class="t">Rakipler</b>${sv?`<div class="rpR dn"><b>Fiyat savaşı · ${sv.ad}</b><span>${t<sv.bas?`${sure(sv.bas-t)} sonra, %${Math.round(sv.oran*100)}`:`%${Math.round(sv.oran*100)} düşük · ${sure(sv.bit-t)} kaldı`}</span></div>`:''}${rk}
    <b class="t" style="font-size:13px">Siparişlerimize teklifler</b>${tek.length?tek.map(o=>`<div class="rpR${o.rakip.t-t<60?' dn':''}"><span>${o.n} · ${o.rakip.ad}</span><span>${o.rakip.t>t?`sefere ${sure(o.rakip.t-t)} içinde başla`:'süre doldu'}</span></div>`).join(''):'<div class="rpR"><span>Şu an rakip teklifi yok</span></div>'}
    <button onclick="if(window.CORE){closePop();goScr('yonetim')}else parent.oyunEkran('yonetim')" style="width:100%;margin-top:8px;border:0;border-radius:10px;background:#16191d;color:#fff;font:600 13px Rubik,sans-serif;padding:10px;cursor:pointer">Yönetim'de aç (temsilci, ayrıntı) →</button>`},
  rakipDurum:()=>(""")
R(""" <button data-p="itibar"><span>İtibar · kredi · karbon</span><b id="itibarB">50 · B · C</b></button>""",
  """ <button data-p="itibar"><span>İtibar · kredi · karbon</span><b id="itibarB">50 · B · C</b></button>
 <button data-p="rakip" id="rakipBtn"><span>Rakipler</span><b id="rakipB">teklif yok</b></button>""")
R(" itibar:()=>CORE.hazir?CORE.itibarPop():''};", " itibar:()=>CORE.hazir?CORE.itibarPop():'',\n rakip:()=>CORE.hazir?CORE.rakipPop():''};")
R("if(i)i.textContent=CORE.itb()+' · '+CORE.notHarf(S.banka.not)+' · '+CORE.karbon()},1500)</script>",
  "if(i)i.textContent=CORE.itb()+' · '+CORE.notHarf(S.banka.not)+' · '+CORE.karbon();const rb=document.getElementById('rakipB');if(rb&&CORE.rakipKisa){const k=CORE.rakipKisa();rb.textContent=k.t;rb.parentNode.classList.toggle('uy',k.uy)}},1500)</script>")
R("window.oyunEkran=k=>{if(k==='harita')haritaDon();", "window.oyunEkran=k=>{if(k==='harita')haritaDon();if(k==='yonetim'){haritaDon();setTimeout(()=>goScr('yonetim'),RM?0:600)}")
R("function showPop(k,btn){if(popK===k){closePop();return}popK=k;pop.innerHTML=POPS[k]();", "function showPop(k,btn){if(popK===k){closePop();return}popK=k;pop.classList.toggle('rk',k==='rakip');pop.innerHTML=POPS[k]();")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch24 tamam')
