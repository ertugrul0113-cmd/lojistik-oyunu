# v2.7 tesis: oyuncu notları
# - Gece (ve uzaktan) bakınca zeminde çizgi çizgi bozulma: kamera uzaklaştıkça yakın kesme düzlemi büyür (derinlik hassasiyeti), lamba ışık havuzları zemine girmez.
# - Sağdaki "Görünüm" penceresi sade: dışarıda sadece "Fabrikaya gir" (Görüş saate göre).
# - Fabrika içinde bandın başındaki tomruklar besleme alanında tomruk varsa görünür.
# - Hammadde kartında "Otomatik tedarik" düğmesi.
# - Araçlarım listesinde araca dokununca kart: ne taşıyor, nereye, hangi malları taşıyabilir.
# - Tomruk tırı tonu AYAR'dan; üst kutular telefonda büyük.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

# 1) derinlik: yakın kesme düzlemi uzaklığa göre
R("updWalls(dt);const S=mode==='out'?OUT:INS;renderer.render(S,camera);",
  "updWalls(dt);{const nn=mode==='out'?Math.max(.3,Math.min(14,camera.position.distanceTo(controls.target)*.08)):.3;if(Math.abs(camera.near-nn)>.02){camera.near=nn;camera.updateProjectionMatrix()}}const S=mode==='out'?OUT:INS;renderer.render(S,camera);")
R("new THREE.MeshBasicMaterial({color:0xffd9a0,transparent:true,opacity:0,depthWrite:false,blending:THREE.AdditiveBlending})",
  "new THREE.MeshBasicMaterial({color:0xffd9a0,transparent:true,opacity:0,depthWrite:false,blending:THREE.AdditiveBlending,polygonOffset:true,polygonOffsetFactor:-6,polygonOffsetUnits:-6})")

# 2) sağ panel sade
R("let logQ=0,LOADERG=null,LAMPS=[],GOR=(()=>{try{return localStorage.getItem('tesis_gorus')||'oto'}catch(e){return'oto'}})();",
  "let logQ=0,LOADERG=null,LAMPS=[],GOR='oto';")
R("const btns=mode==='out'?[['Genel',",
  "const btns=mode==='out'&&P?[['Fabrikaya gir',()=>iceGir(),'main']]:mode==='out'?[['Genel',")
R('<aside id="yan" class="pn"><h2>Görünüm</h2>', '<aside id="yan" class="pn">')

# 3) bandın başındaki tomruklar besleme alanına bağlı
R("[[-.55,1.3],[0,1.3],[.55,1.3],[-.28,1.75],[.28,1.75]].forEach(([z,y])=>mesh(lgI,logMats,0,y,z,lr));",
  "const LRL=[];[[-.55,1.3],[0,1.3],[.55,1.3],[-.28,1.75],[.28,1.75]].forEach(([z,y])=>LRL.push(mesh(lgI,logMats,0,y,z,lr)));")
R("insLogs.forEach((m,i)=>m.visible=i<n2);",
  "insLogs.forEach((m,i)=>m.visible=i<n2);if(P){const bs=P.S().besleme,k=bs<P.AYAR.tomrukPalet?0:Math.max(1,Math.ceil(Math.min(1,bs/P.AYAR.beslemeKap)*LRL.length));LRL.forEach((m,i)=>m.visible=i<k)}")

# 4) hammadde kartında otomatik tedarik
R("function tomrukBtn(){return P?`<button class=\"go\" id=\"tSip\">Tomruk sipariş et · ${P.AYAR.tomrukTir} ton · ₺${(P.AYAR.tomrukTir*P.AYAR.tomrukTon).toLocaleString('tr-TR')}</button>`:''}",
  "function tomrukBtn(){return P?`<button class=\"go\" id=\"tSip\">Tomruk sipariş et · ${P.AYAR.tomrukTir} ton · ₺${(P.AYAR.tomrukTir*P.AYAR.tomrukTon).toLocaleString('tr-TR')}</button><button class=\"go sec\" id=\"tOtoT\">Otomatik tedarik: ${P.S().otoTomruk?'açık':'kapalı'}</button>`:''}")
R("const tb=card.querySelector('#tSip');if(tb)tb.onclick=()=>{if(P.tomrukSiparis())showCard(i)};",
  "const tb=card.querySelector('#tSip');if(tb)tb.onclick=()=>{if(P.tomrukSiparis())showCard(i)};const tt=card.querySelector('#tOtoT');if(tt)tt.onclick=()=>{P.otoTomrukAyar(!P.S().otoTomruk);showCard(i)};")
R("<dt>Gelen</dt><dd>Tomruk · 12 ton / tır</dd>", "<dt>Gelen</dt><dd>Tomruk · ${P?P.AYAR.tomrukTir:12} ton / tır</dd>")
R("<dt>Gelen</dt><dd>12 ton / tır</dd>", "<dt>Gelen</dt><dd>${P?P.AYAR.tomrukTir:12} ton / tır</dd>")

# 5) araç kartı
R("h+=`<button class=\"ar\" data-y=\"${y?y.id:''}\"><b>", "h+=`<button class=\"ar\" data-a=\"${a.id}\" data-y=\"${y?y.id:''}\"><b>")
R("$('#arL').addEventListener('click',e=>{const b=e.target.closest('.ar');if(!b)return;if(b.dataset.t){goStep(1);return}",
  """function aracKart(id){const A=P.aracBilgi(id);if(!A)return;cardK='';sel=-1;markFlow(-1);card.classList.remove('wide');const u=P.urunSvg||(()=>''),cip=L=>L.map(m=>`<span style="display:inline-flex;align-items:center;gap:3px;margin:0 8px 4px 0;font-size:12px">${u(m,20)}${m}</span>`).join('');const y=A.yuk,b=A.bekle;
 card.innerHTML=`<div class="hd">${y||b?`<span class="ug">${u(y?y.urun:b.urun,38)}</span>`:''}<div style="flex:1;min-width:0"><small>${A.tanim}${A.a.kiralik?' · kiralık':''}</small><b>${A.a.ad}</b></div><button class="x" aria-label="Kapat">×</button></div>
 <dl><dt>Şu an taşıdığı</dt><dd>${y?`${y.adet} palet ${y.urun} → ${y.n}${y.navlun?' (navlun)':''}`:b?`rampada: ${Math.min(b.stok,b.ih)}/${b.ih} palet ${b.urun} → ${b.n}`:'boş, tesiste'}</dd>${y&&y.donus?`<dt>Dönüşte</dt><dd>${y.donus.adet} palet · ${y.donus.fab}</dd>`:''}<dt>Durum</dt><dd>${A.durum.t.replace(/^\\d\\/3 /,'')}</dd><dt>Kapasite</dt><dd>${A.a.kap} palet</dd></dl>
 <p style="margin:8px 0 4px;font-weight:600">Taşıyabildiği mallar</p><div>${cip(A.mal)}</div>${y?'<button class="go" id="aTak">Haritada izle</button>':''}`;
 card.hidden=false;card.querySelector('.x').onclick=()=>showCard(-1);const tk=card.querySelector('#aTak');if(tk)tk.onclick=()=>parent.oyunEkran('kamyon:'+y.yid)}
$('#arL').addEventListener('click',e=>{const b=e.target.closest('.ar');if(!b)return;if(b.dataset.t){goStep(1);return}if(b.dataset.a&&P.aracBilgi){aracKart(+b.dataset.a);return}""")

# 6) üst kutular telefonda büyük
R("</style></head><body>", """@media (max-height:430px){#top{top:max(10px,env(safe-area-inset-top))!important;gap:5px!important}#top>div,#top>button{min-height:40px;padding:5px 10px!important;border-radius:9px}#top span{font-size:9px}#top b{font-size:12px!important}#card,#flow{top:58px!important;max-height:calc(100% - 58px - 44px)!important}}
</style></head><body>""")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch17 tamam')

# 7) test hızı (10×/20×/30×) tesisteki hareketleri de hızlandırır: sim ara adımlarla k kez çalışır (büyük adımda forkliftler hedefi kaçırmasın)
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
R(" sim(dt);yukleyici();buyume(dt);uiT+=dt;",
  " {const k=P?Math.max(1,Math.min(30,Math.round(P.carpan||1))):1;for(let i=0;i<k;i++)sim(dt);yukleyici();buyume(dt*k)}uiT+=dt;")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis hız tamam')
