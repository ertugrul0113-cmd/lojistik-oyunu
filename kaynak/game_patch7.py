# v0.7: Banka ekranı gerçek (kredi, mevduat, kredi notu, Merkez Bankası)
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# demo banka ekranı -> CORE.bankaHTML
i=s.index(" banka:['Banka','Hesaplar, kredi ve döviz'");j=s.index(" ayarlar:['Ayarlar'",i)
s=s[:i]+" banka:['Banka','Kredi, mevduat ve faiz',()=>CORE.hazir?CORE.bankaHTML():''],\n"+s[j:]
R("\n if(b.dataset.f){const f=b.dataset.f;","""
 if(b.dataset.b){const a=b.dataset.b.split(':');if(a[0]==='sec')CORE.bankaSec(a[1],a[2]);else if(a[0]==='kul'){const sec=[...$('#scrB').querySelectorAll('.seg button.on')].map(x=>x.dataset.b.split(':'));const t=sec.find(x=>x[1]==='t'),v=sec.find(x=>x[1]==='v');if(t&&v)CORE.krediKullan(+t[2],+v[2])}
  else if(a[0]==='kapat')CORE.krediKapat(+a[1]);else if(a[0]==='yat')CORE.mevduat(+a[1]);else if(a[0]==='cek')CORE.mevduat(a[1]==='all'?-1e12:-a[1]);$('#scrB').innerHTML=SCR.banka[2]();return}
 if(b.dataset.f){const f=b.dataset.f;""")
# haber bandı ve bildirim: gerçek faiz kararı
R("<em><b>Merkez Bankası</b>Faiz kararı 3 gün sonra açıklanacak, piyasa sabit bekliyor.</em>","<em><b>Merkez Bankası</b><span class=\"mbH\">Politika faizi %40.</span></em>")
R("{t:'Faiz kararı 3 gün sonra',s:'Piyasa beklentisi: sabit',go:()=>goScr('banka')},","{t:'Merkez Bankası',s:'Faiz kararları ayın 8\\'inde duyurulur',go:()=>goScr('banka')},")
R("<b class=\"t\">İtibar 62 / 100 · kredi notu B+</b>","<b class=\"t\">İtibar 62 / 100 · kredi notu ${CORE.hazir?CORE.notHarf(CORE.S().banka.not):'B'}</b>")
R("<dt>Kredi limiti</dt><dd>₺250.000</dd>","<dt>Kredi limiti</dt><dd>₺${CORE.hazir?fmt(CORE.krediLimit()):'0'}</dd>")
R("</style></head><body>",""".tile .bar{height:6px;border-radius:3px;background:var(--ln);margin:8px 0 2px}.tile .bar i{display:block;height:100%;border-radius:3px;background:var(--a)}
.tile dd.dn{color:#c62828}.tile dd.up{color:#0f8a4f}.tile .seg{flex-wrap:wrap}.tile .seg button[disabled]{opacity:.4}
</style></head><body>""")
R("</body></html>","<script>setInterval(()=>{if(!window.CORE||!CORE.hazir)return;const t=CORE.mbHaber();document.querySelectorAll('.mbH').forEach(e=>{if(e.textContent!==t)e.textContent=t})},3000)</script></body></html>")
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok7')
