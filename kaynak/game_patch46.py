# v4.1 Oyuncu notları: genel müdür tanıtımı kalktı; çekler görünür; çek vadesi kısaldı.
# - Genel müdürün 10 adımlık tanıtımı başlamaz (görevlerdeki öğretici adımlar yeterli). Tek seferlik açıklamalar
#   (ilk rakip teklifi, dönem ipucu) kalır. Ayarlar'daki "İpuçlarını baştan başlat" kalktı.
# - Çekli sipariş bitince teslim mesajı "ödendi" yerine "ÇEK alındı" der; kalıcı bildirim (Banka'ya gider), uçan "📄 çek",
#   vadede tahsil ya da karşılıksız bildirimi. Arayüz kodu v40_surukle.js'te (duy 'cek', 'cekSon').
# - Vade: normal çek 30 → 10 gün, prim %8 → %4; müteahhit (yapı) çeki 60 → 20 gün, prim %10 → %6.
#   ZOR OYUN: para daha erken gelir (kolaylaştırır), ama çekli siparişin fiyat primi de yarıya indi.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R("const gmBasla=()=>{const S=CORE.S();gmStart(S&&S.gi!=null?S.gi:0)};","const gmBasla=()=>{gmStart(GM.length)};")
R("+T('Deneme','<p>Genel müdürün ilk oturum ipuçlarını baştan izle.</p><button class=\"btn\" data-a=\"gmreset\">İpuçlarını baştan başlat</button>')","")
R("cek:{olasilik:.3,vadeGun:30,prim:1.08,","cek:{olasilik:.3,vadeGun:10,prim:1.04,")
R("cekOran:.6,cekVade:60,cekPrim:1.1,","cekOran:.6,cekVade:20,cekPrim:1.06,")
R("y.sipOdendi=so.birikim;","y.sipOdendi=so.birikim;y.sipCek=so.cek&&!so.ihr?so.cek.vade:0;")
R("sipariş tamamlandı, +₺${f(y.sipOdendi)} ödendi`",
  "sipariş tamamlandı, ${y.sipCek?`₺${f(y.sipOdendi)} ÇEK alındı (${y.sipCek} gün vadeli, kasaya vadede girer; Banka'da kırdırılabilir)`:`+₺${f(y.sipOdendi)} ödendi`}`")
R("S.cekler=[...(S.cekler||[]),c];","S.cekler=[...(S.cekler||[]),c];duy('cek',c);")
R("c.son=1;if(c.kirdi)msg(`${c.kim} çeki vadesinde ödendi","c.son=1;duy('cekSon',{c,ok:1});if(c.kirdi)msg(`${c.kim} çeki vadesinde ödendi")
R("else{c.durum='karsiliksiz';c.takip=t+C.takipGun*1440;","else{c.durum='karsiliksiz';c.takip=t+C.takipGun*1440;duy('cekSon',{c,ok:0});")
R("(y.sipOdendi?`sipariş tamamlandı · ödeme alındı`:","(y.sipOdendi?(y.sipCek?`sipariş tamamlandı · ₺${fmt(y.sipOdendi)} çek alındı, ${y.sipCek} gün vadeli`:`sipariş tamamlandı · ₺${fmt(y.sipOdendi)} kasaya girdi`):")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch46 tamam')
