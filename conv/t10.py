import sys; sys.path.insert(0,'conv'); from h import *
p,b,g=start(ch=4,lang='tr',hero='boy',w=1100,h=620)
g.evaluate("G.abort();G.freeze=false;document.querySelector('#help').hidden=true;G.camera;0")
g.evaluate("(()=>{const c=G.camel.o.position;G.place(c.x-3,c.z-3,.6);G.yaw=-2.2;G.dist=5;G.pitch=.1;G.place(c.x-4.5,c.z-1,1.2);G.yaw=-1.4})()"); g.evaluate('sim(.8)'); snap(g,'z1.png')
g.evaluate("(()=>{const h=G.horse.o;G.p.o.position.copy(h.position);G.p.o.rotation.y=Math.PI;h.rotation.y=Math.PI;G.yaw=0;G.mountUp(G.horse);G.keys.u=1;G.keys.run=1})()"); g.evaluate('sim(2.6)'); snap(g,'z2.png'); g.evaluate('G.yaw+=1.3;0'); g.evaluate('sim(.2)'); snap(g,'z3.png'); print(g.evaluate('[G.spd,G.cam.fov,G.rush]'))
g.evaluate("G.keys={};G.dismount();G.jump();0"); g.evaluate('sim(.3)'); print('air',g.evaluate('[G.air,G.gyo]')); snap(g,'z4.png')
b.close();p.stop()
