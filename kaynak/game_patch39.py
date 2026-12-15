# v3.4 (2026-12-15) bot testinden denge:
# 1) Dönemler çok hızlıydı (dikkatli bot İhracatçı'ya 138. günde geçti). Dönem hedefleri ~2,5 kat:
#    Bölge 1.000 palet + ₺10M; Ulusal 3.000 palet + ₺38M + 3 tır; İhracatçı 6.000 palet + ₺100M. İtibar şartları aynı.
#    Hatların ve depo büyütmenin kereste satışı hedefleri de büyür (sırası korunur). ZOR OYUN: oyunu zorlaştırır.
# 2) Yarım kalan sipariş −5 → −3 (günlük +1,5 tavanı varken tek yarım sipariş 3-4 günü siliyordu). Biraz kolaylaştırır.
#    Şehir kartında depodaki yük siparişin kalanından azsa uyarı: yarım kalırsa ne olur. Kolaylaştırmaz, haksızlığı giderir.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("hedef:{teslim:40,ciro:4000000,itibar:55}", "hedef:{teslim:100,ciro:10000000,itibar:55}")
R("hedef:{teslim:120,ciro:15000000,itibar:65,tir:3}", "hedef:{teslim:300,ciro:38000000,itibar:65,tir:3}")
R("hedef:{teslim:250,ciro:40000000,itibar:75}", "hedef:{teslim:600,ciro:100000000,itibar:75}")
R("hedef:{donem:1,ciro:6000000}", "hedef:{donem:1,ciro:12000000}", 2)          # sunta, depo orta
R("hedef:{donem:2,ciro:12000000,frigo:1}", "hedef:{donem:2,ciro:40000000,frigo:1}")  # gıda
R("hedef:{donem:2,ciro:15000000}", "hedef:{donem:2,ciro:42000000}")               # mobilya
R("hedef:{donem:2,ciro:18000000}", "hedef:{donem:2,ciro:46000000}")               # tekstil
R("hedef:{donem:2,ciro:20000000}", "hedef:{donem:2,ciro:44000000}")               # depo büyük
R("hedef:{donem:2,sunta:1,ciro:20000000}", "hedef:{donem:2,sunta:1,ciro:50000000}")  # kimya
R("hedef:{donem:3,ciro:50000000}", "hedef:{donem:3,ciro:120000000}")              # dağıtım merkezi
R("gec:-3,yarim:-5,iptal:-6", "gec:-3,yarim:-3,iptal:-6")
# şehir kartı: yarım kalma uyarısı
R("""const dt=sel&&CORE.donusTeklif(sel.k,km,CORE.teklif(sel.k,km,1).a),tk=CORE.teklif(sel.k,km),nv=tk.o&&tk.o.navlun,ih=tk.a?Math.min(tk.a.kap,tk.o?CORE.sipKalan(tk.o):tk.a.kap):0,eks=!nv&&tk.a&&tk.adet<Math.min(ih,CORE.AYAR.depoKap);""",
  """const dt=sel&&CORE.donusTeklif(sel.k,km,CORE.teklif(sel.k,km,1).a),tk=CORE.teklif(sel.k,km),nv=tk.o&&tk.o.navlun,ih=tk.a?Math.min(tk.a.kap,tk.o?CORE.sipKalan(tk.o):tk.a.kap):0,eks=!nv&&tk.a&&tk.adet<Math.min(ih,CORE.AYAR.depoKap);
 const yk=tk.o&&!nv?CORE.sipKalan(tk.o):0,ys=CORE.stokFor(sel&&sel.k),uy=yk>ys?`<p class="hint" style="color:var(--a)">Depoda ${ys} palet var, siparişin kalanı ${yk} palet. Eksiği süre dolmadan üretip teslim edemezsen sipariş yarım kalır: itibar ${CORE.AYAR.itibar.yarim}, teslim edilen kısım %15 kesintiyle ödenir.</p>`:'';""")
R("if(eks)return`<button class=\"go\" data-a=\"send\">Rampada doldur, dolunca gönder · ${tk.adet}/${ih} palet hazır</button>", "if(eks)return uy+`<button class=\"go\" data-a=\"send\">Rampada doldur, dolunca gönder · ${tk.adet}/${ih} palet hazır</button>")
R("return'<button class=\"go\" data-a=\"send\">Kamyon gönder</button>'+(dt&&dt.ok?", "return uy+'<button class=\"go\" data-a=\"send\">Kamyon gönder</button>'+(dt&&dt.ok?")
# harita kamerası ve tren/gemi/uçak konumu (ekran görüntüsü ve test için, tesisKamera gibi)
R("SC.add(fly.g);\n", "SC.add(fly.g);\nwindow.haritaKamera=(a,b)=>{camera.position.set(...a);controls.target.set(...b);camera.lookAt(controls.target);controls.update()};window.haritaNesne=()=>{const v=o=>{const w=new THREE.Vector3();o.getWorldPosition(w);return[+w.x.toFixed(1),+w.y.toFixed(1),+w.z.toFixed(1)]};return{tren:v(trains[0].cars[0]),gemi:v(shipV.g),ucak:v(fly.g)}};\n")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch39 tamam')
