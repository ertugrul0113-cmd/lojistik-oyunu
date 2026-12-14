# v1.1: dönüş yükü (başka fabrikaların yükü): şehir kartında ilan ve "Dönüş yüküyle gönder"
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("Bant üretince gönderebilirsin.</p>`;return'<button class=\"go\" data-a=\"send\">Kamyon gönder</button>'}",
  "Bant üretince gönderebilirsin.</p>`;const dt=sel&&CORE.donusTeklif(sel.k,km,CORE.teklif(sel.k,km).a);return'<button class=\"go\" data-a=\"send\">Kamyon gönder</button>'+(dt&&dt.ok?`<button class=\"go sec\" data-a=\"sendd\">Dönüş yüküyle gönder · +₺${fmt(dt.ucret-dt.ek)}</button>`:'')}")
R("<dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot)}</b></dd>`}`}",
  "<dt>Sefer kârı</dt><dd><b>₺${fmt(tk.gelir-tk.mazot)}</b></dd>`}${donusHTML(c,km,tk)}`}\nfunction donusHTML(c,km,tk){const dt=CORE.donusTeklif(c.k,km,tk.a);if(!dt)return'';return`<dt>Dönüş yükü</dt><dd>${dt.o.fab} · ${dt.o.adet} palet<small style=\"display:block;color:var(--mut);font-size:11px\">${dt.ok?`+₺${fmt(dt.ucret)} · dönüşte yüklü −₺${fmt(dt.ek)} · araç ${CORE.sure(dt.bek)} geç boşalır · ilan ${CORE.sure(dt.o.son-CORE.T())} geçerli`:'alamazsın: '+dt.neden}</small></dd>`}")
R("if(a==='send'&&sel){const r=route(HOME.k,sel.k);const km=Math.round(r.L*11.1*1.22);if(CORE.gonder(sel.k,sel.n,km)){",
  "if((a==='send'||a==='sendd')&&sel){const r=route(HOME.k,sel.k);const km=Math.round(r.L*11.1*1.22);if(CORE.gonder(sel.k,sel.n,km,a==='sendd')){")
open(d+'oyun/index.html','w',encoding='utf-8').write(s);print('ok10')
