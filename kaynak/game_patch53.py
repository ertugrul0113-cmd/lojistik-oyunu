# v4.8 Hız düzeltmesi: oyun saati kare başına en çok 0,05 sn sayıyordu; telefon 20 fps altına düşünce
# 1×, 3× ve Atla ayarlanandan yavaş işliyordu (11 fps'te 1× hız ~%45 yavaş). Saat artık gerçek geçen süreyi
# sayar (kare başına en çok 1 sn); animasyonlar eskisi gibi 0,05 sn sınırıyla çalışır. Oyunu kolaylaştırmaz: hız ayarlanan hız olur.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("const dt=Math.min(.05,(now-last)/1000);last=now;","const gdt=Math.min(1,Math.max(0,(now-last)/1000)),dt=Math.min(.05,gdt);last=now;")
R("gmin+=dt*CORE.HIZ*CORE.carpan;","gmin+=gdt*CORE.HIZ*CORE.carpan;")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch53 tamam')
