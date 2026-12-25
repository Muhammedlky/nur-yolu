// Cihaz uyumu: tam ekran, yatay kullanım, ekranın açık kalması, uygulama olarak kurma, geri tuşu
import {store} from './game.js';
const d=document,el=d.documentElement,mm=q=>matchMedia(q).matches;
export const touch=mm('(pointer:coarse)'),ios=/iPad|iPhone|iPod/.test(navigator.userAgent)||/Mac/.test(navigator.platform)&&navigator.maxTouchPoints>1;
const phone=()=>touch&&Math.min(innerWidth,innerHeight)<600;
export const app=()=>mm('(display-mode:fullscreen)')&&!cur()||mm('(display-mode:standalone)')||navigator.standalone===true;
const cur=()=>d.fullscreenElement||d.webkitFullscreenElement;
export const canFull=()=>!!(d.fullscreenEnabled||d.webkitFullscreenEnabled)&&!app();
export const isFull=()=>!!cur();
export let pref=store.get('full',touch);let left=false,busy=false,sync=()=>{},prompt=null,awake=null,playing=false;
async function enter(){if(!canFull()||cur()||busy)return;busy=true;try{await(el.requestFullscreen?el.requestFullscreen({navigationUI:'hide'}):el.webkitRequestFullscreen())}catch{}busy=false}
async function leave(){try{await(d.exitFullscreen?d.exitFullscreen():d.webkitExitFullscreen())}catch{}}
export function setFull(v){pref=v;left=false;store.set('full',v);return v?enter():cur()&&leave()}
// ---- ekran film ve oyunda kararmaz ----
async function wake(v){try{if(v){if(!awake&&!d.hidden){const w=awake=await navigator.wakeLock?.request('screen');w?.addEventListener('release',()=>{if(awake===w)awake=null})}if(!playing)wake(false)}else{const w=awake;awake=null;await w?.release()}}catch{awake=null}}
d.addEventListener('visibilitychange',()=>{if(!d.hidden&&playing)wake(true)});
// film ya da oyun başlarken (dokunuşla aynı anda) çağrılır; wide: telefonu yatay çevir
export async function begin(wide=true){playing=true;wake(true);if(!history.state?.ny)try{history.pushState({ny:1},'')}catch{}if(pref&&!left)await enter();if(!wide||!playing)return;let ok=false;if(phone()&&(cur()||app()))try{await screen.orientation.lock('landscape');ok=true}catch{}if(!playing)return unlock();if(!ok&&phone()&&innerHeight>innerWidth)tip()}
const unlock=()=>{try{screen.orientation.unlock()}catch{}};
export function end(){if(!playing)return;playing=false;wake(false);unlock();d.getElementById('don').hidden=true;if(history.state?.ny){skip=true;history.back()}}
let tipped=false,skip=false;function tip(){if(tipped)return;tipped=true;const e=d.getElementById('don');e.hidden=false;const off=()=>e.hidden=true;setTimeout(off,6000);addEventListener('resize',off,{once:true})}
// Android geri tuşu oyundan atmaz: önce mola, sonra ana sayfa
export function onBack(f){addEventListener('popstate',()=>{if(skip){skip=false;return}if(playing&&f()){try{history.pushState({ny:1},'')}catch{}}})}
// ---- kurma ----
export const canInstall=()=>!!prompt,showIos=()=>ios&&!app()&&self===top;
export async function install(){const p=prompt;if(!p)return;prompt=null;p.prompt();await p.userChoice.catch(()=>{});sync()}
export function init(f){sync=f;for(const n of ['fullscreenchange','webkitfullscreenchange'])d.addEventListener(n,()=>{if(!cur()&&playing)left=true;if(!playing&&!cur())left=false;sync()});addEventListener('beforeinstallprompt',e=>{e.preventDefault();prompt=e;sync()});addEventListener('appinstalled',()=>{prompt=null;sync()});
 for(const n of ['gesturestart','dblclick'])d.addEventListener(n,e=>e.preventDefault());
 if('serviceWorker' in navigator&&self===top&&/^https?:$/.test(location.protocol))navigator.serviceWorker.register('sw.js').catch(()=>{})}
