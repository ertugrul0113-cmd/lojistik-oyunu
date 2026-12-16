# v4.4 Dolar alma, ithal tomruk kalktı.
# - Oyuncu: "ithal tomruk saçma, bir bedelle tomruğu istediğin kadar alabiliyorsun, kaldıralım". Tesis kartındaki düğme,
#   dönem metni ve "fazlası için ithal tomruk" mesajı kalktı; ithalSiparis artık sipariş vermez. Yerli tır sınırı (2) aynı.
#   Eski kayıtta yoldaki ithal tır normal gelir.
# - Dolar al/sat (Banka > Döviz hesabım): alırken ve satarken %1 makas. Dolar giderleri (kimya hammaddesi, sac bobini,
#   gemi navlunu) önce dolar hesabından, yetmeyen kısmı o günkü kurla ₺'den ödenir. Dolar alımı kâr/zarara gider yazılmaz
#   (PLDIS dovizAl); dolar harcanınca gider o günkü kurla ilgili kategoriye yazılır.
#   ZOR OYUN: kur ayda ~%2 artıyor, mevduat da ayda ~%2 net getiriyor; dolar tutmak bedava değil (makas %1+%1, faiz kaybı).
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# --- ithal tomruk kalktı ---
i=s.find("${(()=>{if(!CORE.hazir)return'';const t=CORE.ithalTeklif();");j=s.find('})()}',i)+5;assert i>0 and s.count(s[i:j])==1;s=s[:i]+s[j:]
R(" Fazlası için ithal tomruk.`);return false}"," Biri gelince yenisini sipariş edebilirsin.`);return false}")
R("${n+1===1?' Tomruk ithali de açılır.':n+1===3?' İhracat açılır.':''}","${n+1===3?' İhracat açılır.':''}")
R("ithalSiparis(){const I=AYAR.ithal,t=api.ithalTeklif();","ithalSiparis(){msg('Tomruk ithali kaldırıldı: yerli tedarikçiden sipariş ver');return false;const I=AYAR.ithal,t=api.ithalTeklif();")
# --- dolar hesabı ---
R("const PLDIS={odeme:1,yatirim:1,stok:1,kredi:1,mevduat:1};","const PLDIS={odeme:1,yatirim:1,stok:1,kredi:1,mevduat:1,dovizAl:1};")
R("dovizBoz(e){",
  "dolarAl(m){m=Math.floor(m);if(!(m>0))return false;const tl=Math.round(m*kur('usd')*(1+AYAR.doviz.makas));if(!api.harca(tl,`$${f(m)} alındı (kur ₺${kur('usd').toFixed(2).replace('.',',')}, makas %${AYAR.doviz.makas*100})`,'dovizAl'))return false;S.doviz=S.doviz||{eur:0,usd:0};S.doviz.usd=(S.doviz.usd||0)+m;msg(`$${f(m)} dolar hesabına geçti: −₺${f(tl)}`);kaydet();ciz();return true},\n"
  "  dolarSat(m){S.doviz=S.doviz||{eur:0,usd:0};m=Math.min(Math.floor(m),Math.floor(S.doviz.usd||0));if(m<=0)return false;const tl=Math.round(m*kur('usd')*(1-AYAR.doviz.makas));S.doviz.usd-=m;hareket(`$${f(m)} bozduruldu (kur ₺${kur('usd').toFixed(2).replace('.',',')})`,tl,'dovizAl');msg(`$${f(m)} → ₺${f(tl)}`);kaydet();ciz();return true},\n"
  "  dovizBoz(e){")
# dolar planı: önce hesap, kalanı ₺ (makasli: ₺'den alınan dolara makas eklenir)
R(" const kimMaliyet=()=>",
  " function dolarPlan(usd,makasli){const b=Math.max(0,(S.doviz&&S.doviz.usd)||0),kul=Math.min(b,usd);return{usd,kul,tl:Math.round((usd-kul)*kur('usd')*(1+(makasli?AYAR.doviz.makas:0)))}}\n"
  " function dolarKullan(dp,kat,t){if(!dp.kul)return;S.doviz.usd=+(S.doviz.usd-dp.kul).toFixed(2);pl(kat,-Math.round(dp.kul*kur('usd')));if(t)S.gecmis.unshift({gun:S.gun,t:`${t} · $${f(dp.kul)} dolar hesabından`,m:0,kat})}\n"
  " const kimMaliyet=()=>")
R("const hm=kimMaliyet();S.kasa-=hm;S.toplamGider+=hm;pl('kimya',-hm);",
  "const dp=dolarPlan(AYAR.kimya.usd,0),hm=dp.tl+AYAR.kimya.atik;dolarKullan(dp,'kimya');S.kasa-=hm;S.toplamGider+=hm;pl('kimya',-hm);")
R("if(!api.harca(tk.tl,`Sac bobini ${U.bobin} ton ($${f(tk.usd)}) + nakliye`,'metal'))return false;",
  "{const dp=dolarPlan(tk.usd,1);if(!api.harca(dp.tl+U.nakliye,`Sac bobini ${U.bobin} ton ($${f(tk.usd)}) + nakliye`,'metal'))return false;dolarKullan(dp,'metal','Sac bobini')}")
R("if(!api.harca(tk.gider,`Konteyner navlunu ${u.n} ($${f(u.usd)}) + liman`,'mazot'))return false;",
  "{const dp=dolarPlan(u.usd,0);if(!api.harca(dp.tl+L.thc+L.beyan,`Konteyner navlunu ${u.n} ($${f(u.usd)}) + liman`,'mazot'))return false;dolarKullan(dp,'mazot','Konteyner navlunu')}")
R("const api={HIZ,AYAR,carpan:1,on,T,saat,sure,f,gercek,","const api={HIZ,AYAR,carpan:1,on,T,saat,sure,f,gercek,dolarPlan:(u,m)=>dolarPlan(u,m),")
R("KAT:{yol:'Yol kararları (ceza, hasar, sapma)',","KAT:{dovizAl:'Dolar alım ve satımı',yol:'Yol kararları (ceza, hasar, sapma)',")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch49 tamam')
