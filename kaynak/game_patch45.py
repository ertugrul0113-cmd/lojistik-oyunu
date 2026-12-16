# v4.0 Sürükleyicilik: oyuncu "tır gönderdikten sonra beklerken sıkılıyorum" dedi.
# Hız (1×, 3×, ⏩ sonraki olaya atla), ses (WebAudio, dosyasız), kasa sayacı ve uçan para, kutlama penceresi,
# görevler (kısa hedef, ödül itibar), yoldaki tıra karar olayları, rakip patronları (Kenan Akın, Selim Boğazlı),
# yeni oyunda miras borcu (₺480.000, 2. aydan 12 taksit, faizsiz). Arayüz kodu kaynak/v40_surukle.js'te.
# ZOR OYUN: hız ve atla oyun saatinde hiçbir sayıyı değiştirmez. Yol kararlarının beklenen değeri hafif eksidir
# (oyunu zorlaştırır). Görev ödülü küçük itibar. Miras borcu ilk yılı zorlaştırır. Yalnız ilk saat görevlerle yönlendirilir.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# olay dinleyicileri (birden çok): emit önce eski tekli on[e], sonra DINLE
R("const on={};const emit=(e,a)=>{try{on[e]&&on[e](a)}catch(x){console.error(x)}",
  "const on={},DINLE=[];const duy=(e,a)=>{for(const g of DINLE)try{g(e,a)}catch(x){console.error(x)}};const emit=(e,a)=>{try{on[e]&&on[e](a)}catch(x){console.error(x)}duy(e,a);")
# her para hareketi arayüze (uçan para, ses)
R("S.kasa+=m;kasaYaz()}","S.kasa+=m;kasaYaz();duy('para',{m,kat,t})}")
# kasa sayacı akarak artar
R("function kasaYaz(){const k=el('kasa');if(k){","function kasaYaz(){const k=el('kasa');if(k&&window.kasaAnim&&window.kasaAnim(k,S.kasa))return;if(k){")
# yolda bekleme: y.bek={at,d} → araç at anında d dakika durur (d<0 kestirme)
R("function ilr(y,t){const x=","function ilr(y,t){if(y.bek&&t>y.bek.at)t=t<y.bek.at+y.bek.d?y.bek.at:t-y.bek.d;const x=")
R("for(const y of S.yolda)if(y.t0>=0&&t>=y.t0){y.tY-=dk;y.t0-=dk;n++}","for(const y of S.yolda)if(y.t0>=0&&t>=y.t0){y.tY-=dk;y.t0-=dk;if(y.bek)y.bek.at-=dk;if(y.karar){y.karar.at-=dk;y.karar.son-=dk}n++}")
# müşteri seviye atlayınca kutlama
R("if(s1>s0)msg(`${o.n} müşterisi büyüdü","if(s1>s0)duy('musteri',{n:o.n,sv:s1});if(s1>s0)msg(`${o.n} müşterisi büyüdü")
# miras borcu: faizsiz, ilk ay ödeme yok (gun 1 → ilk ay kısmi faiz dalı), sonra 12 taksit
R("for(const k of b.kredi){if(k.gun>=ab){",
  "for(const k of b.kredi){if(k.miras){if(k.gun<ab){const an=k.kalanAy<=1?k.kalan:Math.min(k.kalan,k.taksit);r.push([`Miras borcu taksiti (${k.vade-k.kalanAy+1}/${k.vade})`,an,'kredi',k,an])}continue}if(k.gun>=ab){")
R("baslangicKasa:125000,","baslangicKasa:125000, miras:{borc:480000,ay:12},")
R("baslat(sirket){S=yeniS(sirket);",
  "baslat(sirket){S=yeniS(sirket);{const M=AYAR.miras,b=S.banka;b.kredi.push({id:++b.sonId,ana:M.borc,kalan:M.borc,faiz:0,vade:M.ay,kalanAy:M.ay,taksit:Math.round(M.borc/M.ay),gun:1,miras:1});S.miras=1}")
R("<p>Tekirdağ'da küçük bir kereste tesisi kiraladın. Tomruk alıp kereste üreteceksin, şehirlerden gelen siparişleri kamyonla taşıyıp satacaksın.</p>",
  "<p>Babandan Tekirdağ'daki küçük kereste tesisi kaldı, bir de bankaya borcu. Rakibi Kenan Akın tesisi ucuza almak için batmanı bekliyor. Tomruk al, kereste üret, siparişleri taşı; borcu kapat, büyü.</p>")
R("<dt>Araç</dt><dd>1 kiralık kamyon (Trakya Nakliyat)</dd></dl>",
  "<dt>Araç</dt><dd>1 kiralık kamyon (Trakya Nakliyat)</dd><dt>Miras borcu</dt><dd>₺${f(AYAR.miras.borc)} · 2. aydan ${AYAR.miras.ay} taksit</dd></dl>")
# arayüze açılan yardımcılar
R("const api={HIZ,AYAR,carpan:1,on,T,saat,sure,f,gercek,",
  "const api={HIZ,AYAR,carpan:1,on,T,saat,sure,f,gercek,dinle:g=>DINLE.push(g),yolOde:(m,t)=>hareket(t,-m,'yol'),odul:(m,t)=>hareket(t,m,'diger'),itibarDeg:(n,ne)=>itibarDeg(n,ne),ilr:(y,t)=>ilr(y,t),")
R("KAT:{satis:'Kereste ve sunta satışı',","KAT:{yol:'Yol kararları (ceza, hasar, sapma)',satis:'Kereste ve sunta satışı',")
R("const KRENK={satis:'#5fd0a5',","const KRENK={yol:'#f2a65a',satis:'#5fd0a5',")
# ayarlar: ses, test hızı düğmeleri, seçilen hız
R("const SET={q:2,tit:true,big:false,ipucu:true};","const SET={q:2,tit:true,big:false,ipucu:true,ses:true,test:false,hiz:1};")
R("[['tit','Acil uyarılarda titreşim'],['ipucu','Genel müdür ipuçları']]",
  "[['ses','Ses efektleri'],['tit','Titreşim'],['ipucu','Genel müdür ipuçları'],['test','Test hızı düğmeleri (10×, 20×, 30×)']]")
R("T('Titreşim ve ipuçları',","T('Ses, titreşim ve ipuçları',")
R("saveSet();if(k==='ipucu')gmShow()}","saveSet();if(k==='ipucu')gmShow();if(k==='test')window.testHizGoster&&testHizGoster()}")
# arayüz bloğu {...} içinde: SET ve saveSet yeni modüle açılır
R("requestAnimationFrame(frame);$('#load').style.opacity=0;\n}","requestAnimationFrame(frame);$('#load').style.opacity=0;window.SET=SET;window.saveSet=saveSet;\n}")
# test hızı düğmeleri: 1×'e dönünce yeni hız düğmesi de güncellensin (hizYaz kendisi saniyede bir bakar)
js=open(d+'v40_surukle.js',encoding='utf-8').read()
R("</body>","<script>\n"+js+"\n</script>\n</body>")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch45 tamam')
