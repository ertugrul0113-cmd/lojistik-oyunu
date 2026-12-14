import re
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("<dt>Gerçekte</dt><dd>~${real.toFixed(1).replace('.',',')} saat</dd><dt>Oyunda</dt><dd>~${game.toFixed(1).replace('.',',')} saat</dd>","<dt>Yol süresi</dt><dd>${CORE.sure(CORE.seferSure(km))} tek yön</dd>")
# sipariş alındıysa geri sayım yerine varış
R('son teslim: <b style="display:inline;color:inherit">${CORE.gercek(o.son-CORE.T())}</b> içinde (gerçek saat)','${ordDurum(o)}')
R('Sipariş · ${o.adet} palet · ${CORE.gercek(o.son-CORE.T())}','Sipariş · ${o.adet} palet · ${ordKisa(o)}')
R("function ordHTML(c){","""function ordSefer(o){return CORE.S().yolda.find(y=>y.sip===o.id)}
function ordDurum(o){const y=ordSefer(o);if(!y)return`son teslim: <b style="display:inline;color:inherit">${CORE.sure(o.son-CORE.T())}</b> içinde`;const as=CORE.asama(y);
 return as.a==='yukleme'?`<b style="display:inline;color:#22a06b">İşi aldın</b> · kamyon tesiste yükleniyor · varış ${CORE.sure(as.kalan+y.dur)}`:as.a==='gidis'?`<b style="display:inline;color:#22a06b">İşi aldın</b> · kamyon yolda · varış ${CORE.sure(as.kalan)}`:'Teslim edildi'}
function ordKisa(o){const y=ordSefer(o);if(!y)return CORE.sure(o.son-CORE.T())+' kaldı';const as=CORE.asama(y);return as.a==='yukleme'?'yükleniyor':as.a==='gidis'?'varış '+CORE.sure(as.kalan):'teslim edildi'}
function ordHTML(c){""")
# şoför: gerçek zaman
R('<dt>Durum</dt><dd>${soforDurum(b.surus)}</dd><dt>Direksiyonda</dt><dd>${CORE.sure(b.surus)}<small style="display:block;color:var(--mut);font-size:11px">gerçek hayattaki süre · 4,5 saatte bir 45 dk mola</small></dd>',
  '<dt>Durum</dt><dd>${b.gid?"Sürüşte · müşteriye gidiyor":"Sürüşte · tesise dönüyor"}</dd><dt>Direksiyonda</dt><dd>${CORE.sure(CORE.T()-y.t0)}</dd>')
# genel müdür metinleri
R("Soldaki listeden <b>Hammadde sahası</b>na dokun","Sağdaki kartta <b>Hammadde</b>ye dokun")
R("Tomruk tırı yaklaşık 4 oyun saatinde (gerçekte 10 dakika) gelir.","Tomruk tırı yaklaşık 10 dakikada gelir.")
# gece / gündüz (harita)
R("SC.add(new THREE.HemisphereLight(0xffffff,0xb8c2ca,.62));","const HEMI=new THREE.HemisphereLight(0xffffff,0xb8c2ca,.62);SC.add(HEMI);")
R("if(tesisGizli()){requestAnimationFrame(frame);return}","gunGece(gmin/60);if(tesisGizli()){requestAnimationFrame(frame);return}")
R("const YOLT={};","""const GDAY=new THREE.Color(BG),GNGT=new THREE.Color(0x1a2333),GDUSK=new THREE.Color(0xffad6a),GWH=new THREE.Color(0xffffff);
function gunGece(h){const f=h<5.5||h>=20.5?0:h<7.5?(h-5.5)/2:h<18.5?1:(20.5-h)/2;if(gunGece.f===f)return;gunGece.f=f;SC.background.lerpColors(GNGT,GDAY,f);SC.fog.color.copy(SC.background);HEMI.intensity=.2+.42*f;sun.intensity=.1+.62*f;sun.color.lerpColors(GDUSK,GWH,f>0&&f<1?f*f:1);document.body.classList.toggle('gece',f<.35)}
const YOLT={};""")
s=s.replace("</style>","body.gece #labels .lbl{box-shadow:0 0 0 1px rgba(255,255,255,.25),0 3px 10px rgba(0,0,0,.4)}\n</style>",1)

R("if(card._trip&&!card.hidden&&nw-tripT>1000){tripT=nw;showTrip(card._trip,true)}","if(card._trip&&!card.hidden&&nw-tripT>1000){tripT=nw;showTrip(card._trip,true)}else if(!card.hidden&&sel&&nw-tripT>1000){tripT=nw;const o=CORE.siparis(sel.k),sp=card.querySelector('.ord span');if(o&&sp)sp.innerHTML=`₺${fmt(o.fiyat)} / palet · ${ordDurum(o)}`}")


R("$('#rail').addEventListener('click',e=>{const b=e.target.closest('button');if(b)goScr(b.dataset.s)});",
  """$('#rail').addEventListener('click',e=>{const b=e.target.closest('button[data-s]');if(b)goScr(b.dataset.s)});
function tamYaz(){const b=$('#tamB');if(b)b.lastChild.textContent=(document.fullscreenElement||document.webkitFullscreenElement)?'Küçült':'Tam ekran'}
$('#tamB').addEventListener('click',()=>{const d=document,el=d.documentElement;const red=()=>toast('Bu cihaz tam ekrana izin vermiyor. Oyunu telefonun tarayıcısında (Chrome) açarsan tam ekran çalışır.');
 try{if(d.fullscreenElement||d.webkitFullscreenElement){(d.exitFullscreen||d.webkitExitFullscreen).call(d);return}const f=el.requestFullscreen||el.webkitRequestFullscreen;if(!f){red();return}const r=f.call(el,{navigationUI:'hide'});if(r&&r.catch)r.catch(red)}catch(x){red()}});
document.addEventListener('fullscreenchange',tamYaz);document.addEventListener('webkitfullscreenchange',tamYaz);""")
R(' <span class="sp"></span>\n <button data-s="ayarlar">',' <span class="sp"></span>\n <button id="tamB" type="button"><svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>Tam ekran</button>\n <button data-s="ayarlar">')
s=s.replace("</body>","""<style>
html body #gm{bottom:calc(max(64px,calc(env(safe-area-inset-bottom) + 58px)) + 72px)!important}
html body #gm .bub button{min-height:42px!important;font-size:14px!important;padding:0 16px!important;border-radius:10px!important}
html body #gm .bub button.sec{border:1.5px solid #d5d9de!important;color:#16191d!important;background:#fff!important}
@media (max-height:500px){html body #gm{bottom:calc(max(40px,calc(env(safe-area-inset-bottom) + 36px)) + 52px)!important}html body #gm .bub button{min-height:38px!important;font-size:13px!important}}
</style>
</body>""",1)

open(d+'oyun/index.html','w',encoding='utf-8').write(s)
for i,x in enumerate(re.findall(r'<script>(.*?)</script>',s,re.S)):open(d+f'g{i}.js','w').write(x)
print('ok3')
