# tek kare: one.py out.jpg q set@sky[:fov] ax,ay,az lx,ly,lz ...
import sys,base64,cv2,numpy as np; sys.path.insert(0,'conv'); from h import *
q=int(sys.argv[2]); p,b,g=start(w=1100,h=620,q=q); g.set_default_timeout(300000); rows=[]
A=sys.argv[3:]
for i in range(0,len(A),3):
    st,a,l=A[i:i+3]; s,k=st.split('@')
    x=g.evaluate("""async([s,k,a,l])=>{for(const i of ['home','cine','fade'])document.getElementById(i).style.display='none';const F=await import('/game/js/film.js'),g=G;if(window.LS!=s){await F.stage(g,s,k,F.eraOf('t10'));window.LS=s}else g.sky.set(k);const D=window.DR??=G.draw;for(let j=0;j<12;j++){G.draw=()=>{};g.camFn=()=>{};g.frame(.05)}G.draw=D;g.hid=false;g.focus={x:+l[0],y:+l[1],z:+l[2]};g.camFn=(d,c)=>{c.position.set(...a.map(Number));c.lookAt(...l.map(Number))};g.shot={l:[],i:0};g.frame(.02);await new Promise(r=>setTimeout(r,1500));g.frame(.02);const t=performance.now();g.frame(.02);return [g.cv.toDataURL('image/jpeg',.9).slice(23),performance.now()-t,g.R.info.programs.length]}""",[s,k,a.split(','),l.split(',')])
    print(st,x[1:]); rows.append(cv2.resize(cv2.imdecode(np.frombuffer(base64.b64decode(x[0]),np.uint8),1),(1000,564)))
if len(rows)%2: rows.append(rows[-1]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(rows[i:i+2]) for i in range(0,len(rows),2)])); b.close();p.stop()
