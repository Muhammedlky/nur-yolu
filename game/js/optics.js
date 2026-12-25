// Işık ve yüzey teknikleri: deri altı ışık saçılması, düzlemsel yansıma, su kostikleri, hacimsel sis
import * as T from '../lib/three.module.min.js';import {Pass,FullScreenQuad} from '../lib/postprocessing/Pass.js';
// ---- subsurface scattering: deri (SSS) ve ışık geçiren ince yüzeyler (TRL: yelken, çadır, yaprak) ----
const RD='reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );',LP=T.ShaderChunk.lights_physical_pars_fragment;
T.ShaderChunk.lights_physical_pars_fragment=LP.replace(RD,`#if defined(SSS)
 float sN=dot(geometryNormal,directLight.direction);vec3 sw=vec3(.42,.17,.09);vec3 sd=max((sN+sw)/((1.+sw)*(1.+sw)),0.);sd=mix(vec3(dotNL),sd,.85);
 float sb=pow(saturate(dot(-normalize(directLight.direction+geometryNormal*.35),geometryViewDir)),5.)*.55;
 reflectedLight.directDiffuse+=(sd+sb*vec3(1.,.32,.18))*directLight.color*BRDF_Lambert(material.diffuseColor);
#elif defined(TRL)
 float tb=saturate(-dot(geometryNormal,directLight.direction));reflectedLight.directDiffuse+=(irradiance+tb*directLight.color*vec3(float(TRL))*mix(vec3(1.),material.diffuseColor*1.6,.6))*BRDF_Lambert(material.diffuseColor);
#else
 ${RD}
#endif`);
export const skin=m=>{(m.defines??={}).SSS=1;m.needsUpdate=true;return m},thin=(m,k=.6)=>{(m.defines??={}).TRL=k.toFixed(2);m.needsUpdate=true;return m};
// ---- yüksekliğe bağlı sis: çukurlarda yoğun, tepelerde ince; güneşe doğru aydınlanır ----
export const FOG={fgY:{value:0},fgD:{value:new T.Vector3(0,1,0)},fgC:{value:new T.Color()},fgK:{value:0}};
T.ShaderChunk.fog_pars_vertex=T.ShaderChunk.fog_pars_vertex.replace('varying float vFogDepth;','varying float vFogDepth;varying vec3 vFogW;');
T.ShaderChunk.fog_vertex=T.ShaderChunk.fog_vertex.replace('vFogDepth = - mvPosition.z;','vFogDepth = - mvPosition.z;vFogW=(vec4(mvPosition.xyz,0.)*viewMatrix).xyz;');
T.ShaderChunk.fog_pars_fragment=T.ShaderChunk.fog_pars_fragment.replace('varying float vFogDepth;','varying float vFogDepth;varying vec3 vFogW;');
T.ShaderChunk.fog_fragment=T.ShaderChunk.fog_fragment.replace('gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );',`{float dY=vFogW.y,y0=cameraPosition.y,H=.085;float q=abs(dY)<.02?1.:(1.-exp(-H*dY))/(H*dY);float hd=exp(-H*max(y0,-6.))*q;fogFactor=1.-exp(-fogDensity*fogDensity*vFogDepth*vFogDepth-fogDensity*vFogDepth*.3*clamp(hd,0.,2.2));gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,clamp(fogFactor,0.,1.));}`);
// ---- su kostikleri ----
export const CAUS={cT:{value:0},cL:{value:-99},cS:{value:new T.Color()},cN:{value:null}};
export const CGLSL=`uniform float cT,cL;uniform vec3 cS;uniform sampler2D cN;
vec3 caustic(vec3 p){float d=cL-p.y;float on=smoothstep(.02,.22,d)*exp(-max(d,0.)*.42)+(1.-smoothstep(0.,.45,-d))*step(d,0.)*.2;if(on<.004)return vec3(0.);vec2 u=p.xz+p.y*.3;float a=0.;vec3 r;for(int i=0;i<3;i++){float o=float(i)*.0013;float x=texture2D(cN,u*.075+vec2(cT*.035,cT*.021)+o).r,y=texture2D(cN,u*.098-vec2(cT*.029,-cT*.033)+o).g,k=1.-abs(x-y)*5.5;float v=pow(clamp(k,0.,1.),7.);if(i==0)r.r=v;else if(i==1)r.g=v;else r.b=v;}return r*on*cS;}`;
export function wet(m){const o=m.onBeforeCompile;m.onBeforeCompile=(s,R)=>{o?.call(m,s,R);Object.assign(s.uniforms,CAUS);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 cW;').replace('#include <project_vertex>',`#include <project_vertex>
{vec4 cw=vec4(transformed,1.);
#ifdef USE_INSTANCING
cw=instanceMatrix*cw;
#endif
cW=(modelMatrix*cw).xyz;}`);s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 cW;\n'+CGLSL).replace('#include <opaque_fragment>','outgoingLight+=diffuseColor.rgb*caustic(cW)*3.4;\n#include <opaque_fragment>')};m.customProgramCacheKey=()=>'wet'+(o?o.toString().length:0);return m}
// ---- planar reflection: su, dünyayı aynalı kamerayla yansıtır ----
export const REF={q:2,frame:0};
export function reflect(mesh,level,u){const rt=new T.WebGLRenderTarget(8,8,{type:T.HalfFloatType,samples:0}),vc=new T.PerspectiveCamera(),M=u.rM.value;u.rT.value=rt.texture;let busy=false,last=-1;const pl=new T.Plane(),cp=new T.Vector4(),q=new T.Vector4(),sz=new T.Vector2();mesh.userData.free=()=>rt.dispose();
 mesh.onBeforeRender=(R,scene,cam)=>{if(busy||cam===vc||!cam.isPerspectiveCamera||last===REF.frame||REF.busy||(REF.q==1&&last>=0&&REF.frame-last<(REF.ev||2)))return;last=REF.frame;if(!REF.q){u.rK.value=0;return}const y=mesh.position.y+level;if(cam.getWorldPosition(new T.Vector3()).y<y+.05){u.rK.value=0;return}
  const S=REF.q>1?.5:.34;R.getDrawingBufferSize(sz);const w=Math.max(64,sz.x*S|0),h=Math.max(64,sz.y*S|0);if(rt.width!=w||rt.height!=h)rt.setSize(w,h);
  cam.updateMatrixWorld();const E=cam.matrixWorld,F=new T.Matrix4().set(1,0,0,0, 0,-1,0,2*y, 0,0,1,0, 0,0,0,1),flip=new T.Matrix4().makeScale(1,-1,1);vc.matrixAutoUpdate=false;vc.matrixWorldAutoUpdate=false;vc.matrixWorld.copy(F).multiply(E).multiply(flip);vc.matrixWorldInverse.copy(vc.matrixWorld).invert();vc.position.setFromMatrixPosition(vc.matrixWorld);vc.projectionMatrix.copy(cam.projectionMatrix);vc.projectionMatrixInverse.copy(cam.projectionMatrixInverse);vc.near=cam.near;vc.far=cam.far;
  M.set(.5,0,0,.5, 0,.5,0,.5, 0,0,.5,.5, 0,0,0,1).multiply(vc.projectionMatrix).multiply(vc.matrixWorldInverse);
  pl.set(new T.Vector3(0,1,0),-(y-.06)).applyMatrix4(vc.matrixWorldInverse);cp.set(pl.normal.x,pl.normal.y,pl.normal.z,pl.constant);const P=vc.projectionMatrix;q.x=(Math.sign(cp.x)+P.elements[8])/P.elements[0];q.y=(Math.sign(cp.y)+P.elements[9])/P.elements[5];q.z=-1;q.w=(1+P.elements[10])/P.elements[14];cp.multiplyScalar(2/cp.dot(q));P.elements[2]=cp.x;P.elements[6]=cp.y;P.elements[10]=cp.z+1;P.elements[14]=cp.w;
  const hid=[];scene.traverseVisible(o=>{if(o===mesh||o.userData.noRef||o.isPoints)hid.push(o)});hid.forEach(o=>o.visible=false);const ct=R.getRenderTarget(),sa=R.shadowMap.autoUpdate,xa=R.autoClear;busy=REF.busy=true;R.shadowMap.autoUpdate=false;R.autoClear=true;R.setRenderTarget(rt);R.clear();R.render(scene,vc);R.setRenderTarget(ct);R.shadowMap.autoUpdate=sa;R.autoClear=xa;busy=REF.busy=false;hid.forEach(o=>o.visible=true);u.rK.value=1}}
// ---- hacimsel sis: gölge haritası içinden ışın yürütme (yarım çözünürlük) ----
const VS='varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
export class VolFog extends Pass{constructor(cam,sun,depth){super();this.cam=cam;this.sun=sun;this.depth=depth;this.rt=new T.WebGLRenderTarget(8,8,{type:T.HalfFloatType});this.rt2=this.rt.clone();this.gain=1;
 this.m=new T.ShaderMaterial({vertexShader:VS,uniforms:{tD:{value:null},iP:{value:new T.Matrix4()},iV:{value:new T.Matrix4()},sM:{value:null},sMx:{value:new T.Matrix4()},L:{value:new T.Vector3()},C:{value:new T.Color()},A:{value:new T.Color()},E:{value:new T.Vector3()},t:{value:0},g:{value:1},y0:{value:0}},fragmentShader:`varying vec2 vUv;uniform sampler2D tD,sM;uniform mat4 iP,iV,sMx;uniform vec3 L,C,A,E;uniform float t,g,y0;
#include <packing>
float h1(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
void main(){float d=texture2D(tD,vUv).x;vec4 v=iP*vec4(vUv*2.-1.,d*2.-1.,1.);v/=v.w;vec3 w=(iV*vec4(v.xyz,1.)).xyz,r=w-E;float D=min(length(r),75.);r=normalize(r);float mu=dot(r,L),ph=.35+1.5*pow(max(mu,0.),6.)+.5*max(mu,0.);const int N=16;float st=D/float(N),j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))),T_=1.;vec3 a=vec3(0.);
for(int i=0;i<N;i++){vec3 p=E+r*(float(i)+j)*st;float den=.0085*exp(-max(p.y-y0,0.)*.13)*(.35+1.3*n3(p*.11+vec3(t*.12,-t*.03,t*.07)))*g;vec4 q=sMx*vec4(p,1.);float s=1.;if(all(greaterThan(q.xyz,vec3(0.)))&&all(lessThan(q.xyz,vec3(1.)))){vec2 em=min(q.xy,1.-q.xy);s=mix(1.,step(q.z-.0012,unpackRGBAToDepth(texture2D(sM,q.xy))),smoothstep(0.,.3,min(em.x,em.y))*.85);}float ab=exp(-den*st);a+=T_*(1.-ab)*(C*s*ph+A);T_*=ab;}gl_FragColor=vec4(a,T_);}`});
 this.b=new T.ShaderMaterial({vertexShader:VS,uniforms:{t0:{value:null},px:{value:new T.Vector2()}},fragmentShader:'varying vec2 vUv;uniform sampler2D t0;uniform vec2 px;void main(){vec4 s=vec4(0.);float w=0.;for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++){float k=exp(-float(x*x+y*y)*.28);s+=texture2D(t0,vUv+vec2(x,y)*px)*k;w+=k;}gl_FragColor=s/w;}'});
 this.c=new T.ShaderMaterial({vertexShader:VS,uniforms:{t0:{value:null},t1:{value:null}},fragmentShader:'varying vec2 vUv;uniform sampler2D t0,t1;void main(){vec4 a=texture2D(t0,vUv),v=texture2D(t1,vUv);gl_FragColor=vec4(a.rgb*v.a+v.rgb,a.a);}'});this.f=new FullScreenQuad(this.m)}
 setSize(w,h){const s=.5;for(const r of [this.rt,this.rt2])r.setSize(Math.max(2,w*s|0),Math.max(2,h*s|0));this.b.uniforms.px.value.set(1.2/Math.max(2,w*s),1.2/Math.max(2,h*s))}
 render(R,wr,rd){const u=this.m.uniforms,S=this.sun.shadow;const go=(m,t)=>{this.f.material=m;R.setRenderTarget(t);this.f.render(R)};if(!S.map){this.c.uniforms.t0.value=rd.texture}else{u.tD.value=this.depth();u.iP.value.copy(this.cam.projectionMatrixInverse);u.iV.value.copy(this.cam.matrixWorld);u.sM.value=S.map.texture;u.sMx.value.copy(S.matrix);this.cam.getWorldPosition(u.E.value);go(this.m,this.rt);this.b.uniforms.t0.value=this.rt.texture;go(this.b,this.rt2)}this.c.uniforms.t0.value=rd.texture;this.c.uniforms.t1.value=this.rt2.texture;go(this.c,this.renderToScreen?null:wr)}}
// ---- düz renkli yüzeylere üç eksenli doku + normal haritası (nesne uzayında, taşınınca kaymaz) ----
let dT,dN;export const setDetail=(t,n)=>{dT=t;dN=n};
export function detail(m,{s=.9,a=.5,n=.45}={}){if(m.map||m.normalMap||m.transparent||m.metalness>.5)return m;m.onBeforeCompile=S=>{S.uniforms.dtT={value:dT()};S.uniforms.dtN={value:dN()};S.vertexShader=S.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 dtP,dtO;').replace('#include <begin_vertex>','#include <begin_vertex>\ndtP=position*vec3(length(modelMatrix[0].xyz),length(modelMatrix[1].xyz),length(modelMatrix[2].xyz));dtO=normal;');
 S.fragmentShader=S.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 dtP,dtO;uniform sampler2D dtT,dtN;').replace('#include <map_fragment>',`vec3 dw=pow(abs(normalize(dtO)),vec3(4.));dw/=dw.x+dw.y+dw.z;vec3 dq=dtP*${s.toFixed(2)};float dl=dot(texture2D(dtT,dq.zy).rgb*dw.x+texture2D(dtT,dq.xz).rgb*dw.y+texture2D(dtT,dq.xy).rgb*dw.z,vec3(.333));diffuseColor.rgb*=mix(1.,clamp(dl*2.6,.45,1.5),${a.toFixed(2)});`)
 .replace('#include <normal_fragment_maps>',`vec2 dx=(texture2D(dtN,dq.zy).xy*dw.x+texture2D(dtN,dq.xz).xy*dw.y+texture2D(dtN,dq.xy).xy*dw.z)*2.-1.;vec3 du=normalize(cross(normal,abs(normal.y)<.9?vec3(0.,1.,0.):vec3(1.,0.,0.)));normal=normalize(normal+(du*dx.x+cross(normal,du)*dx.y)*${n.toFixed(2)});`)};m.customProgramCacheKey=()=>'dt'+s+a+n;return m}
// ---- ışıyan pencereler: gece kandil ışığı, her pencerede farklı; bloom ile parlar ----
export const NIGHT={value:0};
export const glow=(m,c='#ff9a3c',k=3.2)=>{const C=new T.Color(c).multiplyScalar(k);m.onBeforeCompile=s=>{s.uniforms.gN=NIGHT;s.uniforms.gC={value:C};s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying float gR;varying vec3 gP;').replace('#include <begin_vertex>','#include <begin_vertex>\ngP=(modelMatrix*vec4(position,1.)).xyz;vec4 go=modelMatrix*vec4(0.,0.,0.,1.);gR=fract(sin(dot(floor(go.xyz*3.),vec3(12.98,78.23,37.7)))*4375.5);');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float gR;varying vec3 gP;uniform float gN;uniform vec3 gC;').replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=gC*gN*smoothstep(.25,.6,gR)*(.35+.65*gR);')};m.customProgramCacheKey=()=>'gl';return m};
