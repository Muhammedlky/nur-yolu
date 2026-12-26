// Dünya: gökyüzü, ışık, arazi, su, bitki örtüsü, yapılar, gemi
import * as T from '../lib/three.module.min.js';
import {GLTFLoader} from '../lib/ek.js';
import {mergeGeometries} from '../lib/ek.js';
import * as O from './optics.js';export {T,O};
let pend=0;T.DefaultLoadingManager.onStart=()=>pend=1;T.DefaultLoadingManager.onLoad=()=>pend=0;export const texReady=async(ms=9000)=>{const t=performance.now();await new Promise(r=>setTimeout(r,30));while(pend&&performance.now()-t<ms)await new Promise(r=>setTimeout(r,40))};
const TX=new T.TextureLoader(), GL=new GLTFLoader(), cache={};
export const tex=(n,srgb=true)=>{const f=/\./.test(n)?n:n+'.jpg';if(cache[f])return cache[f];const t=TX.load('tex/'+f);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;if(srgb)t.colorSpace=T.SRGBColorSpace;return cache[f]=t};
// modeller: sayı dizileri fark + bayt ayrımıyla dizilip sıkıştırılmıştır (conv/model.mjs)
const ac=async t=>{const s=atob(t),u=new Uint8Array(s.length);for(let i=0;i<u.length;i++)u[i]=s.charCodeAt(i);if(window.DecompressionStream)try{return new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer())}catch{}return (await import('../lib/gz.js')).gunzipSync(u)};
export const glb=n=>cache['g'+n]??=fetch('models/'+n+'.json').then(r=>{if(!r.ok)throw Error(n);return r.json()}).then(async({z,d})=>{const u=await ac(d);for(const [p,c,s] of z){const a=u.slice(p,p+c*s);let q=0;for(let k=0;k<s;k++){let e=0;for(let i=0;i<c;i++)u[p+i*s+k]=e=e+a[q++]&255}}return GL.parseAsync(u.buffer,'')});
O.setDetail(()=>tex('wall'),()=>tex('wall_n',false));O.CAUS.cN.value=null;

// ---- yardımcı matematik ----
export const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)), lerp=(a,b,t)=>a+(b-a)*t, smooth=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
const hash=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s)};
export const noise=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j,a=u*u*(3-2*u),b=v*v*(3-2*v);return lerp(lerp(hash(i,j),hash(i+1,j),a),lerp(hash(i,j+1),hash(i+1,j+1),a),b)};
export const fbm=(x,y,o=4)=>{let s=0,a=.5;for(let i=0;i<o;i++){s+=a*noise(x,y);x*=2.03;y*=2.03;a*=.5}return s};
export const rng=s=>()=>{s=(s*16807)%2147483647;return (s-1)/2147483646};

// ---- gökyüzü ve ışık ön ayarları ----
const P=(top,hor,sun,si,az,el,hs,hg,hi,fog,cl,dark,stars,ex)=>({top,hor,sun,si,az,el,hs,hg,hi,fog,cl,dark,stars,ex});
export const LIGHT={
 dawn :P('#3f74b8','#ffd2a2','#ffc089',3.9, 1.35,.36,'#c3d4ee','#a08a6c',1.9,.0042,.45,.06,.06,1.12),
 day  :P('#2566b8','#bcd9ee','#fff0d8',4.1,-.7,.74,'#b9d6f6','#8f8661',1.45,.003,.48,.0,0,1.0),
 gold :P('#3a66ac','#ffcf9f','#ffb473',4.0,-1.25,.3,'#bccbe8','#ab8c6c',1.95,.0032,.5,.06,0,1.12),
 storm:P('#2b3440','#6d7a84','#c4d0da',.75,-.7,.6,'#93a3b3','#55564f',1.75,.0075,.95,.8,0,1.08),
 night:P('#060d26','#22355f','#a9c3ff',1.25,.5,.75,'#5a79c0','#36406a',2.35,.0045,.18,.55,1,1.15),
 clear:P('#2a72c4','#d8ecf5','#fff3df',4.0,.7,.55,'#c2dcf5','#8f8661',1.4,.0028,.35,.0,0,1.0),
};
const SKT={};const skyTex=n=>SKT[n]??=(()=>{const t=TX.load('tex/sky_'+n+'.jpg');t.wrapS=T.RepeatWrapping;t.minFilter=t.magFilter=T.LinearFilter;t.generateMipmaps=false;t.colorSpace=T.NoColorSpace;return t})();
export const loadSky=(l=Object.keys(LIGHT))=>Promise.all(l.map(n=>new Promise(r=>{if(SKT[n]?.image)return r();SKT[n]=TX.load('tex/sky_'+n+'.jpg',t=>r(),undefined,()=>r());const t=SKT[n];t.wrapS=T.RepeatWrapping;t.minFilter=t.magFilter=T.LinearFilter;t.generateMipmaps=false;t.colorSpace=T.NoColorSpace})));
// Gökyüzü: hacimsel olarak önceden hesaplanmış bulut panoramaları, aralarında yumuşak geçiş
const skyMat=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{top:{value:new T.Color()},hor:{value:new T.Color()},sunC:{value:new T.Color()},sunD:{value:new T.Vector3()},cl:{value:0},dark:{value:0},stars:{value:0},time:{value:0},disc:{value:1},A:{value:null},B:{value:null},mx:{value:0},gain:{value:1}},
 vertexShader:'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.);gl_Position=p.xyww;}',
 fragmentShader:`varying vec3 d;uniform vec3 top,hor,sunC,sunD;uniform float cl,dark,stars,time,disc,mx,gain;uniform sampler2D A,B;
 void main(){vec3 v=normalize(d);vec2 q=vec2(atan(v.x,v.z)/6.2831853+.5+sin(time*.012)*.006,clamp(asin(clamp(v.y,-1.,1.))/1.5707963,.002,.998));vec3 a=texture2D(A,q).rgb,b=texture2D(B,q).rgb;a*=a*2.;b*=b*2.;vec3 c=mix(a,b,mx);
 float s=max(dot(v,sunD),0.);c+=sunC*smoothstep(.9991,.9997,s)*8.*disc*(1.-dark)*(1.-stars);c+=sunC*pow(s,220.)*.55*(1.-dark)*(1.-stars);
 if(stars>.01){float tw=sin(time*1.7+q.x*900.+q.y*700.);c*=1.+.28*tw*step(.5,max(c.r,c.b))*stars;}
 c=mix(hor,c,smoothstep(-.005,.075,v.y));gl_FragColor=vec4(c*gain,1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }`});
export class Sky{
 constructor(R,scene){this.R=R;this.scene=scene;this.dome=new T.Mesh(new T.SphereGeometry(900,48,32),skyMat);this.dome.frustumCulled=false;this.dome.renderOrder=-10;scene.add(this.dome);
  this.sun=new T.DirectionalLight('#fff',3);this.sun.castShadow=true;const c=this.sun.shadow.camera;c.left=c.bottom=-38;c.right=c.top=38;c.near=1;c.far=190;this.sun.shadow.mapSize.set(2048,2048);this.sun.shadow.bias=-.0004;this.sun.shadow.normalBias=.05;scene.add(this.sun,this.sun.target);
  this.hemi=new T.HemisphereLight('#fff','#888',1);scene.add(this.hemi);scene.fog=new T.FogExp2('#fff',.004);this.pm=new T.PMREMGenerator(R);this.es=new T.Scene();this.ed=new T.Mesh(new T.SphereGeometry(50,24,16),skyMat);this.es.add(this.ed);this.cur={...LIGHT.day};this.flash=0;this.u=skyMat.uniforms}
 set(n){this.cur={...LIGHT[n]};this.an=null;this.n=n;const u=this.u;u.A.value=u.B.value=skyTex(n);u.mx.value=0;this.apply(1)}
 to(n,d){const u=this.u;if(u.mx.value>.5)u.A.value=u.B.value;u.B.value=skyTex(n);u.mx.value=0;this.n=n;this.an={a:{...this.cur},b:LIGHT[n],t:0,d,e:0}}
 apply(env){const c=this.cur,u=this.u;u.top.value.set(c.top);u.hor.value.set(c.hor);u.sunC.value.set(c.sun);u.cl.value=c.cl;u.dark.value=c.dark;u.stars.value=c.stars;const ce=Math.cos(c.el);u.sunD.value.set(Math.sin(c.az)*ce,Math.sin(c.el),Math.cos(c.az)*ce);
  this.sun.color.set(c.sun);this.sun.intensity=c.si;this.hemi.color.set(c.hs);this.hemi.groundColor.set(c.hg);this.hemi.intensity=c.hi*.92;this.scene.fog.color.set(c.hor);this.scene.fog.density=c.fog*(c.dark>.5?.9:.72);this.R.toneMappingExposure=c.ex;
  const nt=Math.max(c.dark,c.stars||0);O.NIGHT.value=Math.max(c.stars>.5?c.stars:0,c.dark>.7?.45:0);O.CAUS.cS.value.set(c.sun).multiplyScalar(c.si*.34*(1-nt*.85));this.vC=new T.Color(c.sun).multiplyScalar(c.si*(nt>.5?.11:.24));this.vA=new T.Color(c.hs).multiplyScalar(c.hi*(nt>.5?.032:.075));this.vG=clamp(.3+(1-Math.sin(c.el))*.6+c.fog*14,.3,.85);
  if(env){u.disc.value=0;u.gain.value=1.7;const tm=this.R.toneMapping;this.R.toneMapping=T.NoToneMapping;const rt=this.pm.fromScene(this.es,0,1,100);this.R.toneMapping=tm;this.rt?.dispose();this.rt=rt;this.scene.environment=rt.texture;u.disc.value=1;u.gain.value=1}}
 tick(dt,t,focus,cam){this.u.time.value=t;O.CAUS.cT.value=t;O.REF.frame++;const a=this.an;if(a){a.t+=dt;const k=smooth(0,1,a.t/a.d);this.u.mx.value=k;const A=new T.Color(),B=new T.Color();for(const q in a.b)this.cur[q]=typeof a.b[q]=='string'?'#'+A.set(a.a[q]).lerp(B.set(a.b[q]),k).getHexString():lerp(a.a[q],a.b[q],k);const e=k-a.e>.2||k>=1;if(e)a.e=k;this.apply(e);if(k>=1)this.an=null}
  if(this.flash>0){this.flash=Math.max(0,this.flash-dt*2.5);this.hemi.intensity=this.cur.hi*.92+this.flash*3.5;this.R.toneMappingExposure=this.cur.ex*(1+this.flash*.4)}
  this.dome.position.copy(cam.position);const s=2*38/this.sun.shadow.mapSize.x,fx=Math.round(focus.x/s)*s,fz=Math.round(focus.z/s)*s;this.sun.target.position.set(fx,focus.y,fz);this.sun.position.copy(this.u.sunD.value).multiplyScalar(90).add(this.sun.target.position)}
}

// ---- arazi ----
export function terrain(h,{size=420,seg=220,tint='#9db86a',dry=0,level=-99,tintB='#c9b07a'}={}){
 const g=new T.PlaneGeometry(size,size,seg,seg).rotateX(-Math.PI/2),p=g.attributes.position;
 for(let i=0;i<p.count;i++){let x=p.getX(i),z=p.getZ(i);const k=.45+.55*Math.max(Math.abs(x),Math.abs(z))/(size/2);x*=k;z*=k;p.setXYZ(i,x,h(x,z),z)}g.computeVertexNormals();
 const m=new T.MeshStandardMaterial({roughness:.95,envMapIntensity:.45});
 m.onBeforeCompile=s=>{m.userData.s=s;Object.assign(s.uniforms,{tG:{value:tex('lawn')},tD:{value:tex('ground')},tS:{value:tex('sand')},tC:{value:tex('cliff')},nG:{value:tex('lawn_h',false)},nD:{value:tex('ground_h',false)},nS:{value:tex('sand_h',false)},nC:{value:tex('cliff_h',false)},tint:{value:new T.Color(tint)},tintB:{value:new T.Color(tintB)},dry:{value:dry},lvl:{value:level},kD:FOLD});
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 wP,wN;').replace('#include <begin_vertex>','#include <begin_vertex>\nwP=(modelMatrix*vec4(position,1.)).xyz;wN=normalize(mat3(modelMatrix)*normal);');
  s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 wP,wN;uniform sampler2D tD,tG,tS,tC,nG,nD,nS,nC;vec3 tN;float tH;uniform vec3 tint,tintB;uniform float dry,lvl,kD;
float hh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float nn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);}
const mat2 RO=mat2(.8,.6,-.6,.8);
// iki ölçek + döndürülmüş kopya: tekrar eden desen görünmez
vec3 two(sampler2D t,vec2 p,float s,float k){if(kD<10.)return mix(texture2D(t,p/s).rgb,texture2D(t,p/(s*4.3)+.61).rgb,.42);return mix(mix(texture2D(t,p/s).rgb,texture2D(t,RO*p/(s*1.31)+.37).rgb,k),texture2D(t,p/(s*4.3)+.61).rgb,.3);}
vec3 nh(sampler2D t,vec2 p,float s,float k){vec3 a=texture2D(t,p/s).xyz;if(kD<10.){a.xy=a.xy*2.-1.;return a;}vec3 b=texture2D(t,RO*p/(s*1.31)+.37).xyz;a.xy=a.xy*2.-1.;b.xy=(b.xy*2.-1.)*RO;return mix(a,b,k);}`)
  .replace('#include <map_fragment>',`vec3 gn=normalize(wN);float nz=nn(wP.xz*.045)*.65+nn(wP.xz*.21)*.35;
float kc=smoothstep(.86,.7,gn.y+nz*.08);float ks=clamp(smoothstep(lvl+1.1,lvl+.15,wP.y)+dry*smoothstep(.72-dry*.92,.95-dry*.88,nz),0.,1.)*(1.-kc);
float rk=smoothstep(.35,.65,nn(wP.xz*.31+3.));float dm=nn(wP.xz*.12+7.)*.6+nn(wP.xz*.5)*.4;
vec2 cu=abs(gn.x)>abs(gn.z)?wP.zy:wP.xy;vec3 hG=nh(nG,wP.xz,2.6,rk),hD=nh(nD,wP.xz,3.4,rk),hS=nh(nS,wP.xz,3.,rk),hC=nh(nC,cu,11.,rk*.6);
// yüksekliğe göre karışım: çimen taşların arasından çıkar, kum çukurlara dolar
float wd=smoothstep(-.12,.12,(dm-.6)*1.5+(hD.z-hG.z)*.28)*.88;vec3 hg=mix(hG,hD,wd);
ks=smoothstep(.0,1.,clamp(ks+(ks*(1.-ks))*2.4*(.55-hg.z),0.,1.));float ck=clamp(kc+kc*(1.-kc)*2.4*(hC.z-.5),0.,1.);
vec3 hm=mix(mix(hg,hS,ks),hC,ck);float fr=smoothstep(25.,110.,length(vViewPosition));hm.z=mix(hm.z,.52,fr);tN=hm;tH=hm.z;
vec3 cg=mix(two(tG,wP.xz,2.6,rk)*2.5,two(tD,wP.xz,3.4,rk)*2.3,wd)*tint*mix(.78,1.2,nz),cs=two(tS,wP.xz,3.,rk)*tintB*4.7;
vec3 cc=mix(two(tC,cu,11.,rk*.6),texture2D(tC,RO*cu/53.).rgb*.6+texture2D(tC,cu/131.+.2).rgb*.4,fr*.85)*vec3(1.12,1.06,.98)*mix(.82,1.12,ck>0.?nn(vec2(wP.y*.5,wP.x*.02+wP.z*.02)):.5);
vec3 co=mix(mix(cg,cs,ks),cc,ck);co*=mix(.52,1.22,smoothstep(.08,.8,tH));diffuseColor.rgb*=co*(kD>.5?mix(.86,1.1,nn(wP.xz*.9)):.98);if(wP.y<lvl+.25)diffuseColor.rgb*=mix(.5,1.,smoothstep(lvl-.4,lvl+.25,wP.y));`)
  .replace('#include <normal_fragment_maps>',`float tf=1./(1.+length(vViewPosition)*.018);vec2 tn=tN.xy*mix(1.35,2.,ck)*tf;
vec3 tw=ck>.5?(abs(gn.x)>abs(gn.z)?vec3(0.,tn.y,tn.x):vec3(tn.x,tn.y,0.)):vec3(tn.x,0.,-tn.y);normal=normalize((viewMatrix*vec4(normalize(gn+tw*.8),0.)).xyz);`)
  .replace('#include <roughnessmap_fragment>',`float roughnessFactor=roughness*mix(1.02,.84,smoothstep(.4,1.,tH));if(wP.y<lvl+.5)roughnessFactor*=mix(.35,1.,smoothstep(lvl-.05,lvl+.5,wP.y));`)};

 O.CAUS.cN.value??=tex('water_n',false);O.CAUS.cL.value=-99;O.wet(m);const o=new T.Mesh(g,m);o.receiveShadow=true;return o}

// ---- su ----
export const WAVES=[[.8,.6,.055,.9,.5],[-.45,.89,.085,1.15,.3],[.98,-.2,.13,1.5,.16],[.1,1,.24,2.1,.07]];
export const waveY=(x,z,t,A)=>{let y=0;for(const w of WAVES)y+=w[4]*Math.sin((x*w[0]+z*w[1])*w[2]+t*w[3]);return y*A};
export function water({level=0,size=420,h=null,color='#1d5a60',amp=0,seg=160}={}){
 const g=new T.PlaneGeometry(size,size,seg,seg).rotateX(-Math.PI/2),p=g.attributes.position,a=new Float32Array(p.count);
 for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);if(!h){const k=.18+.82*(Math.max(Math.abs(x),Math.abs(z))/(size/2))**1.5;p.setX(i,x*k);p.setZ(i,z*k)}a[i]=h?clamp((level-h(x,z))/2.2):1}g.setAttribute('dep',new T.BufferAttribute(a,1));
 const m=new T.MeshStandardMaterial({color,roughness:.08,metalness:.0,transparent:!!h,envMapIntensity:1.5});const u=m.userData.u={time:{value:0},amp:{value:amp},off:{value:new T.Vector2()},nW:{value:tex('water_n',false)},rT:{value:null},rM:{value:new T.Matrix4()},rK:{value:0}};
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float dep;varying float vD,vH;varying vec3 wP,wN,wQ;uniform float time,amp;uniform vec2 off;')
  .replace('#include <begin_vertex>',`vec3 transformed=position;vec2 q=position.xz+off;vec2 gr=vec2(0.);float y=0.;${WAVES.map(w=>`{float f=dot(q,vec2(${w[0].toFixed(3)},${w[1].toFixed(3)}))*${w[2].toFixed(3)}+time*${w[3].toFixed(3)};y+=${w[4].toFixed(3)}*sin(f);gr+=vec2(${w[0].toFixed(3)},${w[1].toFixed(3)})*${(w[2]*w[4]).toFixed(5)}*cos(f);}`).join('')}
transformed.y+=y*amp;vH=y;vD=dep;wP=vec3(q.x,transformed.y,q.y);wN=normalize(vec3(-gr.x*amp,1.,-gr.y*amp));wQ=(modelMatrix*vec4(transformed,1.)).xyz;`);
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vD,vH;varying vec3 wP,wN,wQ;uniform float time,amp,rK;uniform sampler2D nW,rT;uniform mat4 rM;')
  .replace('#include <map_fragment>',`float foam=0.;if(amp>.1){float fn=texture2D(nW,wP.xz*.05+time*.01).r*texture2D(nW,wP.xz*.13-time*.02).g;foam=smoothstep(.42,.9,vH+fn*.9)*smoothstep(.2,.5,fn);}else foam=smoothstep(.22,.02,vD)*.35*step(.001,vD);
${h?'diffuseColor.rgb=mix(vec3(.19,.24,.16),mix(diffuseColor.rgb,vec3(.045,.12,.12),.55),smoothstep(.05,.75,vD));':''}diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.85,.9,.92),foam*.75);diffuseColor.a*=${h?'(1.-exp(-vD*2.4))*.96':'1.'};`)
  .replace('#include <normal_fragment_maps>',`vec3 n1=texture2D(nW,wP.xz*.09+vec2(time*.03,time*.02)).xyz*2.-1.,n2=texture2D(nW,wP.xz*.23+vec2(-time*.04,time*.03)).xyz*2.-1.;
normal=normalize((viewMatrix*vec4(normalize(wN+vec3(n1.x+n2.x,0.,n1.y+n2.y)*(amp>.1?.32:.14)),0.)).xyz);`)
  .replace('#include <opaque_fragment>',`if(rK>.5){vec4 rp=rM*vec4(wQ,1.);vec3 wn=normalize(wN+vec3(n1.x+n2.x,0.,n1.y+n2.y)*.22);float ds=length(vViewPosition);vec2 ru=clamp(rp.xy/rp.w+wn.xz*vec2(.11,.16)*(amp>.1?1.:.55)*clamp(6./ds+.25,.25,1.),.002,.998);vec3 rc=min(texture2D(rT,ru).rgb,vec3(6.));float fr=.03+.97*pow(1.-clamp(dot(normalize(vViewPosition),normal),0.,1.),4.2);fr*=(1.-foam*.8);
outgoingLight=(reflectedLight.directDiffuse+reflectedLight.indirectDiffuse)*(1.-fr)+reflectedLight.directSpecular+rc*fr;diffuseColor.a=max(diffuseColor.a,min(1.,fr*1.1)*step(.01,vD));}\n#include <opaque_fragment>`)};
 const o=new T.Mesh(g,m);o.position.y=level;o.receiveShadow=true;o.frustumCulled=false;O.CAUS.cN.value??=tex('water_n',false);O.reflect(o,0,u);const rb=o.onBeforeRender;o.onBeforeRender=(...a)=>{if(!O.REF.busy)O.CAUS.cL.value=o.position.y;rb(...a)};return o}

// kameraya çok yaklaşan yaprak ve hayvanlar noktalanarak saydamlaşır, oyuncu hep görünür
T.ShaderChunk.clipping_planes_fragment+='\n#ifdef NEARF\nfloat nfd=length(vViewPosition);if(nfd<float(NEARF)&&fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))>smoothstep(float(NEARF)*.45,float(NEARF),nfd))discard;\n#endif';
export const nearFade=(m,d)=>{(m.defines??={}).NEARF=d.toFixed(1);return m};
// ---- bitkiler ----
const wind={value:0},windK={value:1};export const setWind=(t,k)=>{wind.value=t;windK.value=k};
let Q=2;export const FOLD={value:16},setQ=v=>{Q=v;FOLD.value=[0,8,16][v]};
const LEAF={ezLeaf_oak:['ez_oak.png','#c3cf96'],ezLeaf_ash:['ez_ash.png','#c8d2a0'],ezLeaf_pine:['ez_pine.png','#cfd8c4'],ezLeaf_aspen:['ez_aspen.png','#cfd3a4'],PalmFrond:[null,'#6d7c40'],Leaves_NormalTree:['Leaves_NormalTree_C.png','#8fae4e'],Leaves_TwistedTree:['Leaves_TwistedTree_C.png','#8aa552'],Leaves:['Leaves.png','#a9c46a'],Grass:['Grass.png','#93ad52'],Flowers:['Flowers.png','#ffffff'],PalmTree_Leaves:[null,'#5d7038']};
const matC={};
function plantMat(n,tint){const k=n+(tint||'');if(matC[k])return matC[k];const b=n.replace(/\.\d+$/,'');let m;if(/^ezBark/.test(b)){const k2='ezb_'+b.slice(7);return matC[k]=new T.MeshStandardMaterial({map:tex(k2),normalMap:tex(k2+'_n',false),color:'#d8ccbd',roughness:.95,envMapIntensity:.45})}if(/^scan_/.test(b)){const r=b.slice(5);return matC[k]=O.wet(new T.MeshStandardMaterial({map:tex(r),normalMap:tex(r+'_n',false),color:tint?new T.Color(tint).lerp(new T.Color('#ffffff'),.55):'#e9dccb',roughness:.92,envMapIntensity:.5}))}if(/^ez_rock/.test(b))return matC[k]=new T.MeshStandardMaterial({map:tex(tint?'cliff':'stone'),color:tint||'#ffffff',roughness:.95,envMapIntensity:.45});
 if(LEAF[b]){const [t,c]=LEAF[b];m=new T.MeshStandardMaterial({map:t?tex(t):null,color:tint&&b!='Flowers'?tint.slice(0,7):c,alphaTest:t?.45:0,side:T.DoubleSide,roughness:.85,envMapIntensity:.5});
  m.onBeforeCompile=s=>{s.uniforms.wt=wind;s.uniforms.wk=windK;s.uniforms.sD=skyMat.uniforms.sunD;s.uniforms.sC=skyMat.uniforms.sunC;s.uniforms.dk=skyMat.uniforms.dark;s.vertexShader='uniform float wt,wk;uniform vec3 sD;varying float vBk;\n'+s.vertexShader.replace('#include <project_vertex>',`vec4 wpp=vec4(transformed,1.);
#ifdef USE_INSTANCING
wpp=instanceMatrix*wpp;vec3 io=instanceMatrix[3].xyz;
#else
vec3 io=vec3(0.);
#endif
float hgt=max(0.,wpp.y-io.y);float sw=(sin(wt*1.6+wpp.x*.35+wpp.z*.3)+.5*sin(wt*3.7+wpp.x*1.3))*wk;wpp.x+=sw*min(hgt,6.)*${b=='Grass'||b=='Flowers'||b=='Leaves'?'.09':'.018'};wpp.z+=sw*min(hgt,6.)*.012;
vBk=pow(max(dot(normalize((modelMatrix*wpp).xyz-cameraPosition),sD),0.),3.);vec4 mvPosition=viewMatrix*modelMatrix*wpp;gl_Position=projectionMatrix*mvPosition;`);
   s.fragmentShader='uniform vec3 sC;uniform float dk;varying float vBk;\n'+s.fragmentShader.replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\nnormal=normalize(mix(normal,(viewMatrix*vec4(0.,1.,0.,0.)).xyz,.6));').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*(.04+sC*vBk*.75*(1.-dk));')}
  if(!/Grass|Flower/.test(b))nearFade(m,4.4);
 }else if(/Rock/.test(b))m=new T.MeshStandardMaterial({map:tex('cliff'),normalMap:tex('cliff_n',false),color:tint||'#cfc3b2',roughness:.95,envMapIntensity:.4});
 else m=new T.MeshStandardMaterial({map:tex('bark'),normalMap:tex('bark_n',false),color:'#b9a48d',roughness:.95,envMapIntensity:.4});
 return matC[k]=m}
const GXYZ=['getX','getY','getZ','getW'],ac16=g=>{const o=new T.BufferGeometry();for(const k in g.attributes){const a=g.attributes[k],n=a.itemSize,f=new Float32Array(a.count*n);for(let i=0;i<a.count;i++)for(let j=0;j<n;j++)f[i*n+j]=a[GXYZ[j]](i);o.setAttribute(k,new T.BufferAttribute(f,n))}if(g.index)o.setIndex(g.index.clone());return o};
let NAT;export async function loadNature(){if(NAT)return;NAT={};for(const g of await Promise.all([glb('nature'),glb('trees'),glb('rocks')])){g.scene.updateMatrixWorld(true);for(const c of (g.scene.children.length==1&&g.scene.children[0].children.length>3?g.scene.children[0]:g.scene).children){const l=[];const b=new T.Box3().setFromObject(c);c.traverse(m=>{if(m.isMesh)l.push([ac16(m.geometry).applyMatrix4(m.matrixWorld),m.material.name||'Bark'])});const by={};for(const [q,n] of l){const z=q;if(!z.index)z.setIndex([...Array(z.attributes.position.count).keys()]);for(const k of Object.keys(z.attributes))if(!/^(position|normal|uv)$/.test(k))z.deleteAttribute(k);if(!z.attributes.uv)z.setAttribute('uv',new T.Float32BufferAttribute(new Float32Array(z.attributes.position.count*2),2));z.morphAttributes={};(by[n]??=[]).push(z)}NAT[c.name]={l:Object.entries(by).map(([n,q])=>[mergeGeometries(q.map(z=>{const o=new T.BufferGeometry();for(const k of ['position','normal','uv']){const t=z.attributes[k],it=k=='uv'?2:3,f=new Float32Array(t.count*it);for(let i=0;i<t.count;i++)for(let j=0;j<it;j++)f[i*it+j]=t.getComponent(i,j);o.setAttribute(k,new T.BufferAttribute(f,it))}o.setIndex(z.index);return o})),n]),h:b.max.y-b.min.y,y:b.min.y}}}for(let i=1;i<4;i++)NAT['PalmTree_'+i]=palmGeo(i)}
// gerçekçi palmiye: kıvrık gövde, yaprakçıklı dallar
function palmGeo(k){const r=rng(k*91+7),H=1,bend=.1+r()*.12,P=t=>new T.Vector3(bend*t*t,t*H*.78,Math.sin(t*2.4+k)*.03);const tp=[],nm=[],uv=[],ix=[];const N=9,V=16;for(let j=0;j<=V;j++){const t=j/V,c=P(t),R=.03*(1-t*.42)+(t<.07?.016*(1-t/.07):0)+(j%2?.0025:0);for(let i=0;i<=N;i++){const a=i/N*6.283;tp.push(c.x+Math.cos(a)*R,c.y,c.z+Math.sin(a)*R);nm.push(Math.cos(a),0,Math.sin(a));uv.push(i/N*1.5,t*9)}}for(let j=0;j<V;j++)for(let i=0;i<N;i++){const a=j*(N+1)+i,b=a+N+1;ix.push(a,b,a+1,a+1,b,b+1)}const mk=(p,n,u,x)=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.setIndex(x);return g};
 const p=[],n=[],u=[],x=[],C=P(1);const F=26;for(let f=0;f<F;f++){const a=f*2.399+r()*.3,up=.95-f/F*1.25+r()*.12,L=.4+r()*.09,ca=Math.cos(a),sa=Math.sin(a);const at=t=>{const o=L*t*(1-.16*t),y=L*(up*t-1.05*t*t);return new T.Vector3(C.x+ca*o,C.y+y,C.z+sa*o)};const M=22;for(let j=1;j<=M;j++){const t=j/M,c=at(t),q=at(Math.min(1,t+.02)).sub(at(t-.02)).normalize(),s=new T.Vector3(-sa,0,ca),l=.105*Math.sin(Math.min(1,t*1.25+.12)*Math.PI*.86)+.012,w=.0085;for(const d of [-1,1]){const e=c.clone().addScaledVector(s,d*l*.8).addScaledVector(q,l*.72);e.y-=l*(.38+.3*r());const i=p.length/3;const A=c.clone().addScaledVector(q,-w),B=c.clone().addScaledVector(q,w),D=c.clone().lerp(e,.5).addScaledVector(q,w*1.1);D.y+=l*.12;for(const v of [A,B,D,e]){p.push(v.x,v.y,v.z);n.push(ca*.35,.85,sa*.35);u.push(0,0)}x.push(i,i+1,i+2,i,i+2,i+3)}if(j<M){const z=at(t+1/M),i=p.length/3;for(const [v,o] of [[c,-.004],[c,.004],[z,-.004],[z,.004]]){p.push(v.x+s.x*o,v.y+.002,v.z+s.z*o);n.push(0,1,0);u.push(0,0)}x.push(i,i+2,i+1,i+1,i+2,i+3)}}}
 return {l:[[mk(tp,nm,uv,ix),'Bark'],[mk(p,n,u,x),'PalmFrond']],h:1.05,y:0}}
// hafif çimen: her öbek 7 kıvrık yaprak
let GG;const grassGeo=()=>{if(GG)return GG;const r=rng(5),pos=[],nor=[],col=[],ix=[];for(let b=0;b<9;b++){const a=r()*6.283,R=r()*.46,h=.5+r()*.5,w=.02+r()*.014,l=.15+r()*.38,cx=Math.cos(a)*R,cz=Math.sin(a)*R,d=r()*6.283,ux=Math.cos(d),uz=Math.sin(d),o=pos.length/3;for(let j=0;j<3;j++){const t=j/2,W=w*(1-t*t),B=l*t*t,y=h*t*(1-.12*t);for(const s of [-1,1]){pos.push(cx+ux*W*s-uz*B,y,cz+uz*W*s+ux*B);nor.push(0,1,0);const k=.36+.85*t;col.push(k*.94,k,k*.8)}}for(let j=0;j<2;j++){const q=o+j*2;ix.push(q,q+1,q+2,q+1,q+3,q+2)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('normal',new T.Float32BufferAttribute(nor,3));g.setAttribute('color',new T.Float32BufferAttribute(col,3));g.setIndex(ix);return GG=g};
export function meadow(l,tint='#8a9f56'){if(Q<2)l=l.filter((_,i)=>i%2==0).map(p=>[p[0],p[1],p[2],p[3]*1.14,p[4]]);const m=plantMat('Grass',tint+'m').clone();m.onBeforeCompile=plantMat('Grass',tint+'m').onBeforeCompile;m.map=null;m.alphaTest=0;m.vertexColors=true;m.color.set(tint);const im=new T.InstancedMesh(grassGeo(),m,l.length),d=new T.Object3D(),c=new T.Color();l.forEach((p,i)=>{d.position.set(p[0],p[1]-.02,p[2]);d.rotation.y=p[4];d.scale.set(p[3]*1.7,p[3],p[3]*1.7);d.updateMatrix();im.setMatrixAt(i,d.matrix);const k=.8+.4*noise(p[0]*.13,p[2]*.13)+.1*Math.sin(i);im.setColorAt(i,c.setRGB(k*(1+.25*noise(p[0]*.05+9,p[2]*.05)),k,k*.85))});im.receiveShadow=true;im.computeBoundingSphere();return im}
// list: [x,y,z,yükseklik,dönüş]
const ALIAS={CommonTree_1:'Ash',CommonTree_3:'Oak',Pine:'Pine',Aspen:'Aspen'},ONE={TwistedTree_1:'OakBig',Bush_Common:'Bush2',Bush_Common_Flowers:'Bush2',Rock_Medium_1:'scan_rock1',Rock_Medium_2:'scan_rock2',Rock_Medium_3:'scan_rock3'};
export function plants(name,list,{shadow=true,tint=null}={}){if(/Rock/.test(name))list=list.map(p=>[p[0],p[1]-.2*p[3],p[2],p[3]*1.18,p[4]]);if(ALIAS[name]){const g=new T.Group(),R=Q>1?46:Q?26:0,nr=[],fr=[];list.forEach(p=>(Math.hypot(p[0],p[2])<R&&nr.length<(Q>1?26:12)?nr:fr).push(p));if(nr.length)g.add(plantsX(ALIAS[name]+'N',nr,{shadow,tint}));if(fr.length)g.add(plantsX(ALIAS[name]+'F',fr,{shadow:shadow&&Q>1,tint}));return g}return plantsX(ONE[name]||name,list,{shadow,tint})}
function plantsX(name,list,{shadow=true,tint=null}={}){const N=NAT[name],g=new T.Group(),d=new T.Object3D();for(const [geo,mn] of N.l){const im=new T.InstancedMesh(geo,plantMat(mn,tint&&!/Bark|Trunk|rock|Flowers/i.test(mn)?tint:/rock/i.test(mn)?tint:null),list.length);list.forEach((p,i)=>{const s=p[3]/N.h;const rk=/^scan_/.test(name),k=((p[4]||0)*7.3)%1;d.position.set(p[0],p[1]-N.y*s*(rk?.75:1)-.03-(rk?p[3]*.16:0),p[2]);d.rotation.set(0,p[4]||0,0);rk?d.scale.set(s*(1.05+k*.6),s*(.62+k*.3),s*(1.25-k*.35)):d.scale.setScalar(s);d.updateMatrix();im.setMatrixAt(i,d.matrix)});im.castShadow=shadow;im.receiveShadow=true;im.computeBoundingSphere();g.add(im)}return g}

// ---- yapılar ----
const W_=m=>{if(!m.userData.wet){m.userData.wet=1;O.wet(m)}return m}; // suya yakın her yüzeyde kostik ışık
export const mats={};const M=(k,o)=>mats[k]??=(m=>k=='dark'?O.glow(m):O.detail(m))(new T.MeshStandardMaterial(o));
const box=(w,h,d,m,x=0,y=0,z=0)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
const uvBox=(w,h,d,s,q=0)=>{const n_=v=>q?Math.max(2,Math.round(v/q)):1,g=new T.BoxGeometry(w,h,d,n_(w),n_(h),n_(d)),u=g.attributes.uv,n=g.attributes.normal;for(let i=0;i<u.count;i++){const a=Math.abs(n.getX(i))>.5?d:w,b=Math.abs(n.getY(i))>.5?d:h;u.setXY(i,u.getX(i)*a/s,u.getY(i)*b/s)}return g};
export const mud=()=>M('mud',{map:tex('wall'),normalMap:tex('wall_n',false),color:'#f0dcc0',roughness:1,envMapIntensity:.4});
// kerpiç duvar: dipte nem ve toz, yukarıdan inen yağmur izleri, güneşte solmuş yamalar
const wallM=()=>mats.duvar??=(()=>{const m=mud().clone();m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 dP;varying vec2 dU;').replace('#include <begin_vertex>','#include <begin_vertex>\ndP=(modelMatrix*vec4(position,1.)).xyz;dU=vec2(uv.y*3.,abs(normal.y));');
 s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 dP;varying vec2 dU;float dh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float dn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(dh(i),dh(i+vec2(1,0)),f.x),mix(dh(i+vec2(0,1)),dh(i+vec2(1,1)),f.x),f.y);}`).replace('#include <map_fragment>',`#include <map_fragment>
{float a=dP.x+dP.z*1.31,q=dn(vec2(a*1.1,dP.y*.9))*.6+dn(vec2(a*3.7,dP.y*2.9))*.4,b=smoothstep(1.25,.0,dU.x+(q-.5)*1.5),st=smoothstep(.5,.85,dn(vec2(a*4.5,dP.y*.22)))*smoothstep(.2,1.6,dU.x);float k=1.-dU.y;diffuseColor.rgb*=mix(.86,1.1,q);diffuseColor.rgb*=mix(vec3(1.),vec3(.56,.5,.45),b*.8*k);diffuseColor.rgb*=1.-st*.2*k;}`)};m.customProgramCacheKey=()=>'duvar';return m})();
export const wood=()=>W_(M('wood',{map:tex('planks'),normalMap:tex('planks_n',false),color:'#c99f6e',roughness:.85,envMapIntensity:.5}));
export const thatch=()=>M('thatch',{map:tex('thatch'),normalMap:tex('thatch_n',false),color:'#dcc08a',roughness:1,side:T.DoubleSide,envMapIntensity:.4});
const dark=()=>M('dark',{color:'#1c130c',roughness:1}),clay=()=>M('clay',{color:'#b0643c',roughness:.8,envMapIntensity:.5});
// duran parçaları malzemesine göre tek parçada birleştirir: 25 çizim yerine 4
export function pack(g){const B=new Map();for(const m of g.children){if(!m.isMesh||Array.isArray(m.material)||m.children.length)return g;const k=m.material.uuid+m.castShadow+m.receiveShadow;B.has(k)?B.get(k).push(m):B.set(k,[m])}const o=new T.Group();for(const L of B.values()){if(L.length<2){o.add(L[0]);continue}const G=L.map(m=>{m.updateMatrix();const q=m.geometry.index?m.geometry.toNonIndexed():m.geometry.clone();for(const n in q.attributes)if(!/^(position|normal|uv)$/.test(n))q.deleteAttribute(n);return q.applyMatrix4(m.matrix)});const g2=mergeGeometries(G);if(!g2)return g;const n=new T.Mesh(g2,L[0].material);n.castShadow=L[0].castShadow;n.receiveShadow=L[0].receiveShadow;o.add(n)}return o}
export function house(w,h,d,r=Math.random){const g=new T.Group();const geo=uvBox(w,h,d,3,Q>1?.7:1.6),p=geo.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),t=clamp(y/h+.5),k=1-.05*t,a=noise(x*.9+y*.7+50,z*.9+y*.4+50)*.035-.012,cx=Math.abs(x)>w/2-.01,cz=Math.abs(z)>d/2-.01,c=cx&&cz?-.07:0;p.setX(i,x*k+(cx?Math.sign(x)*(a+c):0));p.setZ(i,z*k+(cz?Math.sign(z)*(a+c):0))}geo.computeVertexNormals();const b=new T.Mesh(geo,wallM());b.position.y=h/2;b.castShadow=b.receiveShadow=true;g.add(b);
 const pw=.28,ph=.55;for(const [a,c,x,z] of [[w*.96,pw,0,d*.475-pw/2],[w*.96,pw,0,-d*.475+pw/2],[pw,d*.9,w*.475-pw/2,0],[pw,d*.9,-w*.475+pw/2,0]]){const q=new T.Mesh(uvBox(a,ph,c,3),mud());q.position.set(x,h+ph/2-.03,z);q.castShadow=true;g.add(q)}
 for(let x=-w/2+.7;x<w/2-.4;x+=1.15){const l=new T.Mesh(new T.CylinderGeometry(.09,.09,.7,7),wood());l.rotation.x=Math.PI/2;l.position.set(x,h-.35,d/2*.96+.15);l.castShadow=true;g.add(l)}
 g.add(box(1.25,2.1,.12,wood(),-w*.18,1.05,d/2-.0),box(1.6,.2,.3,wood(),-w*.18,2.2,d/2+.02));for(const x of [w*.22,w*.36])if(x<w/2-.4)g.add(box(.5,.6,.1,dark(),x,h*.6,d/2-.02),box(.7,.1,.2,wood(),x,h*.6-.36,d/2+.03));for(const x of [-w*.25,w*.25])g.add(box(.5,.6,.1,dark(),x,h*.6,-d/2*.972),box(.74,.1,.2,wood(),x,h*.6-.36,-d/2*.985));for(const s of [-1,1]){g.add(box(.1,.6,.5,dark(),s*w/2*.972,h*.6,-d*.12),box(.2,.1,.74,wood(),s*w/2*.985,h*.6-.36,-d*.12))}return pack(g)}
export function pot(s=1){const g=new T.LatheGeometry([[.0,0],[.18,0],[.32,.18],[.36,.38],[.26,.6],[.14,.7],[.2,.8],[.17,.8]].map(a=>new T.Vector2(a[0]*s,a[1]*s)),20);const m=new T.Mesh(g,clay());m.material.side=T.DoubleSide;m.castShadow=true;return m}
export function awning(w,d,h=2.5){const g=new T.Group();for(const x of [-1,1])for(const z of [-1,1]){const c=new T.Mesh(new T.CylinderGeometry(.07,.09,h,8),wood());c.position.set(x*w/2,h/2,z*d/2);c.castShadow=true;g.add(c)}const r=new T.Mesh(uvBox(w+.8,.16,d+.8,2.4),thatch());r.position.y=h+.05;r.rotation.x=.07;r.castShadow=true;g.add(r);return g}
export function table(w=1.8,d=.9,h=.78){const g=new T.Group();g.add(box(w,.08,d,wood(),0,h,0));for(const x of [-1,1])for(const z of [-1,1])g.add(box(.09,h,.09,wood(),x*(w/2-.1),h/2,z*(d/2-.1)));return g}
export function log(l=2.6,r=.2){const m=new T.Mesh(new T.CylinderGeometry(r,r*1.1,l,12),[M('barkm',{map:tex('bark'),normalMap:tex('bark_n',false),color:'#b9a48d',roughness:.95}),M('cut',{color:'#d2a66f',roughness:.9}),mats.cut]);m.castShadow=true;return m}
export function lamp(){const g=new T.Group();const b=pot(.35);g.add(b);const f=new T.Mesh(new T.SphereGeometry(.026,10,10),new T.MeshBasicMaterial({color:new T.Color(4,2.3,.8)}));f.scale.y=2.3;f.position.y=.32;g.add(f);const l=new T.PointLight('#ff9d45',9,13,1.8);l.position.y=.6;g.add(l);g.userData.l=l;return g}

// ---- Nuh'un gemisi (hayalî model) ----
export function ark(){const L=46,B=6.4,H=8.2,g=new T.Group(),NS=72,NV=16;
 const w=s=>B*Math.pow(Math.max(0,1-Math.abs(s)**3.2),.55)+.12,k=s=>Math.abs(s)**5*H*.42,top=s=>H+Math.abs(s)**3*2.4,X=s=>s*L/2*(1);
 const pt=(s,v,sd)=>new T.Vector3(X(s)+Math.sign(s)*Math.abs(s)**6*v*2.2,lerp(k(s),top(s),Math.pow(v,1.25)),sd*w(s)*Math.pow(Math.sin(v*Math.PI/2),.62));
 const pos=[],uv=[],idx=[];for(const sd of [-1,1])for(let j=0;j<=NV;j++)for(let i=0;i<=NS;i++){const s=i/NS*2-1,p=pt(s,j/NV,sd);pos.push(p.x,p.y,p.z);uv.push(s*L/9,j/NV*3.2)}
 const R=(NS+1);for(let j=0;j<NV;j++)for(const o of [0,1]){const b=o*R*(NV+1);for(let i=0;i<NS;i++){const a=b+j*R+i,c=a+R;if(o)idx.push(a,a+1,c,a+1,c+1,c);else idx.push(a,c,a+1,a+1,c,c+1)}}
 const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2));geo.setIndex(idx);geo.computeVertexNormals();
 const hm=new T.MeshStandardMaterial({map:tex('planks'),normalMap:tex('planks_n',false),color:'#a9794c',roughness:.8,side:T.DoubleSide,envMapIntensity:.5});const hull=new T.Mesh(geo,hm);hull.castShadow=hull.receiveShadow=true;g.add(hull);
 const ribs=new T.Group(),rg0=[];for(let i=1;i<18;i++){const s=i/18*2-1;for(const sd of [-1,1]){const c=new T.CatmullRomCurve3([0,.12,.3,.5,.75,1.04].map(v=>pt(s*.97,v,sd).multiply(new T.Vector3(1,1,.97))));rg0.push(new T.TubeGeometry(c,12,.2,6))}}{const m=new T.Mesh(mergeGeometries(rg0),wood());m.castShadow=true;ribs.add(m)}
 const kc=new T.CatmullRomCurve3(Array.from({length:21},(_,i)=>{const s=(i/10-1);return new T.Vector3(X(s)+Math.sign(s)*Math.abs(s)**6*(Math.abs(s)>.99?2.4:0),k(s)-.1,0)}));const keel=new T.Mesh(new T.TubeGeometry(kc,60,.34,8),wood());keel.castShadow=true;g.add(ribs,keel);
 for(const v of [.55,.8,1])for(const sd of [-1,1]){const c=new T.CatmullRomCurve3(Array.from({length:31},(_,i)=>pt((i/15-1)*.995,v,sd)));const m=new T.Mesh(new T.TubeGeometry(c,70,v==1?.22:.13,6),wood());m.castShadow=true;m.userData.v=v;ribs.add(m);m.userData.wale=1}
 const deck=new T.Group();const ds=new T.Shape();for(let i=0;i<=40;i++){const s=(i/20-1)*.98,z=w(s)*.96;i?ds.lineTo(X(s),z):ds.moveTo(X(s),z)}for(let i=40;i>=0;i--){const s=(i/20-1)*.98;ds.lineTo(X(s),-w(s)*.96)}const dg=new T.ShapeGeometry(ds);const du=dg.attributes.uv;for(let i=0;i<du.count;i++)du.setXY(i,du.getX(i)/5,du.getY(i)/5);const dm=new T.Mesh(dg,M('deck',{map:tex('planks'),normalMap:tex('planks_n',false),color:'#c79c69',roughness:.9,side:T.DoubleSide}));dm.rotation.x=-Math.PI/2;dm.position.y=H-1.1;dm.receiveShadow=true;deck.add(dm);
 const cab=new T.Group();const cw=24,cd=7.4,ch=3.4,by=H-1.1;const cb=new T.Mesh(uvBox(cw,ch,cd,4),wood());cb.position.y=by+ch/2;cb.castShadow=cb.receiveShadow=true;cab.add(cb);for(let x=-10;x<=10;x+=2.5)for(const z of [-1,1])cab.add(box(1,.8,.1,dark(),x,by+ch*.62,z*cd/2),box(1.3,.12,.24,wood(),x,by+ch*.62-.5,z*(cd/2+.05)));
 const rf=new T.Shape();rf.moveTo(-cd/2-.9,0);rf.lineTo(0,2.3);rf.lineTo(cd/2+.9,0);rf.lineTo(cd/2+.9,-.25);rf.lineTo(0,2.0);rf.lineTo(-cd/2-.9,-.25);const rg=new T.ExtrudeGeometry(rf,{depth:cw+1.6,bevelEnabled:false});const ru=rg.attributes.uv;for(let i=0;i<ru.count;i++)ru.setXY(i,ru.getX(i)/4,ru.getY(i)/4);const roof=new T.Mesh(rg,thatch());roof.rotation.y=Math.PI/2;roof.position.set(-(cw+1.6)/2,by+ch,0);roof.castShadow=true;cab.add(roof);
 g.add(deck,cab);
 const sc=new T.Group(),sg=[];for(let i=-3;i<=3;i++)for(const z of [-1,1]){const q=new T.CylinderGeometry(.13,.16,7.2,7);q.rotateX(-z*.26);q.translate(i*5.6,3,z*8.1);sg.push(q)}{const p=new T.Mesh(mergeGeometries(sg),wood());p.castShadow=true;sc.add(p)}g.add(sc);
 const ramp=new T.Mesh(uvBox(3.6,.22,12.5,3),wood());ramp.position.set(0,H/2-1.1,B+4.9);ramp.rotation.x=.56;ramp.castShadow=ramp.receiveShadow=true;g.add(ramp);
 const total=idx.length;g.userData={L,B,H,scaf:sc,ramp,stage(v){geo.setDrawRange(0,Math.floor(clamp(v/.72)*NV)*NS*12);ribs.children.forEach(m=>{if(m.userData.wale)m.visible=v/.72>=m.userData.v});deck.visible=v>.72;cab.visible=v>.9;ramp.visible=v>=1}};g.userData.stage(0);return g}
export function logs(list,l=4.6,r=.2){const g=new T.CylinderGeometry(r,r*1.1,l,10);const ref=log();const im=new T.InstancedMesh(g,ref.material,list.length),d=new T.Object3D();list.forEach(([x,y,z,a],i)=>{d.position.set(x,y,z);d.rotation.set(0,a,Math.PI/2);d.updateMatrix();im.setMatrixAt(i,d.matrix)});im.castShadow=im.receiveShadow=true;im.computeBoundingSphere();return im}
// yağmur
export function rain(n=2600){const p=new Float32Array(n*6);for(let i=0;i<n;i++){const x=(Math.random()-.5)*50,y=Math.random()*26,z=(Math.random()-.5)*50;p.set([x,y,z,x+.06,y+.75,z],i*6)}const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));const m=new T.LineBasicMaterial({color:'#c9d8e6',transparent:true,opacity:0,depthWrite:false});const o=new T.LineSegments(g,m);o.frustumCulled=false;o.userData={k:0,tick(dt,c){m.opacity+=(o.userData.k*.42-m.opacity)*Math.min(1,dt*1.5);o.visible=m.opacity>.01;if(!o.visible)return;for(let i=0;i<n;i++){let y=p[i*6+1]-dt*24;if(y<-6)y+=26;p[i*6+1]=y;p[i*6+4]=y+.75}g.attributes.position.needsUpdate=true;o.position.set(c.x,c.y-6,c.z)}};return o}
