# filmin cümlelerini gerçek film akışındaki gibi kur ve 3 kare al: beat.py out.jpg q id[:i,j] ...
import sys,base64,cv2,numpy as np; sys.path.insert(0,'conv'); from h import *
q=int(sys.argv[2]); W,H=(1100,620) if q>1 else (720,405); p,b,g=start(w=W,h=H,q=q); g.set_default_timeout(400000)
g.evaluate("""async()=>{for(const i of ['home','cine','fade'])document.getElementById(i).style.display='none';const F=window.F=await import('/game/js/film.js'),P=window.P=await import('/game/js/play.js');window.U={};window.BT=async(id,i,n)=>{const g=G,e=F.eraOf(id);if(window.TE!=e){window.TR?.free();await g.era(e);window.TR=new P.Troupe(g,e);await TR.animals();window.TE=e}const b=F.FILM[id].b[i],t0=performance.now();for(const k in U)if(k!=b.set&&Object.keys(U).length>5){F.dispose_(g,U[k]);delete U[k]}
 const u=U[b.set]??=await F.build(g,b.set);const t1=performance.now()-t0;window.pf?.stop();F.commit(g,u);g.sky.set(b.sky||'gold');g.p.o.visible=false;const c=P.CAST[id][i],D=b.t[0].length*.082+1.4;const same=F.FILM[id].b.slice(0,i).filter(q=>q.set==b.set&&P.CAST[id][q.i]=='raise').length;window.pf=P.perform(g,u,TR,c,D,i+(+id.slice(1))*5,c=='raise'?[same*.5,.5+same*.5]:null);TR.o.visible=true;g.w.updateMatrixWorld(true);const L=pf?pf.plan(3):F._dbg.shots(g,b,D,i+id.length*3+ +id.slice(1));g.mode='idle';g.hid=false;g.lights(1);const D_=window.DR??=G.draw,o=[];let t=0;g.perf=null;for(let s=0;s<Math.min(n,L.length);s++){const T1=D*(s+.6)/L.length;G.draw=()=>{};while(t<T1){g.tickOnly(.05);if(pf)pf.tick(.05);t+=.05}g.shot=null;const S=L[s];g.camFn=(d,c)=>{c.position.set(...S.a).lerp(new c.position.constructor(...S.b),.5);const h=g.h(c.position.x,c.position.z)+.5;if(c.position.y<h)c.position.y=h;if(c.fov!=g.fov){c.fov=g.fov;c.updateProjectionMatrix()}const l=new c.position.constructor(...S.l).lerp(new c.position.constructor(...S.m),.5);c.lookAt(l)};g.focus={x:S.l[0],y:S.l[1],z:S.l[2]};G.draw=D_;g.frame(.001);if(!window.SN?.[b.set])await (await import('/game/js/world.js')).texReady(20000);if(!window.W1||!window.SN?.[b.set]){(window.SN??={})[b.set]=1;await new Promise(r=>setTimeout(r,1500));g.frame(.001);window.W1=1}o.push(g.cv.toDataURL('image/jpeg',.9).slice(23))}return [o,t1|0,!!pf]}}""")
rows=[]; n=int(__import__('os').environ.get('N','3'))
for a in sys.argv[3:]:
    id,ix=(a.split(':')+[None])[:2]; N=g.evaluate("id=>F.FILM[id].b.length",id)
    for i in ([int(x) for x in ix.split(',')] if ix else range(N)):
        try: o,ms,ok=g.evaluate("a=>BT(...a)",[id,i,n])
        except Exception as e: print('HATA',id,i,str(e)[:500]); continue
        c=g.evaluate("([a,i])=>P.CAST[a][i]+' '+F.FILM[a].b[i].set",[id,i]); S=(560,315) if q>1 else (440,248)
        r=[cv2.resize(cv2.imdecode(np.frombuffer(base64.b64decode(x),np.uint8),1),S,interpolation=cv2.INTER_AREA) for x in o]
        while len(r)<n: r.append(np.zeros((S[1],S[0],3),np.uint8))
        cv2.putText(r[0],f'{id}.{i} {c}{"" if ok else " (yer yok)"}',(6,20),0,.55,(0,0,0),3); cv2.putText(r[0],f'{id}.{i} {c}{"" if ok else " (yer yok)"}',(6,20),0,.55,(255,255,255),1); rows.append(np.hstack(r)); print(id,i,c,ms,ok,flush=True)
col=1 if len(rows)<9 else 2; h=(len(rows)+col-1)//col
while len(rows)<col*h: rows.append(rows[-1]*0)
cv2.imwrite(sys.argv[1],np.hstack([np.vstack(rows[k*h:(k+1)*h]) for k in range(col)])); b.close();p.stop()
