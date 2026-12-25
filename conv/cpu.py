import sys; sys.path.insert(0,'conv'); from h import *
src=open('conv/beat.py').read(); JS=src[src.find('g.evaluate("""')+14:src.find('""")\nrows')]
p,b,g=start(w=480,h=270,q=1); g.set_default_timeout(200000); g.evaluate(JS)
for id,i in [('s1',7),('s14',2),('s13',0),('t4',1),('p8',2)]:
    g.evaluate("a=>BT(...a)",[id,i,1])
    print(id,i,g.evaluate("""()=>{const D=G.draw;G.draw=()=>{};const t=performance.now();for(let k=0;k<60;k++){G.frame(.016);pf&&pf.tick(.016)}const a=(performance.now()-t)/60;G.draw=D;const n=G.R.info;n.autoReset=false;n.reset();G.frame(.001);const r={cpu_ms:+a.toFixed(2),cizim:n.render.calls,ucgen:n.render.triangles};n.autoReset=true;return r}"""),flush=True)
b.close();p.stop()
