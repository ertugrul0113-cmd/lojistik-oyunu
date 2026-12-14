# v1.2: boş dönen araç %15 hızlı döner (dönüş yükü taşıyan araç normal hızda)
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# ayar: boş dönüş süresi gidişin %85'i
R("donus:{kmUcret:14,", "bosDonus:.85,\n  donus:{kmUcret:14,")
# yardımcılar: dr = dönüş süre çarpanı, ilr = sefer ilerlemesi (0-1 gidiş, 1-2 dönüş)
R("function donusTeklif(k,km,a){",
  "function dr(y){return y.donus?1:AYAR.bosDonus}\nfunction ilr(y,t){const x=(t-y.t0)/y.dur;return x<=1?x:1+(x-1)/dr(y)}\nfunction donusTeklif(k,km,a){")
R("asama(y){", "ilerle(y,t){return ilr(y,t)},\n  asama(y){")
R("const e=(t-y.t0)/y.dur;return e<1?{a:'gidis',kalan:(1-e)*y.dur}:{a:'donus',kalan:(2-e)*y.dur}}",
  "const e=ilr(y,t);return e<1?{a:'gidis',kalan:(1-e)*y.dur}:{a:'donus',kalan:(2-e)*y.dur*dr(y)}}")
R("for(const y of S.yolda.slice()){const e=(t-y.t0)/y.dur;", "for(const y of S.yolda.slice()){const e=ilr(y,t);")
R("const t=T(),yuk=t<y.t0,e=Math.max(0,(t-y.t0)/y.dur),gid=e<1;", "const t=T(),yuk=t<y.t0,e=Math.max(0,ilr(y,t)),gid=e<1;")
R("kalan:gid?(1-e)*y.dur+(yuk?y.t0-t:0):(2-e)*y.dur,", "kalan:gid?(1-e)*y.dur+(yuk?y.t0-t:0):(2-e)*y.dur*dr(y),")
R("const e=(T()-y.t0)/y.dur;return e<1?{t:`2/3", "const e=ilr(y,T());return e<1?{t:`2/3")
R("dönüyor · ${sure((2-e)*y.dur)}`", "dönüyor · ${sure((2-e)*y.dur*dr(y))}`")
# haritadaki tır
R("const e=Math.max(0,(t-y.t0)/y.dur),L=v.cum[v.cum.length-1];", "const e=Math.max(0,CORE.ilerle(y,t)),L=v.cum[v.cum.length-1];")
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok11')
