// Anlatım, müzik, efekt ve doğa sesleri
import {VOICE,KBPS} from './voices.js';import {SPR,LEN} from './sprite.js';import {ARS} from './arapca.js';
let C,master,wet,amb={},NB,mus;export const opt={voice:true,sfx:true,music:true,rate:1};
export function unlock(){if(!C){try{C=new (window.AudioContext||window.webkitAudioContext)();master=C.createGain();master.gain.value=opt.sfx?.8:0;const lim=C.createDynamicsCompressor();lim.threshold.value=-10;lim.ratio.value=6;master.connect(lim).connect(C.destination);
  const n=C.sampleRate*1.6|0,ir=C.createBuffer(2,n,C.sampleRate);for(let c=0;c<2;c++){const d=ir.getChannelData(c);let lp=0;for(let i=0;i<n;i++){const k=i/n;lp+=(Math.random()*2-1-lp)*(.75-.6*k);d[i]=lp*Math.exp(-5.8*k)*(i<C.sampleRate*.012?0:1)}for(const [t,a] of [[.013,.7],[.021,.5],[.034,.42],[.047,.3],[.068,.22]])d[(t+(c?.003:0))*C.sampleRate|0]+=a}const cv=C.createConvolver();cv.buffer=ir;wet=C.createGain();wet.gain.value=.22;wet.connect(cv).connect(master);
  mus=C.createGain();mus.gain.value=0;mus.connect(C.destination);
  NB=C.createBuffer(1,C.sampleRate*2,C.sampleRate);const d=NB.getChannelData(0);let b=0;for(let i=0;i<d.length;i++){const w=Math.random()*2-1;b=.97*b+.03*w;d[i]=w*.5+b*4}mk('sand',900,1.4);sprite();if(pend)music(pend);ambience(want)}catch{}}C?.resume?.();for(const e of els)if(!e.dataset.u){e.dataset.u=1;e.src='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA=';e.play().catch(()=>{})}}
function mk(n,f,q){const s=C.createBufferSource();s.buffer=NB;s.loop=true;const l=C.createBiquadFilter();l.type=n=='sand'?'bandpass':'lowpass';l.frequency.value=f;l.Q.value=q;const g=C.createGain();g.gain.value=0;s.connect(l).connect(g).connect(master);s.start(0,Math.random());if(/sea|wind|sand|fire/.test(n)){const o=C.createOscillator(),k=C.createGain();o.frequency.value={sea:.13,wind:.07,sand:.31,fire:6}[n];k.gain.value=f*.5;o.connect(k).connect(l.frequency);o.start()}amb[n]=g}
// doğa sesleri: gerçek kayıtlardan kesintisiz döngüler, yalnız gerektiğinde yüklenir
const AM={wind:['wind',.55],howl:['howl',.55],water:['river',.75],rain:['rain',.7],sea:['sea',.7],fire:['fire',.6],birds:['birds',.45],crickets:['crickets',.55],trees:['trees',.4],crowd:['crowd',.6],sheep:['sheep',.4],gulls:['gulls',.4]};
const lb={};const buf=n=>lb[n]??=fetch('audio/'+n+'.mp3').then(r=>r.arrayBuffer()).then(a=>C.decodeAudioData(a)).catch(()=>{delete lb[n];return null});let want={};
export const ambience=o=>{want=o||{};if(!C)return;for(const n in amb)if(!(want[n]>0))amb[n].gain.setTargetAtTime(0,C.currentTime,1.1);for(const n in want){const v=want[n];if(!(v>0))continue;if(n=='sand'){amb.sand?.gain.setTargetAtTime(v*.35,C.currentTime,1.2);continue}const [f,k]=AM[n]||[];if(!f)continue;const set=()=>amb[n].gain.setTargetAtTime((want[n]||0)*k,C.currentTime,1.1);if(amb[n]){set();continue}buf('l_'+f).then(b=>{if(!b||amb[n])return amb[n]&&set();const q=C.createBufferSource(),g=C.createGain();q.buffer=b;q.loop=true;q.loopStart=.08;q.loopEnd=Math.min(b.duration,.08+LEN[f]);g.gain.value=0;q.connect(g).connect(master);q.start(0,.08+Math.random()*LEN[f]*.8);amb[n]=g;set()})}};
let SB=null;const sprite=()=>buf('sprite').then(b=>SB=b);
// kayıttan tek ses: perde, yön ve uzaklık küçük farklarla değişir
const last={};export function play(n,{v=1,r=1,lp=0,pan=null,dl=0,w=.35}={}){if(!C||!SB||!SPR[n])return false;const L=SPR[n];let i=Math.random()*L.length|0;if(L.length>1&&i===last[n])i=(i+1)%L.length;last[n]=i;const [a,d]=L[i],q=C.createBufferSource(),g=C.createGain(),t=C.currentTime+dl;q.buffer=SB;q.playbackRate.value=r*(.93+Math.random()*.14);g.gain.value=v*(.85+Math.random()*.3);let o=q;if(lp){const f=C.createBiquadFilter();f.type='lowpass';f.frequency.value=lp;o=o.connect(f)}if(C.createStereoPanner){const p=C.createStereoPanner();p.pan.value=pan??(Math.random()-.5)*.3;o=o.connect(p)}o.connect(g);out(g,w);q.start(t,a+.012,d);return true}
export const setSfx=v=>{opt.sfx=v;if(master)master.gain.value=v?.8:0};
// ---- müzik: döngüsel parçalar, geçişli ----
let pend=null,curM=null,mb={},duck=1;
const MV=.34;export async function music(n){pend=n;if(!C||curM?.n===n)return;const old=curM,me=curM={n};try{const b=n&&(await (mb[n]??=fetch('audio/m_'+n+'.mp3').then(r=>r.arrayBuffer()).then(a=>C.decodeAudioData(a))));if(curM!==me)return;if(old?.g){old.g.gain.setTargetAtTime(0,C.currentTime,.7);setTimeout(()=>{try{old.s.stop()}catch{}},4000)}if(!b)return;const s=me.s=C.createBufferSource();s.buffer=b;s.loop=true;const g=me.g=C.createGain();g.gain.value=0;g.gain.setTargetAtTime(1,C.currentTime,.9);s.connect(g).connect(mus);s.start()}catch{mb[n]=undefined}}
export const setMusic=v=>{opt.music=v};
function out(g,w=.5){g.connect(master);if(wet&&w)g.connect(wet)}
const tone=(f,p,d,ty='sine',f2=null,dl=0)=>{if(!C)return;const o=C.createOscillator(),g=C.createGain(),t=C.currentTime+dl;o.type=ty;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(p,t+.01);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);out(g);o.start(t);o.stop(t+d+.05)};
const burst=(f,p,d,ty='lowpass',dl=0,q=1)=>{if(!C)return;const s=C.createBufferSource(),t=C.currentTime+dl;s.buffer=NB;const l=C.createBiquadFilter();l.type=ty;l.frequency.value=f;l.Q.value=q;const g=C.createGain();g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(p,t+.004);g.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(l).connect(g);out(g);s.start(t,Math.random()*1.5);s.stop(t+d+.1)};
const bell=(f,p,d,dl=0)=>{tone(f,p,d,'sine',null,dl);tone(f*2.01,p*.4,d*.6,'sine',null,dl);tone(f*3.02,p*.15,d*.35,'sine',null,dl)};
const chord=(l,p,d,st)=>l.forEach((f,i)=>bell(f,p,d,i*st));
export let ground='step';export const setGround=v=>{ground=v};
export const fx={
 step:()=>play(ground=='leaf'?'leaf':'step',{v:ground=='sand'?.34:.3,lp:ground=='sand'?1500:5200,w:.12})||burst(620,.15,.08),
 hoof:()=>{play('hoof',{v:.75,lp:4200,w:.2});tone(95,.2,.09,'triangle',58)},
 chop:()=>{burst(1500,.6,.07);burst(520,.8,.17);tone(150,.5,.18,'triangle',72);play('leaf',{v:.25,dl:.12})},
 nail:()=>{tone(1750,.12,.1,'triangle',1500);tone(2630,.05,.16);burst(2300,.45,.05);tone(210,.3,.09,'triangle',120)},
 orb:(n=0)=>{const s=[0,2,4,7,9,12,14,16][Math.min(7,n)];bell(660*2**(s/12),.12,.9);bell(1320*2**(s/12),.045,1.3,.05)},
 good:()=>{chord([523,659,784,1047],.11,1.2,.09);play('chime',{v:.16,dl:.2})},great:()=>{chord([392,523,659,784,1047,1319],.1,1.7,.11);chord([262,330,392],.07,2.4,.02);play('chime',{v:.26,dl:.35})},
 bad:()=>{tone(262,.12,.22,'triangle',233);tone(208,.12,.4,'triangle',185,.16)},pick:()=>{bell(620,.1,.4);bell(930,.06,.5,.07)},ui:()=>{tone(740,.05,.08,'sine',880);burst(3200,.02,.03,'highpass')},hover:()=>tone(980,.014,.05),
 dig:()=>{play('step',{v:.7,r:.72,lp:2600});burst(420,.35,.22)},pour:()=>{play('splash',{v:.9,r:1.1});play('drop',{v:.4,dl:.9})},splash:()=>play('splash',{v:.8}),
 thunder:()=>{play('thunder',{v:1.5,w:.6});burst(90,1.1,3)},rumble:()=>{burst(80,2,5);burst(140,1.4,3.5);play('thunder',{v:.7,r:.6,lp:500})},hit:()=>{burst(260,1.4,.6);tone(70,.6,.5);play('step',{v:.8,r:.5})},
 stitch:()=>{tone(1200,.07,.09);play('paper',{v:.25,r:1.6})},paper:()=>play('paper',{v:.5}),jump:()=>{play('leaf',{v:.22,r:1.3});burst(900,.12,.14)},land:()=>{play(ground=='leaf'?'leaf':'step',{v:.65,r:.8});burst(260,.3,.13)},stone:()=>{burst(420,.7,.16);tone(95,.4,.2,'triangle',60);play('step',{v:.6,r:.7})},
 whoosh:()=>{burst(700,.35,.5,'bandpass',0,.8);burst(1800,.12,.35,'bandpass',.05,.7)},swish:()=>burst(1300,.16,.32,'bandpass',0,.6),baa:()=>play('baa',{v:.6}),moo:()=>play('moo',{v:.6}),bowl:()=>play('bowl',{v:.3,w:.8}),
 bow:()=>{tone(196,.3,.22,'triangle',98);burst(1600,.25,.09)},arrow:()=>{burst(300,.9,.12);tone(140,.4,.14,'triangle',90);burst(2400,.2,.05,'highpass',.01)},
 snort:()=>{burst(520,.5,.32,'bandpass',0,1.6);burst(760,.35,.3,'bandpass',.18,2)},neigh:()=>{for(let i=0;i<9;i++){const f=900-i*52+(i%2)*90;tone(f,.045,.11,'sawtooth',f*.9,i*.075);tone(f*1.5,.018,.1,'triangle',f*1.3,i*.075)}burst(700,.3,.3,'bandpass',.7,1.5)}};
export function tick(dt){if(!C)return;const sp=cur?.on&&!cur.pausing;duck+=((sp?.42:1)-duck)*Math.min(1,dt*3);if(mus)mus.gain.value=opt.music?MV*duck:0;}
// ---- anlatım ----
const els=[new Audio(),new Audio()];els.forEach(e=>{e.preload='auto'});const blobs={};let cur=null,side=null;
const tam={}; // bütünü inmiş paketler
export const loadVoice=k=>blobs[k]??=fetch('audio/'+k+'.mp3').then(r=>{if(!r.ok)throw 0;return r.blob()}).then(b=>tam[k]=URL.createObjectURL(b)).catch(()=>{delete blobs[k];return null});
// yalnız istenen cümle: paketler sabit hızlı mp3 (32 kHz, 36 ms kare) olduğundan cümlenin baytları hesaplanıp tek başına indirilir; ses paketin inmesini beklemez
const HIZ={isik_tr:48,isik_en:48,isik_ru:48,arapca:64,...KBPS},BAS=45,KIR={},sira=[],KAY=.0345;
const kirp=(k,m)=>KIR[k+m[0]]??=(async()=>{const F=HIZ[k]*4.5||180,f0=Math.max(0,Math.floor(m[0]/.036)-3),f1=Math.ceil((m[0]+m[1])/.036)+4,a=BAS+F*(1+f0),b=BAS+F*(1+f1);
 const c=new AbortController(),r=await fetch('audio/'+k+'.mp3',{headers:{Range:`bytes=${a}-${b-1}`},signal:c.signal});if(!r.ok)throw 0;let u;
 if(r.status==206)u=await r.arrayBuffer();
 else{const R=r.body.getReader(),L=[];let n=0,d;while(n<b&&!(d=await R.read()).done){L.push(d.value);n+=d.value.length}const all=new Uint8Array(n);let o=0;for(const x of L){all.set(x,o);o+=x.length}u=all.slice(a,b);R.cancel().catch(()=>{})}
 sira.push(k+m[0]);if(sira.length>24){const q=sira.shift();KIR[q]?.then(x=>x&&URL.revokeObjectURL(x.u));delete KIR[q]}
 return {u:URL.createObjectURL(new Blob([u],{type:'audio/mpeg'})),at:m[0]-f0*.036+KAY}})().catch(()=>{delete KIR[k+m[0]];return null});
export const _kirp=kirp;
// sıradaki cümleyi önceden al; küçük paketin tamamı hemen, büyüğünki biraz sonra arkada iner
const SI={},sirali=k=>SI[k]??=Object.values(VOICE[k]||{}).sort((a,b)=>a[0]-b[0]);
const arka=(k,m)=>{const L=sirali(k),i=L.indexOf(m),z=L[L.length-1];if(!z)return;if(L[i+1])kirp(k,L[i+1]);setTimeout(()=>loadVoice(k),(z[0]+z[1])*(HIZ[k]||40)/8<700?600:14e3)};
export const onden=(pack,lang)=>{const k=pack+'_'+lang,m=sirali(k)[0];if(m&&!tam[k])kirp(k,m)};
export const hazirla=(pack,lang,id)=>{const k=pack+'_'+lang,m=VOICE[k]?.[id];if(m&&!tam[k]&&opt.voice)kirp(k,m)};
async function run(el,me,m){const k=me.k;let u=tam[k],at=m[0],id=k;if(!u){const c=await kirp(k,m);if(c){u=c.u;at=c.at;id=k+m[0];if(el===els[0])arka(k,m)}else u=await loadVoice(k)}if(me.done||!u){me.done=true;return me}try{if(el.dataset.k!==id){el.src=u;el.dataset.k=id;await new Promise(r=>{const q=setTimeout(r,1500);el.addEventListener('loadedmetadata',()=>{clearTimeout(q);r()},{once:true})})}if(me.done)return me;el.preservesPitch=true;el.playbackRate=opt.rate;el.currentTime=at;me.at=at;me.end=at+m[1];me.len=m[1];me.m=m;me.el=el;me.on=true;await el.play()}catch{me.on=false}return me}
// tarayıcıda doğal (nöral) bir ses varsa anlatımı o okur; yoksa kayıtlı ses çalar
const SY=window.speechSynthesis,SAY={};let VS=[];const lv=()=>{try{VS=SY?.getVoices()||[]}catch{}};lv();SY?.addEventListener?.('voiceschanged',()=>{lv();natCb?.()});let natCb=null;export const onVoices=f=>natCb=f;
export const natural=l=>{const c=VS.filter(v=>v.lang.toLowerCase().replace('_','-').startsWith(l)&&/natural|neural|premium|enhanced|siri/i.test(v.name));return c.find(v=>/Emel|Svetlana|Aria|Jenny|Ava/i.test(v.name))||c[0]||null};opt.nat=true;
export const loadSay=l=>SAY[l]??=fetch('say/'+l+'.json').then(r=>r.json()).catch(()=>{delete SAY[l];return null});
async function utter(me,pack,lang,id){const V=opt.nat&&natural(lang);if(!V)return false;let t=(await loadSay(lang))?.[pack]?.[id];if(!t)return false;if(me.done)return true;const kid=Array.isArray(t);if(kid)t=t[1];return new Promise(res=>{const u=new SpeechSynthesisUtterance(t.replace(/s\.a\.v\.?/g,'').replace(/\s+/g,' '));u.voice=V;u.lang=V.lang;u.rate=(kid?1.02:.94)*opt.rate;u.pitch=kid?1.35:1;let ok=false;const fail=setTimeout(()=>{if(!ok){SY.cancel();opt.nat=false;res(false)}},3500);u.onstart=()=>{ok=true;clearTimeout(fail);if(me.done){SY.cancel();return res(true)}me.tts=true;me.on=true;me.len=1;me.t0=performance.now();me.est=t.length*68/u.rate;me.n=t.length;res(true)};u.onboundary=e=>{me.ci=e.charIndex};u.onend=()=>{me.on=false;me.done=true;res(true)};u.onerror=()=>{clearTimeout(fail);if(!ok)res(false);me.on=false;me.done=true;me.len=me.len||0};me.u=u;SY.cancel();SY.speak(u)})}
export async function speak(pack,lang,id){hush();const k=pack+'_'+lang,m=VOICE[k]?.[id];const me=cur={k,id,done:false,on:false};if(!opt.voice)return me;if(await utter(me,pack,lang,id)||me.done&&me.tts)return me;me.done=cur!==me;if(!m||me.done)return me;return run(els[0],me,m)}
// kelime açıklaması: ana anlatımı bozmadan ikinci kanaldan
export async function speak2(pack,lang,id){hush2();const k=pack+'_'+lang,m=VOICE[k]?.[id];const me=side={k,id,done:false,on:false};if(await utter(me,pack,lang,id)||me.done&&me.tts)return me;me.done=side!==me;if(!m||me.done)return me;return run(els[1],me,m)}
// kelimenin Arapça okunuşu: önce yavaş, sonra normal; bitince döner. on(1|2): kaçıncı okuyuş, 0: bitti
export async function sayAr(id,on){hush2();const m=ARS[id],me=side={k:'arapca',id,done:false,on:false};if(!m||!opt.voice)return me;await run(els[1],me,m);await new Promise(r=>{let p=0;const f=()=>{fin(me,els[1]);const n=me.done||side!==me||!me.on?0:els[1].currentTime-me.at<m[2]?1:2;if(n!=p)on?.(p=n);n?requestAnimationFrame(f):r()};f()});on?.(0);return me}
const fin=(v,el)=>{if(v&&v.on&&!v.tts&&!v.pausing&&(el.currentTime>=v.end||el.ended)){el.pause();v.on=false;v.done=true}};
export const voiceTick=()=>{fin(cur,els[0]);fin(side,els[1])};
export const hush=()=>{if(cur){if(cur.tts)SY.cancel();cur.on=false;cur.done=true;cur=null}els[0].pause()};
export const hush2=()=>{if(side){if(side.tts)SY.cancel();side.on=false;side.done=true;side=null}els[1].pause()};
export const pauseVoice=p=>{if(!cur?.on)return;cur.pausing=p;if(cur.tts){p?SY.pause():SY.resume();return}p?els[0].pause():els[0].play().catch(()=>{})};
// o an okunan karakterin metindeki yeri (0–1): kelime kelime vurgu için
export function progress(v){if(v?.tts&&v.on)return v.ci!=null?(v.ci+1)/v.n:Math.min(.99,(performance.now()-v.t0)/v.est);if(!v?.on||!v.m?.[2])return -1;const t=v.el.currentTime-v.at,o=v.m[2];let tot=0,at=0;for(const s of o)tot+=s[2]+1;let acc=0;for(const [a,d,n] of o){if(t>=a)at=acc+Math.min(1,(t-a)/d)*n;acc+=n+1}return at/tot}

export const started=()=>!!C;
