// Ürün görselleri: her ürün paletin üstünde küçük bir three.js sahnesi; izometrik 3/4 açı, yumuşak ışık, saydam arka plan.
// window.ciz(ad) sahneyi kurar ve çizer. uret.js bunu açıp her ürünün ekran görüntüsünü alır.
const R=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(512,512);
R.outputEncoding=THREE.sRGBEncoding;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.setClearColor(0x000000,0);document.body.appendChild(R.domElement);
const M=(c,o)=>new THREE.MeshStandardMaterial(Object.assign({color:new THREE.Color(c).convertSRGBToLinear(),roughness:.7,metalness:0},o||{}));
function kutu(g,w,h,d,m,x,y,z,ry){const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y+h/2,z);if(ry)b.rotation.y=ry;b.castShadow=b.receiveShadow=true;g.add(b);return b}
function sil(g,r,h,m,x,y,z,yatik,seg){const c=new THREE.Mesh(new THREE.CylinderGeometry(r,r,h,seg||28),m);c.castShadow=c.receiveShadow=true;if(yatik==='x'){c.rotation.z=Math.PI/2;c.position.set(x,y+r,z)}else if(yatik==='z'){c.rotation.x=Math.PI/2;c.position.set(x,y+r,z)}else c.position.set(x,y+h/2,z);g.add(c);return c}
function palet(g){const P=M(0xc8955a,{roughness:.9}),P2=M(0xa8743f,{roughness:.9});
 for(const z of[-.5,0,.5])kutu(g,1.2,.1,.12,P2,0,0,z);for(const x of[-.5,0,.5])kutu(g,.14,.1,1.0,P2,x,.1,0);
 for(let i=0;i<7;i++)kutu(g,1.2,.04,.12,P,0,.2,-.45+i*.15);return .24}
const URUN={
 kereste(g,y){const W=[M(0xe8c48c),M(0xdcb47a),M(0xf0cf98)],B=M(0x2f6fd0,{roughness:.4});
  for(let k=0;k<5;k++)for(let i=0;i<6;i++)kutu(g,1.14,.12,.16,W[(i+k)%3],0,y+k*.125,-.45+i*.18);
  for(const x of[-.35,.35]){kutu(g,.05,.64,1.1,B,x,y-.01,0)}},
 tomruk(g,y){const K=M(0x7a4f2c,{roughness:.95}),U=M(0xe2b97f,{roughness:.8});
  const p=[[-.3,0],[.3,0],[0,.52]];for(const[z,h]of p){const t=sil(g,.28,1.16,K,0,y+h*.9,z,'x');const u=sil(g,.25,.02,U,.59,y+h*.9+.03,z,'x');u.position.x=.585;const u2=u.clone();u2.position.x=-.585;g.add(u2)}},
 sunta(g,y){const S=M(0xd9bc8c,{roughness:.95}),E=M(0xb89662,{roughness:1});for(let i=0;i<9;i++)kutu(g,1.16,.065,.98,i%2?S:E,0,y+i*.068,0)},
 mobilya(g,y){const K=M(0xc49a6c,{roughness:.9}),D=M(0x8a5a35,{roughness:.6}),F=M(0xe9ecef,{roughness:.3,transparent:true,opacity:.55});
  kutu(g,1.1,.35,.95,K,0,y,0);kutu(g,1.1,.28,.95,M(0xb68a5c,{roughness:.9}),0,y+.35,0);
  kutu(g,.5,.62,.42,D,.2,y+.63,.1);kutu(g,.46,.03,.38,M(0x6e4527),.2,y+.95,.1);kutu(g,.04,.12,.02,M(0xd8c3a0,{metalness:.6,roughness:.3}),.2,y+.82,.32)},
 'kagit'(g,y){const P=M(0xf6f7f8,{roughness:.6}),C=M(0x9aa4ae);for(const[x,z]of[[-.27,-.25],[.27,-.25],[-.27,.25],[.27,.25]]){sil(g,.26,.75,P,x,y,z,null,32);sil(g,.07,.76,C,x,y,z)}},
 tekstil(g,y){const C=[M(0x7b4fc9,{roughness:.95}),M(0x9b74df,{roughness:.95}),M(0xe9e3f5,{roughness:.95})];
  for(let k=0;k<3;k++)for(let i=0;i<2;i++){const b=kutu(g,.54,.26,.92,C[(i+k)%3],-.28+i*.56,y+k*.27,0);b.geometry=new THREE.BoxGeometry(.54,.26,.92,1,1,1)}
  kutu(g,1.14,.02,.02,M(0xffffff,{roughness:.3}),0,y+.81,0)},
 ambalaj(g,y){const K=[M(0xc89b62),M(0xb98a52)],T=M(0xd8c9a8);for(let k=0;k<3;k++)for(let i=0;i<2;i++)for(let j=0;j<2;j++){kutu(g,.54,.27,.46,K[(i+j+k)%2],-.28+i*.56,y+k*.28,-.24+j*.48);kutu(g,.1,.005,.46,T,-.28+i*.56,y+k*.28+.27,-.24+j*.48)}},
 seramik(g,y){const K=[M(0xd8c29c),M(0xc9b089)],L=M(0x2f6fd0);for(let k=0;k<4;k++)for(let i=0;i<2;i++){kutu(g,.56,.16,.9,K[(i+k)%2],-.29+i*.58,y+k*.165,0);kutu(g,.3,.06,.005,L,-.29+i*.58,y+k*.165+.05,.452)}},
 gida(g,y){const K=M(0x8fc1ee,{roughness:.5}),S=M(0xffffff,{roughness:.2}),Y=M(0xf2b51d,{roughness:.5}),B=M(0x2f6fd0,{roughness:.5});
  for(let k=0;k<2;k++)for(let i=0;i<2;i++){kutu(g,.54,.3,.9,K,-.28+i*.56,y+k*.31,0)}
  for(let i=0;i<4;i++)for(let j=0;j<3;j++){const x=-.4+i*.27,z=-.3+j*.3;sil(g,.08,.22,S,x,y+.62,z,null,16);sil(g,.055,.05,i%2?Y:B,x,y+.84,z,null,16)}},
 kimya(g,y){const T=M(0xeef2f5,{roughness:.35,transparent:true,opacity:.92}),F=M(0x8a949e,{metalness:.6,roughness:.4}),V=M(0x2f6fd0,{roughness:.4,metalness:.2}),O=M(0xf08c1a,{roughness:.5});
  kutu(g,.62,.62,.62,T,-.25,y,0);for(const h of[.2,.42])kutu(g,.64,.025,.64,F,-.25,y+h,0);for(const x of[-.56,.06])for(const z of[-.31,.31])kutu(g,.03,.64,.03,F,x,y,z);
  kutu(g,.16,.08,.16,M(0x5b636b),-.25,y+.62,0);{const d=kutu(g,.2,.2,.01,O,-.25,y+.26,.316);d.rotation.z=Math.PI/4}
  for(const z of[-.24,.24]){sil(g,.2,.58,V,.33,y,z,null,24);sil(g,.205,.02,M(0x1d4e99),.33,y+.2,z);sil(g,.205,.02,M(0x1d4e99),.33,y+.4,z)}},
 yapi(g,y){const B=M(0xb9bcc0,{roughness:1}),B2=M(0xa9adb2,{roughness:1}),A=M(0xf3f1ea,{roughness:.8}),O=M(0xf08c1a,{roughness:.5});
  for(let k=0;k<3;k++)for(let i=0;i<3;i++){const b=kutu(g,.36,.2,.5,(i+k)%2?B:B2,-.38+i*.38,y+k*.205,-.24);}
  for(let k=0;k<3;k++)for(let i=0;i<3;i++)kutu(g,.36,.2,.4,(i+k)%2?B2:B,-.38+i*.38,y+k*.205,.27);
  for(let i=0;i<5;i++)kutu(g,1.1,.025,.42,A,0,y+.62+i*.03,0);kutu(g,.04,.76,1.0,O,.3,y-.01,0);kutu(g,.04,.76,1.0,O,-.3,y-.01,0)},
 metal(g,y){const P=M(0x9aa3ad,{metalness:.75,roughness:.35}),D=M(0x2f6fd0,{roughness:.4,metalness:.3}),O=M(0xf08c1a,{roughness:.4,metalness:.3});
  for(let k=0;k<3;k++)for(let i=0;i<6;i++)kutu(g,1.16,.08,.08,P,0,y+k*.09,-.4+i*.15);
  for(const x of[-.45,.45])kutu(g,.07,.08,1.0,D,x,y+.27,0);for(const z of[-.36,.36])kutu(g,1.0,.08,.07,O,0,y+.35,z);
  for(const x of[-.45,.45])for(const z of[-.36,.36])kutu(g,.07,.5,.07,D,x,y+.27,z);kutu(g,1.0,.06,.07,O,0,y+.7,.36);kutu(g,1.0,.06,.07,O,0,y+.7,-.36)}
};
window.ciz=ad=>{const sc=new THREE.Scene();sc.add(new THREE.HemisphereLight(0xffffff,0xb8c0c8,.75));
 const l=new THREE.DirectionalLight(0xffffff,.95);l.position.set(2.5,4,3);l.castShadow=true;l.shadow.mapSize.set(1024,1024);l.shadow.radius=4;Object.assign(l.shadow.camera,{left:-2,right:2,top:2,bottom:-2});sc.add(l);
 const l2=new THREE.DirectionalLight(0xdfe8ff,.35);l2.position.set(-3,2,-1);sc.add(l2);
 const zem=new THREE.Mesh(new THREE.PlaneGeometry(6,6),new THREE.ShadowMaterial({opacity:.22}));zem.rotation.x=-Math.PI/2;zem.receiveShadow=true;sc.add(zem);
 const g=new THREE.Group();sc.add(g);const y=palet(g);URUN[ad](g,y);g.rotation.y=-.62;
 const bb=new THREE.Box3().setFromObject(g),mrk=bb.getCenter(new THREE.Vector3()),r=bb.getSize(new THREE.Vector3()).length()/2;
 const cam=new THREE.OrthographicCamera(-r*1.06,r*1.06,r*1.06,-r*1.06,.1,50);cam.position.set(mrk.x+4,mrk.y+3.1,mrk.z+4);cam.lookAt(mrk.x,mrk.y-.02,mrk.z);
 R.render(sc,cam);return true};
window.URUNLER=Object.keys(URUN);
