# v4.7 Oyuncu notları: Ayarlar'da "Sesi dene" (v50_notlar.js sesi açar, çalar, motorun durumunu yazar).
# Arayüzdeki diğer değişiklikler kaynak/v50_notlar.js'te: büyütme ve ihale çipleri hız düğmelerinin soluna taşındı
# (sağdaki yazıların üstüne biniyordu), ihale teklif verildikten sonra da kartla açılır, ses her dokunuşta yeniden açılır.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("['test','Test hızı düğmeleri (10×, 20×, 30×)']].map(([k,t])=>`<div class=\"sw\">${t}<button data-k=\"${k}\" aria-pressed=\"${SET[k]}\" aria-label=\"${t}\"></button></div>`).join(''))+",
  "['test','Test hızı düğmeleri (10×, 20×, 30×)']].map(([k,t])=>`<div class=\"sw\">${t}<button data-k=\"${k}\" aria-pressed=\"${SET[k]}\" aria-label=\"${t}\"></button></div>`).join('')+'<button class=\"btn sec\" data-f=\"sesDene\" type=\"button\">🔊 Sesi dene</button><p id=\"sesDurum\">Ses gelmiyorsa buna dokun: ses açılır ve durumu yazılır.</p>')+")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch52 tamam')
