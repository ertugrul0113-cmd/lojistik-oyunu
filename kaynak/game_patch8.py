# v0.9: Yönetim ekranı gerçek (genel müdür aksaklıkları, muhasebe, İK ve fazla mesai, satış)
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("yonetim:['Yönetim','Tesisteki yönetim binası',()=>OFF.map(","yonetim:['Yönetim','Tesisteki yönetim binası',()=>(CORE.hazir?CORE.yonetimHTML():'')+OFF.filter(x=>x[3]).map(")
R("\n if(b.dataset.b){","\n if(b.dataset.y){if(b.dataset.y==='mesai')CORE.mesaiAyar(b.getAttribute('aria-pressed')!=='true');$('#scrB').innerHTML=SCR.yonetim[2]();return}\n if(b.dataset.b){")
R("</style></head><body>","""#scrB .tile p.ak{margin:6px 0 0;display:flex;gap:7px;align-items:baseline}#scrB .tile p.ak i{flex:none;width:7px;height:7px;border-radius:50%;background:#e9a23b}#scrB .tile p.ak i.dn{background:#d63a3f}
</style></head><body>""")
R("</body></html>","<script>setInterval(()=>{if(!window.CORE||!CORE.hazir)return;const n=CORE.aksakliklar().length,e=document.getElementById('bYon');if(e){e.textContent=n;e.hidden=!n}},3000)</script></body></html>")
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok8')
