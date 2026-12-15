# v2.1 tesiste rakip özeti: üst satırda "Rakipler" kutusu, dokununca haritadaki rakip kartının aynısı açılır.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R(""" <div><span>Bugün çıkan</span><b id="kOut">30 palet</b></div>""", """ <div><span>Bugün çıkan</span><b id="kOut">30 palet</b></div>
 <div id="rkC" role="button" tabindex="0"><span>Rakipler</span><b id="rkB">teklif yok</b></div>""")
R("</body>", """<aside id="rkP" class="pn" hidden></aside>
<style>#rkC{pointer-events:auto;cursor:pointer}#rkC.uy b{color:var(--a)}
#rkP{z-index:9;top:58px;right:max(10px,env(safe-area-inset-right));width:300px;max-width:calc(100vw - 20px);max-height:calc(100vh - 70px);overflow:auto;padding:10px 12px;font-size:13px}
#rkP .t{display:block;margin:2px 0 4px;font-size:14px}#rkP .rpR{display:flex;justify-content:space-between;gap:8px;font-size:12px;padding:3px 0;border-top:1px solid #0001}#rkP .rpR.dn{color:var(--a)}
#rkP .rpG{height:4px;border-radius:2px;background:#0001;margin:3px 0 2px}#rkP .rpG i{display:block;height:100%;border-radius:2px;background:#3c4a63}</style>
<script>(()=>{const C=()=>parent.CORE&&parent.CORE.hazir?parent.CORE:null,b=document.getElementById('rkC'),p=document.getElementById('rkP');
 const g=()=>{const c=C();if(!c||!c.rakipKisa)return;const k=c.rakipKisa();document.getElementById('rkB').textContent=k.t;b.classList.toggle('uy',k.uy);if(!p.hidden)p.innerHTML=c.rakipPop()};
 b.addEventListener('click',e=>{e.stopPropagation();const c=C();if(!c)return;if(!p.hidden){p.hidden=true;return}p.innerHTML=c.rakipPop();p.hidden=false});
 addEventListener('pointerdown',e=>{if(!p.hidden&&!e.target.closest('#rkP,#rkC'))p.hidden=true},true);setInterval(g,1500);setTimeout(g,300)})()</script>
</body>""")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch14 tamam')
