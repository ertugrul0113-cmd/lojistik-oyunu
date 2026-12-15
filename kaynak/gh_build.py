# GitHub Pages kopyası: artifact dosyaları + ana ekran uygulaması (manifest, simge)
import shutil,json,os
from PIL import Image,ImageDraw
d=os.path.dirname(os.path.abspath(__file__))+'/oyun/';o=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
for f in ['tesis.html','world.json']:shutil.copy(d+f,o+f)
# v3.4 görsel yuvaları: kaynak/oyun/gorsel -> gorsel (liste.json ve urun-*.webp)
if os.path.isdir(d+'gorsel'):shutil.copytree(d+'gorsel',o+'gorsel',dirs_exist_ok=True)
s=open(d+'index.html',encoding='utf-8').read()
a='<meta name="apple-mobile-web-app-capable" content="yes">'
assert s.count(a)==1
s=s.replace(a,a+'\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n<meta name="apple-mobile-web-app-title" content="Lojistik">\n<link rel="manifest" href="manifest.json">\n<link rel="apple-touch-icon" href="icon-180.png">\n<link rel="icon" href="icon-192.png">')
s=s.replace('</body>','<style>@media (display-mode:standalone),(display-mode:fullscreen){#tamB{display:none!important}}</style><script>if(navigator.standalone){const b=document.getElementById("tamB");if(b)b.style.display="none"}</script>\n</body>',1)
open(o+'index.html','w',encoding='utf-8').write(s)
json.dump({"name":"Lojistik oyunu","short_name":"Lojistik","start_url":"./","scope":"./","display":"fullscreen","orientation":"landscape","background_color":"#eef1f3","theme_color":"#e3141b",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]},open(o+'manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def ikon(n):
    S=512;im=Image.new('RGB',(S,S),'#e3141b');g=ImageDraw.Draw(im);W='#ffffff'
    g.rectangle([70,250,300,370],fill=W)                 # dorse
    g.polygon([(305,280),(390,280),(440,330),(440,370),(305,370)],fill=W)  # kabin
    g.polygon([(330,295),(385,295),(418,330),(330,330)],fill='#e3141b')    # cam
    for x in (130,250,390):g.ellipse([x-34,340,x+34,408],fill='#16191d');g.ellipse([x-13,361,x+13,387],fill=W)
    g.rectangle([70,420,440,432],fill=W)
    g.polygon([(110,240),(110,170),(160,200),(160,170),(210,200),(210,140),(250,140),(260,180),(290,180),(290,240)],fill=W)  # fabrika
    im.resize((n,n),Image.LANCZOS).save(o+f'icon-{n}.png')
for n in (180,192,512):ikon(n)
print('gh ok')
