# v2.3 kampüs yolları: ana kapıdan gelen iç yol halkası çit kapılarından dışarı uzanır ve bütün üretim binalarına bağlanır.
# Batı ve doğuda (x=±74) ve kuzeyde (z=-50) kampüs çevre yolu; güneyde ana yola (z=48) bağlanır.
# İç halkanın kuzey yolu (z=-26,5) doğuda sunta salonuna, batıda satış ofisine kadar uzanır; batı kolu (x=-46,5) kuzeye,
# mobilya binasına çıkar. Lojistik deposu ve genel merkeze kısa bağlantılar. İleride gelecek üretim binaları bu yolların yanına kurulur.
import os;d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'oyun/tesis.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# çitte yol geçitleri: doğu ve batı z=-26,5, kuzey x=-46,5
R("for(let z=Z0;z<=Z1;z+=2){posts.push([X0,.55,z]);posts.push([X1,.55,z])}",
  "for(let z=Z0;z<=Z1;z+=2){if(Math.abs(z+26.5)>3.2){posts.push([X0,.55,z]);posts.push([X1,.55,z])}}")
R("for(let x=X0;x<=X1;x+=2){posts.push([x,.55,Z0]);", "for(let x=X0;x<=X1;x+=2){if(Math.abs(x+46.5)>3.2)posts.push([x,.55,Z0]);")
R("rails.push([0,y,Z0,X1-X0,.08,.06],[X0,y,(Z0+Z1)/2,.06,.08,Z1-Z0],[X1,y,(Z0+Z1)/2,.06,.08,Z1-Z0],",
  "rails.push([(X0-49.7)/2,y,Z0,-49.7-X0,.08,.06],[(X1-43.3)/2,y,Z0,X1+43.3,.08,.06],[X0,y,(Z0-29.7)/2,.06,.08,-29.7-Z0],[X0,y,(Z1-23.3)/2,.06,.08,Z1+23.3],[X1,y,(Z0-29.7)/2,.06,.08,-29.7-Z0],[X1,y,(Z1-23.3)/2,.06,.08,Z1+23.3],")
R("for(let x=-66;x<=66;x+=6.5){trunks.push", "for(let x=-66;x<=66;x+=6.5)if(Math.abs(x+46.5)>4){trunks.push")
R("nbIc(x,z,6)||Math.abs(x+100)<5||", "nbIc(x,z,6)||Math.abs(x+100)<5||(Math.abs(Math.abs(x)-74)<5&&z>-56&&z<51)||(Math.abs(z+50)<5&&Math.abs(x)<80)||(Math.abs(z+26.5)<5&&Math.abs(x)<82)||(Math.abs(x+46.5)<5&&z<-40&&z>-56)||")
R("// iç yol halkası + giriş/çıkış ağızları", r"""// v2.3 kampüs yolları: iç halkadan çit geçitlerine, çevre yoluna ve üretim binalarına
{const y=.0095;flat(5,101,ASPH,-74,-0.5,y);flat(5,101,ASPH,74,-0.5,y);flat(153,5,ASPH,0,-50,y);
 flat(32,5,ASPH,-63,-26.5,y);flat(20,5,ASPH,64,-26.5,y);flat(3,5,ASPH,77,-26.5,y);
 flat(5,25,ASPH,-46.5,-39,y);flat(5,6,ASPH,-45,-54.5,y);flat(3,4,ASPH,77,26,y);flat(5,5,ASPH,-78.5,34,y);
 const wl=new THREE.MeshBasicMaterial({color:0xffffff}),L=[];for(let z=-50;z<46;z+=3)L.push([-74,.018,z,.14,1,1.4],[74,.018,z,.14,1,1.4]);for(let x=-72;x<72;x+=3)L.push([x,.018,-50,1.4,1,.14]);
 inst(new THREE.PlaneGeometry(1,1).rotateX(-Math.PI/2),wl,L,false);
 for(const[x,z,r]of[[-70,-26.5,0],[70,-26.5,0],[-46.5,-45,1]]){for(const sd of[-1,1]){const p=r?[x+sd*3.1,.9,z]:[x,.9,z+sd*3.1];bx(.35,1.8,.35,WHITE,p[0],p[1],p[2])}}}
// iç yol halkası + giriş/çıkış ağızları""")
open(d+'oyun/tesis.html','w',encoding='utf-8').write(s)
print('tesis_patch16 tamam')
