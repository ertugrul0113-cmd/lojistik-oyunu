# v3.1 rakip tırları gerçek şubelerinden yürür (2026-12-15):
# - Haritadaki sabit rakip tırları (bütün Türkiye'de dolaşan süs tırları) kalktı. Her rakibin tırları kendi merkezi ile
#   şubeleri arasında ve merkezinden Tekirdağ pazarına gider; dönem büyüdükçe hat başına tır artar. Yeni şube açılınca harita güncellenir.
# - Rakip bir siparişi kapınca tır en yakın şubesinden çıkar.
# - Şube şehrinin harita etiketinde "Akın şubesi" yazar.
# Görsel ve bilgi; oyunu kolaylaştırmaz.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)

R("CORE.on.rakip=r=>{const us=r.id==='a'?'bur':'ist',from=us===r.k?'tek':us;",
  "CORE.on.rakip=r=>{const from=rakipCikis(r.id,r.k);")
R("$('#rivals').addEventListener('click',", r"""var SUBE={};
function rakipSehirler(id){const D=CORE.rakipDurum().d,ev=CORE.AYAR.rakipBuyu.ev[id];return[...new Set([ev,...((D[id]||{}).sube||[])])].filter(k=>C[k])}
function rakipCikis(id,k){const L=rakipSehirler(id).filter(x=>x!==k);if(!L.length)return'tek';let en=L[0],m=1e9;for(const x of L){const l=route(x,k).L;if(l<m){m=l;en=x}}return en}
function rakipFilo(){if(!CORE.hazir)return;const A=CORE.AYAR,D=CORE.rakipDurum().d,key=JSON.stringify(A.rakipler.map(r=>[(D[r.id]||{}).sube,(D[r.id]||{}).donem]));if(key===rakipFilo.k)return;rakipFilo.k=key;
 for(let i=vehicles.length-1;i>=0;i--){const v=vehicles[i];if((v.owner==='a'||v.owner==='b')&&v.loop){if(v.g.parent)v.g.parent.remove(v.g);vehicles.splice(i,1)}}
 for(const k in SUBE)delete SUBE[k];const on=$('#rivals').classList.contains('on');
 for(const r of A.rakipler){const ev=A.rakipBuyu.ev[r.id],L=rakipSehirler(r.id),n=1+((D[r.id]||{}).donem||0),ad=r.ad.split(' ')[0];
  for(const k of L)if(k!==ev)SUBE[k]=(SUBE[k]?SUBE[k]+', ':'')+ad+' şubesi';SUBE[ev]=(SUBE[ev]?SUBE[ev]+', ':'')+ad+' merkezi';
  const hat=[[ev,'tek'],...L.filter(k=>k!==ev).map(k=>[ev,k])];
  for(const[a,b]of hat){if(a===b)continue;const seq=route(a,b).seq;for(let j=0;j<Math.min(n,3);j++){const v=addTruck(r.id,seq,{d:j*7+3*Math.random()});if(v)v.g.visible=on}}}}
setInterval(rakipFilo,3000);
$('#rivals').addEventListener('click',""")
R("sipariş yok · pazar ₺${fmt(d.price)}</small>`:c.n;", "sipariş yok · pazar ₺${fmt(d.price)}${SUBE[c.k]?' · '+SUBE[c.k]:''}</small>`:c.n;")
open(d+'oyun/index.html','w',encoding='utf-8').write(s)
print('game_patch35 tamam')
