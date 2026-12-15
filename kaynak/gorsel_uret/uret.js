// Ürün görsellerini üretir: kaynak/gorsel_uret içinden `node uret.js` (three için ../test/t3/node_modules gerekir).
// Çıktı: kaynak/oyun/gorsel/urun-<ad>.webp (256×256, saydam) ve liste.json. Sonra gh_build.py.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {execFileSync}=require('child_process');
const T=path.join(__dirname,'../test/t3/node_modules/three/build/three.min.js'),OUT=path.join(__dirname,'../oyun/gorsel');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:512,height:512}});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.setContent('<html><body style="margin:0;background:transparent"></body></html>');
 await p.addScriptTag({path:T});await p.addScriptTag({path:path.join(__dirname,'urunler.js')});
 const ad=await p.evaluate(()=>URUNLER);fs.mkdirSync(OUT,{recursive:true});const liste=[];
 for(const a of ad){await p.evaluate(a=>ciz(a),a);const png=path.join(OUT,`_${a}.png`);await (await p.$('canvas')).screenshot({path:png,omitBackground:true});
  execFileSync('python3',['-c',`from PIL import Image;im=Image.open('${png}').convert('RGBA');x0,y0,x1,y1=im.getchannel('A').getbbox();w=max(x1-x0,y1-y0);p=int(w*.04);cx=(x0+x1)//2;cy=(y0+y1)//2;h=w//2+p;sq=Image.new('RGBA',(2*h,2*h),(0,0,0,0));sq.paste(im.crop((cx-h,cy-h,cx+h,cy+h)),(0,0));im=sq.resize((256,256),Image.LANCZOS);im.save('${OUT}/urun-${a}.webp','WEBP',quality=88,method=6)`]);fs.unlinkSync(png);
  liste.push('urun-'+a);console.log(a,fs.statSync(`${OUT}/urun-${a}.webp`).size,'B')}
 fs.writeFileSync(path.join(OUT,'liste.json'),JSON.stringify(liste));console.log('hatalar',errs);await b.close()})();
