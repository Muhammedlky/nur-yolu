import sys; sys.path.insert(0,'conv'); from h import *
ch=int(sys.argv[1]); hero=sys.argv[2]
p,b,g=start(ch=ch,hero=hero)
for _ in range(3): g.evaluate('G.skip()'); g.evaluate('sim(.6)')
g.evaluate("document.querySelector('#cap').style.opacity=0;0"); g.evaluate('G.yaw=G.p.o.rotation.y+.4;G.dist=2.7;G.pitch=.06;0'); g.evaluate('sim(1.2)'); snap(g,'q1.png')
g.evaluate('G.dist=4.4;G.yaw=0;G.pitch=.12;G.keys.u=1;0'); g.evaluate('sim(1.6)'); snap(g,'q2.png'); print(g.evaluate("(()=>{G.R.info.autoReset=false;G.R.info.reset();G.R.render(G.scene,G.cam);const r={...G.R.info.render};G.R.info.autoReset=true;return r})()"))
if ch==1: g.evaluate('G.keys={};G.place(-15,-1,2.9);G.dist=4;0'); g.evaluate('sim(1)'); snap(g,'q3.png')
else: g.evaluate('G.keys={};G.yaw=1.7;0'); g.evaluate('sim(1)'); snap(g,'q3.png')
b.close();p.stop()
