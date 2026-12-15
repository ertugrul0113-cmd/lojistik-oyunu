# v3.0 tomruk dengesi (2026-12-15): v2.7'de tır 24 tona çıktı ama fiyat ₺30.000'de kaldı (ton ₺1.250, eskinin yarısı).
# Yerli tır ₺48.000 (ton ₺2.000; 12 tonluk eski tırın ton fiyatı ₺2.500'dü, toplu alım %20 ucuz).
# İthal 48 ton $46/ton + ₺8.000 gümrük: bugünkü kurla yerliden ~%3 pahalı (eskisi gibi).
# ZOR OYUN: oyunu zorlaştırır; palet başına hammadde ~₺2.000'den ~₺3.200'e çıkar.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("tomrukTir:24, tomrukTon:1250, tomrukSure:240,", "tomrukTir:24, tomrukTon:2000, tomrukSure:240,")
R("ithal:{ton:48,usdTon:27.5", "ithal:{ton:48,usdTon:46")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch33 tamam')
