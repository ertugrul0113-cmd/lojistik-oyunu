# v3.5 depo dolma uyarısı: ortak depo %80, %90 ve %100'e varınca acil bildirim; içinde ne var, en çok yer kaplayan ürün,
#  çıkış yolları (bandı durdur, siparişe gönder, keresteyi pazara sat, depoyu büyüt). Doluluk sürerse 3 günde bir yinelenir,
#  %75 altına inince sıfırlanır. Yönetim > Depo kartında ürün ürün doluluk. Bildirime dokununca Yönetim açılır.
#  Ayrıca: metal sac uyarısı artık "tomruk parası yok" başlığıyla değil kendi başlığıyla gelir (on.kilit nesne alır).
#  Uyarı ikinci üretim hattı (sunta, gıda, tekstil, kimya, yapı, metal) kurulunca başlar; yalnız keresteyken depo zaten sık dolar.
#  ZOR OYUN: oyunu kolaylaştırmaz, yalnız durumu görünür yapar; kararı ve bedeli oyuncunun.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
R(" function kilitUyari(){", r""" const depoDagilim=()=>[['kereste',S.depo||0],['sunta',S.sunta||0],['mobilya',S.mob||0],['gıda',S.gida||0],['tekstil',S.tekstil||0],['kimya',S.kimya||0],['yapı',S.yapi||0],['metal',S.metal||0]].filter(x=>x[1]>0).sort((a,b)=>b[1]-a[1]);
 function depoUyari(gunluk){const kap=AYAR.depoKap,dol=depoTop(),r=kap?dol/kap:0,d=ZG().d;
  if(!(S.suntaHat||S.gidaHat||S.tekHat||S.kimHat||S.yapiHat||S.metHat))return; // yalnız kereste varken küçük depo hep dolar, uyarı ikinci hatla başlar
  if(r<.75){S.depoUyK=0;return}const k=r>=1?100:r>=.9?90:r>=.8?80:0;if(!k)return;
  if(!(k>(S.depoUyK||0)||(gunluk&&d-(S.depoUyGun||0)>=3)))return;S.depoUyK=k;S.depoUyGun=d;
  const L=depoDagilim(),en=L[0],ic=L.slice(0,4).map(x=>`${x[0]} ${x[1]}`).join(', ');
  emit('kilit',{t:k>=100?'Depo dolu: bantlar duruyor':`Depo %${Math.round(r*100)} dolu`,go:'yonetim',
   s:`Ortak depo ${dol} / ${kap} palet. İçinde: ${ic}.${en?` En çok yer kaplayan ${en[0]} (%${Math.round(en[1]/dol*100)}).`:''} ${k>=100?'Depo dolunca bütün bantlar durur.':'Dolunca bütün bantlar durur.'} Çıkış: satamadığın ürünün bandını durdur (Yönetim), bekleyen siparişlere araç gönder, keresteyi pazara sat ya da depoyu büyüt.`})}
 function kilitUyari(){""")
R("tekstilGun();metalGun();kilitUyari();", "tekstilGun();metalGun();kilitUyari();depoUyari(1);")
R("   {const a=depoAylik();if(a)pl('kira',-a*dm/(AYAR.ayGun*1440))}", "   {const a=depoAylik();if(a)pl('kira',-a*dm/(AYAR.ayGun*1440))}\n   depoUyari(0);")
# metal sac uyarısı kendi başlığıyla
R("emit('kilit',`Dikkat: sahada ${S.sac||0} ton sac var,", "emit('kilit',{t:'Metal bandı duracak: sac bitiyor',go:'yonetim',s:`Dikkat: sahada ${S.sac||0} ton sac var,")
R("Yönetim > Metal hattı'ndan sac bobini al.`)}", "Yönetim > Metal hattı'ndan sac bobini al.`})}")
R("on.kilit=m=>{notify({t:'Bant duracak: tomruk parası yok',s:m,u:1,go:()=>goScr('banka')})};",
  "on.kilit=m=>{const o=typeof m==='string'?{t:'Bant duracak: tomruk parası yok',s:m,go:'banka'}:m;notify({t:o.t,s:o.s,u:1,go:()=>goScr(o.go||'banka')})};")
# depo kartında ürün ürün doluluk
R("<dd class=\"${yuz>=90?'dn':''}\">${dol} / ${AYAR.depoKap} palet · %${yuz}</dd>",
  "<dd class=\"${yuz>=90?'dn':''}\">${dol} / ${AYAR.depoKap} palet · %${yuz}</dd>${dol?`<dt>İçinde</dt><dd>${depoDagilim().map(x=>`${x[0]} ${x[1]}`).join(' · ')}</dd>`:''}")
R("  sacTeklif:()=>sacTeklif(),", "  sacTeklif:()=>sacTeklif(),\n  depoDagilim:()=>depoDagilim(),depoUyari:g=>depoUyari(g),")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch43 tamam')
