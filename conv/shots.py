# film açılarını denetle: shots.py id[:beat] ... -> sh_<id>.jpg
import sys,time,base64,cv2,numpy as np; sys.path.insert(0,'conv'); from h import *
p,b,g=start(w=640,h=360,q=1); g.set_default_timeout(200000)
g.evaluate("""async()=>{for(const i of ['home','cine','fade'])document.getElementById(i).style.display='none';window.F=await import('/game/js/film.js');window.SH=async(id,set,sky,i)=>{const g=G;const t0=performance.now();if(window.LS!=id+set){await F.stage(g,set,sky,F.eraOf(id));window.LS=id+set}else g.sky.set(sky||'gold');const bt=performance.now()-t0;const B=F.FILM[id].b[i],l=F._dbg.shots(g,B,B.t[0].length*.074,i+3);const t1=performance.now()-t0-bt;g.hid=false;const o=[];const D=window.DR??=G.draw;for(let k=0;k<12;k++){G.draw=()=>{};g.camFn=()=>{};g.frame(.05)}G.draw=D;for(const s of l.slice(0,3)){g.camFn=(d,c)=>{c.position.set(...s.a).lerp(new c.position.constructor(...s.b),.6);const h=g.h(c.position.x,c.position.z)+.5;if(c.position.y<h)c.position.y=h;if(c.fov!=g.fov){c.fov=g.fov;c.updateProjectionMatrix()}c.lookAt(...s.l)};g.shot={l:[],i:0};g.frame(.02);o.push(g.cv.toDataURL('image/jpeg',.85).slice(23))}g.camFn=null;return [o,bt|0,t1|0,l.length]}}""")
rows=[]
def lab(im,t): cv2.putText(im,t,(6,20),0,.55,(0,0,0),3); cv2.putText(im,t,(6,20),0,.55,(255,255,255),1); return im
args=sys.argv[2:]
if args[0]=='U':
    A,Z=map(int,args[1].split('-')); args=g.evaluate("()=>{const s=new Set(),o=[];for(const id in F.FILM)F.FILM[id].b.forEach(b=>{const k=b.set+(b.sky=='night')+(b.sky=='storm');if(!s.has(k)){s.add(k);o.push([b.set,id+':'+b.i])}});return o.sort((a,b)=>a[0]<b[0]?-1:1).map(x=>x[1])}"); print(len(args)); args=args[A:Z]
for a in args:
    id,bt=(a.split(':')+[None])[:2]
    B=g.evaluate("id=>F.FILM[id].b.map(b=>[b.set,b.sky])",id)
    for i,(s,k) in enumerate(B):
        if bt and str(i)!=bt: continue
        try: o,ms,t1,n=g.evaluate("a=>SH(...a)",[id,s,k,i])
        except Exception as e: print('HATA',id,i,s,str(e)[:300]); continue
        r=[cv2.resize(cv2.imdecode(np.frombuffer(base64.b64decode(x),np.uint8),1),(400,225)) for x in o]
        while len(r)<3: r.append(np.zeros((225,400,3),np.uint8))
        lab(r[0],f'{id}.{i} {s}@{k}'); rows.append(np.hstack(r)); print(id,i,s,k,ms,t1,n,flush=True)
h=(len(rows)+1)//2
while len(rows)<2*h: rows.append(rows[-1]*0)
cv2.imwrite(sys.argv[1],np.hstack([np.vstack(rows[:h]),np.vstack(rows[h:])])); b.close();p.stop()
