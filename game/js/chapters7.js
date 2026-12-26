// Siyer: Peygamberimizin doğumu ve çocukluğu. O ve ailesi gösterilmez; altın ışık ve adları vardır. Olanları hayali Mekkeliler ve çocuklar yaşar.
import * as W from './world.js';import {Person,Animal} from './actors.js';import * as S from './sound.js';import {fire} from './fx.js';import {ringMt,scatter,near,add,setH,grass,fade} from './chapters.js';import {rock,bx,folk,well,carryPot} from './chapters2.js';import {tent,sack} from './props.js';import {gate} from './mini2.js';import {rug,cauldron,bowlG} from './play.js';import {nur} from './chapters5.js';import {mekke,bird} from './chapters6.js';
const {T,fbm,clamp,smooth}=W,V=(x,y,z)=>new T.Vector3(x,y,z),PI=Math.PI;
const col=(g,x,z,r)=>g.cols.push({x,z,r}),box=(g,x,z,hx,hz,a=0,h=3)=>g.cols.push({x,z,hx,hz,a,h});
const std=o=>W.O.detail(new T.MeshStandardMaterial(o)),mesh=(q,m,x=0,y=0,z=0)=>{const o=new T.Mesh(q,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
let MT;const mt=()=>MT??={clay:std({color:'#a8623c',roughness:.8}),bread:std({color:'#d8a868',roughness:.9}),wood:W.wood(),milk:new T.MeshStandardMaterial({color:'#fbf6e8',roughness:.22,emissive:'#5a5040',emissiveIntensity:.35,envMapIntensity:1.1}),date:std({color:'#4a2415',roughness:.35})};
const ekmek=(x=0,y=0,z=0,s=1)=>{const b=mesh(new T.SphereGeometry(.17*s,18,10),mt().bread,x,y,z);b.scale.y=.34;return b};
const tepsi=()=>{const G=new T.Group(),m=mt();G.add(mesh(new T.CylinderGeometry(.34,.3,.045,28),m.wood));for(let i=0;i<3;i++)G.add(ekmek(Math.sin(i*2.1)*.15,.075,Math.cos(i*2.1)*.15,.8));const b=mesh(bowlG(),m.clay,0,.12,0);G.add(b);for(let i=0;i<9;i++){const d=mesh(new T.SphereGeometry(.026,8,6),m.date,Math.sin(i*2.4)*.07,.215,Math.cos(i*2.4)*.07);d.scale.z=1.5;G.add(d)}return G};
// elde taşınan eşya
const tasi=(g,o)=>{carryPot(g,!!o);if(o){g._pot.removeFromParent();o.position.set(0,1.02,.36);g.p.o.add(o);g._pot=o}};
const kisi=(g,s,x,z,ry,a,o={})=>{const n=new Person(s,o);n.play(a,0);add(g,n.o,x,z,ry);n.tick(Math.abs(x*1.7+z)%3);g.upd.push(dt=>n.tick(dt));return n};
// ocak: taşlar üstünde kazan, altında ateş
const ocak=(g,x,z)=>{const G=new T.Group(),m=rock('#8d7a66'),f=fire(.45,.8,46);for(let i=0;i<7;i++){const a=i/7*6.283,b=mesh(new T.IcosahedronGeometry(.17+(i%3)*.03,1),m,Math.sin(a)*.42,.1,Math.cos(a)*.42);b.rotation.set(i,i*2,0);G.add(b)}for(let i=0;i<4;i++){const l=mesh(new T.CylinderGeometry(.045,.055,.8,8),mt().wood,0,.09,0);l.rotation.set(PI/2-.12,0,i*.8);G.add(l)}const k=cauldron();k.position.y=-.06;G.add(k,f);add(g,G,x,z);col(g,x,z,.8);g.upd.push((d,t)=>f.userData.tick(t))};
const SI='Sitting_Idle_Loop';
// kilim, kâseler ve çevresinde oturan misafirler
const sofra=(g,x,z,s,c,n=5)=>{const G=new T.Group();G.add(rug(2.7,2,c));for(let i=0;i<n;i++){const a=i/n*6.283;G.add(mesh(bowlG(),mt().clay,Math.sin(a)*.95,.045,Math.cos(a)*.66))}add(g,G,x,z,.2,g.h(x,z)+.02);const L=[];for(let i=0;i<n;i++){const a=(i+.5)/(n+1)*6.283+.2;L.push(kisi(g,s,x+Math.sin(a)*1.85,z+Math.cos(a)*1.5,a+PI,SI,{i:i+n,old:s=='boy'&&i==1}))}col(g,x,z,1.75);return {x,z,G,L}};
const guvercin=(g,x,z,n=9)=>{for(let i=0;i<n;i++){const G=bird(...[['#4d535e','#737a86'],['#5a5f68','#8b8f97'],['#8f8a80','#b3ada1']][i%3]);G.scale.setScalar(.8);const X=x+Math.sin(i*2.4)*(.4+i*.17),Z=z+Math.cos(i*2.4)*(.4+i*.17);add(g,G,X,Z,i*1.9);let f=0;g.upd.push((d,t)=>{const p=g.p.o.position;if(!f&&Math.hypot(p.x-X,p.z-Z)<2.4)f=.01;if(f){f+=d;G.position.y+=d*(2.4+i%3*.5);G.position.x+=d*Math.sin(i*2.4)*3;G.position.z+=d*Math.cos(i*2.4)*3;G.B.rotation.z=Math.sin(f*24)*.3;G.visible=f<5}else G.B.rotation.x=Math.max(0,Math.sin(t*2.4+i*1.7))**4*1})}};
async function mekkeGun(g,sky){await mekke(g,true);const h=g.h;
 well(g,10.5,4);guvercin(g,-6,1);
 for(const [x,z,a,c] of [[-14,19,2.3,['#6b4a2e','#8c6a45','#e3cfa4']],[-19,9,1.6,['#3a2b20','#5a4431','#c9ad83']]]){add(g,tent(6,4.4,2.5,c),x,z,a);box(g,x,z,3,2.2,a,2.4)}
 folk(g,[['boy',18.6,-3,-1.4,'Idle_Talking_Loop','#5a4a38'],['boy',18.2,-4.8,-.6,'Idle_FoldArms_Loop','#3f4a3b'],['girl',21,13,-1.8,'Talk2_Loop','#8a6f86'],['girl',19.8,14.4,2.2,'Idle_Loop','#6d8a86']]);
 for(const [x,z] of [[-11.6,21.6],[-16.4,11.6],[12.6,2.4]])add(g,sack('#a9865a',1.1),x,z);g.sky.set(sky);return h}
// ---- Benî Sa'd yurdu: çadırlar, ağıl ve kuzular ----
const AX=9,AZ=-3; // ağıl
async function badiye(g){g.clear();const h=(x,z)=>{const d=Math.hypot(x,z);let y=1.4+fbm(x*.03+4,z*.03,4)*3.2*smooth(16,40,d)+fbm(x*.02,z*.02,3)*1.2;return y+ringMt(x,z,88,30)*.8};
 setH(g,h,{R0:92,dry:.8,tint:'#aeb068',tintB:'#dcc090'});g.dust='#d8c092';g.ground='sand';well(g,-2,15);
 for(const [x,z,a,i] of [[-11,6,1.2,0],[-13,-5,1.9,1],[-6,-13,2.7,2],[-15,19,.8,1]]){add(g,tent(7,4.6,2.6,[['#4a3524','#6a4d33','#d8bd8e'],['#3a2b20','#5a4431','#c9ad83'],['#5a3626','#7a4d33','#dcc49a']][i]),x,z,a);box(g,x,z,3.5,2.2,a,2.4)}
 // taş ağıl: önü açık
 const m=rock('#c2a987');for(let j=0;j<3;j++)for(let i=0;i<30;i++){const a=(i+j*.5)/30*6.283;if(Math.cos(a+1.1)>.86)continue;const b=bx(1.16,.36,.44,m,0,0,0,2);b.rotation.set(0,a,(i%3-1)*.03);const x=AX+Math.sin(a)*5,z=AZ+Math.cos(a)*5;b.position.set(x,h(x,z)+.14+j*.33,z);g.w.add(b);if(!j)col(g,x,z,.55)}
 const ok=(x,z,y)=>!near(x,z,[[AX,AZ,7],[-11,3,9],[-7,-12,6],[-14,19,5],[0,16,6],[0,30,5]],2);
 scatter(g,'Rock_Medium_1',70,29,(x,z,y)=>ok(x,z,y)&&Math.hypot(x,z)>14,.4,2.6,{col:.8,tint:'#c9ad88'});scatter(g,'TwistedTree_1',10,3,(x,z,y)=>ok(x,z,y)&&Math.hypot(x,z)>20,4.5,7.5,{col:.7,R:66});scatter(g,'PalmTree_1',6,5,(x,z,y)=>ok(x,z,y)&&Math.hypot(x+2,z-15)<16,7,10,{col:.4,R:60});scatter(g,'Bush_Common',46,9,ok,.4,1.2);grass(g,700,ok,'#b3a262');
 // bereket: sonradan yeşeren otlar ve çiçekler
 const n0=g.w.children.length;grass(g,2100,ok,'#7fa348');for(const [q,k] of [['Flower_3_Group',34],['Flower_4_Group',30],['Clover_1',40]])try{scatter(g,q,k,7+k,(x,z,y)=>ok(x,z,y)&&Math.hypot(x,z)<40,.5,1)}catch{}g.yes=g.w.children.slice(n0);g.yes.forEach(o=>{o.visible=false;o.position.y=-.8});g.yeser=()=>{let k=0;g.yes.forEach(o=>o.visible=true);const f=dt=>{k=Math.min(1,k+dt*.22);g.yes.forEach(o=>o.position.y=-.8*(1-smooth(0,1,k)));if(k==1)g.upd=g.upd.filter(q=>q!==f)};g.upd.push(f)};
 g.koyun=[];for(const [x,z,a] of [[4.6,9,.6],[8,12.4,-1.2],[12.4,8.6,2],[AX-1.6,AZ-1,1],[AX+1.4,AZ-2,2.4],[AX+1.8,AZ+1.6,-.6],[AX-.6,AZ+2,3]]){const o=await new Animal('Sheep').load();add(g,o.o,x,z,a);g.upd.push(dt=>o.tick(dt));g.koyun.push({o,x,z,a})}
 for(let i=0;i<2;i++){const o=await new Animal('Camel').load();add(g,o.o,-20-i*3.4,-1+i*5,1.4+i*.5);col(g,-20-i*3.4,-1+i*5,1.1);g.upd.push(dt=>o.tick(dt))}
 ocak(g,-5.4,1);
 folk(g,[['girl',-6.8,2,1.9,'Interact','#8a6f86'],['girl',-7.2,.1,1.5,'Idle_Talking_Loop','#6d8a86'],['boy',-4.6,16.4,1.8,'Farm_Watering','#6a5136'],['boy',-17,5,1.2,'Idle_Loop','#5a4a38']]);
 g.p.o.visible=true;g.place(0,29,PI);g.scatterOrbs([[-3,24],[4,20],[-8,12],[1,4],[-2,-6],[8,-14],[20,2],[-18,-12],[24,-16],[-24,24]]);g.sky.set('gold');g.sky.to('day',50);g.wind=.8;S.music('calm');S.ambience({wind:.35,sheep:.6,birds:.4});await g.sec(.1)}

export const dogum={music:'wonder',mote:['#ffe9b8',.6,[.4,.06,.2],26],amb:{birds:.5,crowd:.4,wind:.15},
 async build(g){await mekkeGun(g,'dawn');g.sky.to('day',70);
  g.sf=[sofra(g,-6,12,'boy','#8c2f2a'),sofra(g,3.4,16.5,'boy','#25546b'),sofra(g,13.6,12.4,'girl','#7a3b2a')];
  ocak(g,-1.6,21);kisi(g,'boy',-3,21.4,1.7,'Interact',{i:4});const t0=rug(1.9,1.1,'#7a5a2a');add(g,t0,1,22.6,0,g.h(1,22.6)+.02);for(let i=0;i<3;i++){const t=tepsi();t.position.set(-.6+i*.6,.07,0);t.scale.setScalar(.8);t0.add(t)}g.tp=t0;
  g.cc=[[-1,8.4,.4],[.6,7.4,2.4],[-2.2,6.6,1.4]].map(([x,z,a],i)=>{const n=kisi(g,i%2?'girl':'boy',x,z,a,'Jog_Fwd_Loop',{child:true,i}),b=i*2.09;let k=b;g.upd.push(dt=>{k+=dt*1.05;const X=-.4+Math.sin(k)*2.1,Z=7+Math.cos(k)*1.6;n.o.position.set(X,g.h(X,Z),Z);n.o.rotation.y=k+PI/2});return n});
  g.place(1,28,PI);g.scatterOrbs([[-3,25],[7,20],[17,9],[14,-8],[-9,5],[-10,-14],[8,-17],[-13,2]]);g.wind=.5},
 async run(g){const p=g.p.o.position;let h=g.h;
  const d0=nur(g,3.6,2.4,1,'dede','kucak'),b0=nur(g,2.6,2.7,.5);
  await g.say('d1',{cam:[{a:[-20,15,34],b:[-12,9,27],l:[0,3,-6],m:[0,2,2],d:14},{a:[11,h(11,20)+3.4,21],b:[8,h(8,19)+2.6,20],l:[-2,h(0,10)+.8,9],m:[0,h(0,8)+.8,6],d:15}]});
  for(let i=0;i<3;i++){const q=g.sf[i];await g.interact('o_yemek',[{x:1,z:23.6,r:2.1,btn:'b_al',anim:'PickUp_Table',dur:.8}],{of:[i,3]});g.tp.children.at(-1).removeFromParent();const T_=tepsi();tasi(g,T_);await g.interact('o_yemek',[{x:q.x,z:q.z+1.9,r:2.7,btn:'b_koy',anim:'PickUp_Table',dur:.8,on:()=>{tasi(g,null);T_.position.set(0,.08,0);q.G.add(T_);S.fx.good();q.L.forEach((n,j)=>j%2&&n.play('Sitting_Talking_Loop' in n.act?'Sitting_Talking_Loop':SI));g.toast(g.ui('thanks'))}}],{of:[i,3]})}
  S.fx.great();g.addXP(30);
  await g.say('d2',{cam:[{a:[10,h(10,19)+4,21],b:[7,h(7,17)+3,18],l:[1.5,h(3,2)+1.9,4],m:[2.4,h(3,2)+1.9,3],d:13},{a:[-9,h(-9,8)+4,10],b:[-6,h(-6,7)+4.6,12],l:[0,3.4,-7],m:[0,3.4,-7],d:15}]});
  // ışık Kâbe'ye yürür, çocuk ardından gider
  let yol=0;const Y=[[3.6,2.4],[8.4,-1],[8.6,-6],[3.4,-1.4]];g.upd.push(dt=>{if(!yol||yol>=Y.length)return;const [X,Z]=Y[yol],q=d0.position,dx=X-q.x,dz=Z-q.z,D=Math.hypot(dx,dz);if(D<.12){yol++;return}if(Math.hypot(p.x-q.x,p.z-q.z)>9)return;const v=dt*2.1/D;q.x+=dx*Math.min(1,v);q.z+=dz*Math.min(1,v);q.y=h(q.x,q.z);b0.position.set(q.x-1,h(q.x-1,q.z+.3),q.z+.3)});yol=1;
  g.obj('o_isik');await g.until(()=>{g.goal=[d0.position.x,d0.position.z+1.6];return yol>=Y.length&&Math.hypot(p.x-d0.position.x,p.z-d0.position.z)<4});g.goal=null;g.obj(null);d0.e.userData.yaz('dua');S.fx.bowl?.();S.fx.great();g.addXP(20);await g.sec(1.6);await gate(g,'dogum',0);
  // ---- çöl ----
  await fade(1);await badiye(g);h=g.h;const n1=nur(g,-7.4,4.6,.95,'halime','kucak'),n2=nur(g,-8.3,5.3,.5);await fade(0);
  const c1=g.say('d3',{cam:[{a:[20,13,36],b:[14,9,30],l:[-4,2,2],m:[-4,2,0],d:12},{a:[-2.4,h(-2,8)+2.6,9.4],b:[-3.2,h(-3,8)+2.2,8.4],l:[-8,h(-8,4)+1.4,4.4],m:[-8,h(-8,4)+1.4,4.4],d:9},{a:[13,h(13,17)+2.4,18],b:[11,h(11,16)+1.8,16.6],l:[7,h(7,10)+.6,10],m:[7,h(7,10)+.6,10],d:14}]});g.sec(17).then(()=>g.yeser());await c1;if(!g.yes[0].visible)g.yeser();
  await g.interact('o_sut',g.koyun.slice(0,3).map(({x,z,a})=>{const X=x+Math.cos(a)*1,Z=z-Math.sin(a)*1;return {x:X,z:Z,r:1.8,btn:'b_sut',anim:'Fixing_Kneeling',dur:1.9,hit:'pour',hits:2,on:()=>{const G=new T.Group(),P=W.pot(.62);const s=mesh(new T.CircleGeometry(.1,20),mt().milk,0,.02,0);s.rotation.x=-PI/2;const b=mesh(bowlG(),mt().clay,.42,0,.1);b.scale.setScalar(1.5);const s2=mesh(new T.CircleGeometry(.17,20),mt().milk,.42,.11,.1);s2.rotation.x=-PI/2;G.add(P,b,s2);add(g,G,X+.55,Z+.4);S.fx.good();g.puff(V(X+.9,h(X,Z)+.4,Z+.5),'#fff8e0',8)}}}));
  S.fx.great();g.toast(g.ui('t_bereket'));g.addXP(30);n2.visible=false;n1.e.userData.yaz('bak');
  // kaybolan kuzular: çağrılınca çocuğun peşinden gelir
  const KZ=[[27,17],[-27,-17],[17,-29]],Z_=[];for(const [x,z] of KZ){const o=await new Animal('Sheep').load();o.o.scale.setScalar(.58);add(g,o.o,x,z,x);const q={o,x,z,on:0};g.upd.push(dt=>{o.tick(dt);if(!q.on)return;const i=q.on-1,a=g.p.o.rotation.y;if(q.on<9){const X=p.x-Math.sin(a)*(1.7+i*.95),Z=p.z-Math.cos(a)*(1.7+i*.95),D=Math.hypot(X-o.o.position.x,Z-o.o.position.z);if(D>.5)o.move(X,Z,clamp(D*1.6,1.2,7),dt,h);else o.state(0)}else{const [X,Z]=[[AX-1.8,AZ+.8],[AX+.2,AZ+.3],[AX+2.4,AZ-.4]][q.on-9];if(o.move(X,Z,2.4,dt,h)<.2)o.state(0)}});Z_.push(q)}
  const n3=nur(g,AX+7.4,AZ+3,.7,'crasul','kuzu');for(let i=0;i<2;i++)kisi(g,i?'girl':'boy',AX+6+i*3,AZ+4.6,2+i*2,i?'Wave_Loop':'Idle_Talking_Loop',{child:true,i:i+3});
  await g.say('d4',{cam:[{a:[AX+13,h(AX+13,AZ+11)+3.4,AZ+11],b:[AX+11,h(AX+11,AZ+10)+2.8,AZ+9.6],l:[AX+4,h(AX,AZ)+1,AZ+1],m:[AX+4,h(AX,AZ)+1,AZ+1],d:11},{a:[KZ[0][0]-6,h(21,19)+2.6,KZ[0][1]+5],b:[KZ[0][0]-4,h(23,19)+2,KZ[0][1]+4],l:[KZ[0][0],h(...KZ[0])+.4,KZ[0][1]],m:[KZ[0][0],h(...KZ[0])+.4,KZ[0][1]],d:13}]});
  let kac=0;await g.interact('o_kuzu',Z_.map(q=>({x:q.x,z:q.z,r:3.2,btn:'b_kuzu',anim:'Fixing_Kneeling',dur:1.1,on:()=>{q.on=++kac;S.fx.good();g.toast(g.ui('t_kuzu'))}})));
  const ax=AX-Math.sin(1.1)*4.4,az=AZ+Math.cos(1.1)*4.4;await g.goTo('o_agil',ax,az,2.2);Z_.forEach(q=>q.on+=8);S.fx.great();g.addXP(40);g.shots([{a:[ax-3,h(ax,az)+3,az+4],b:[ax-2,h(ax,az)+2.4,az+3],l:[AX,h(AX,AZ)+.6,AZ],m:[AX,h(AX,AZ)+.6,AZ],d:5}]);await g.sec(3.4);g.shot=null;document.getElementById('bars').classList.remove('on');
  // ---- yeniden Mekke: yetimlerle paylaşma ----
  await fade(1);g.clear();h=await mekkeGun(g,'gold');g.p.o.visible=true;g.place(2,25,PI);g.scatterOrbs([[6,20],[-8,10],[16,8],[-12,-2]]);S.music('wonder');S.ambience({crowd:.3,birds:.4,wind:.2});
  const sf=sofra(g,0,10,'boy','#25546b',0);sf.G.add((()=>{const t=tepsi();t.position.y=.08;return t})());nur(g,6.4,-1,1,'crasul','kir').e.userData.yaz('dua');
  const Y3=[[-16.5,14.6,2.2],[17.6,7,-1.6],[13.4,-15,-.6]].map(([x,z,a],i)=>{const n=kisi(g,i==1?'girl':'boy',x,z,a,SI,{child:true,i:i+1}),q={n,x,z,on:0};g.upd.push(dt=>{if(!q.on)return;const o=n.o.position,k=q.on-1,a=g.p.o.rotation.y,git=q.on>9,X=git?Math.sin(g.t*.9+(q.on-10)*2.1)*3:p.x-Math.sin(a+.25*(k-1))*(1.5+k*.8),Z=git?10+Math.cos(g.t*.9+(q.on-10)*2.1)*2.6:p.z-Math.cos(a+.25*(k-1))*(1.5+k*.8),dx=X-o.x,dz=Z-o.z,D=Math.hypot(dx,dz),c=D>.6||git?'Jog_Fwd_Loop':'Idle_Loop';if(q.c!==c){q.c=c;n.play(c)}if(D>.3){const v=Math.min(D,dt*clamp(D*1.7,1.5,7.5));o.x+=dx/D*v;o.z+=dz/D*v;o.y=h(o.x,o.z);n.o.rotation.y=Math.atan2(dx,dz)}});return q});await g.sec(.1);await fade(0);
  await g.say('d5',{cam:[{a:[12,h(12,10)+4,12],b:[9,h(9,8)+3.2,8],l:[5,h(5,0)+1.6,-2],m:[5,h(5,0)+1.8,-2],d:16},{a:[-9,6,24],b:[-12,4,21],l:[-6,1.6,10],m:[-14,1.4,14],d:14},{a:[-12,h(-12,18)+2.2,18.6],b:[-13,h(-13,17)+1.8,17.8],l:[-16.5,h(-16,14)+.6,14.6],m:[-16.5,h(-16,14)+.6,14.6],d:9}]});
  let ar=0;const EK=ekmek(0,0,0,1.3);tasi(g,EK);EK.scale.y=.42;await g.interact('o_paylas',Y3.map(q=>({x:q.x,z:q.z,r:2.4,btn:'b_paylas',anim:'Interact',dur:1,on:()=>{const e=ekmek(0,1,.22,.9);q.n.o.add(e);setTimeout(()=>e.removeFromParent(),6e3);q.on=++ar;S.fx.good();g.toast(g.ui('t_dost'))}})));tasi(g,null);S.fx.great();g.addXP(30);
  await g.goTo('o_oyun',0,13.4,2.4);Y3.forEach(q=>q.on+=9);S.fx.great();g.puff(V(0,h(0,10)+1.4,10),'#ffd98a',16);await g.sec(1.6);await gate(g,'dogum',1);
  g.sky.to('night',9);S.ambience({crickets:.4,wind:.2});
  await g.say('d6',{cam:[{a:[7,h(7,17)+2.8,17],b:[5,h(5,16)+2.2,16],l:[0,h(0,10)+.9,10],m:[0,h(0,10)+.9,10],d:12},{a:[-10,5,18],b:[-14,9,24],l:[0,3.6,-6],m:[0,5,-8],d:16}]})}};
