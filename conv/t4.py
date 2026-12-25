import sys; sys.path.insert(0,'conv'); from h import *
# ses testi + köy
p,b,g=start(ch=1,lang='tr'); g.evaluate("window.STOP=0;(function l(){if(window.STOP)return;requestAnimationFrame(l)})()"); g.evaluate("G.draw=()=>{}"); g.evaluate("STOP=0")
g.wait_for_timeout(1000); a=g.evaluate("[document.getElementById('capt').textContent.slice(0,25),G.sayOn,G.t]"); g.wait_for_timeout(16000); print(a,g.evaluate("[document.getElementById('capt').textContent.slice(0,25),G.sayOn,G.t,G.fps]"))
g.keyboard.press('Escape'); g.wait_for_timeout(300); t1=g.evaluate('G.t'); g.wait_for_timeout(700); print('pause',t1==g.evaluate('G.t')); g.evaluate('shot()'); g.screenshot(path='v_pause.png'); g.keyboard.press('Escape')
g.evaluate('STOP=1;0'); g.evaluate("G.abort();G.mode='play';G.camFn=null;0"); g.evaluate('G.place(-6,-2,2.6)'); g.evaluate("G.yaw=.6;G.dist=4;G.pitch=.12;0"); g.evaluate('sim(.6)'); snap(g,'v1.png'); g.evaluate("G.yaw=2.2;0"); g.evaluate('G.place(10,-6,.5)'); g.evaluate("G.yaw=.9;0"); g.evaluate('sim(.6)'); snap(g,'v2.png')
b.close();p.stop()
# mobil + hayvanlar
p,b,g=start(ch=2,lang='tr',w=390,h=780,mobile=True,hero='boy'); snap(g,'m1.png')
for i in range(140):
    s=g.evaluate("[G.sayOn,!!G.target,!!G.goal,document.getElementById('objn').textContent,document.getElementById('objt').textContent]")
    if 'çift' in s[4] and not s[0] and g.evaluate("!!window.F||(window.F=0,0)")==0 and g.evaluate("G.items&&G.items.filter(i=>i.done).length")==2: break
    if s[0]: g.evaluate('G.skip()'); g.evaluate('sim(.4)')
    elif s[1]: g.evaluate('G.press()'); g.evaluate('sim(3.8)'); g.wait_for_timeout(100)
    elif s[2] and i%6==5: g.evaluate('G.p.o.position.set(G.goal[0]+.8,0,G.goal[1]+.9)'); g.evaluate('sim(.3)')
    elif s[2]: g.evaluate('walk(3)')
    else: g.evaluate('sim(.6)')
g.evaluate('G.yaw=G.p.o.rotation.y+.7;0'); g.evaluate('sim(2.2)'); snap(g,'m2.png'); print(i,s)
print('calls',g.evaluate("(()=>{G.hi=false;G.R.info.autoReset=true;G.R.render(G.scene,G.cam);return G.R.info.render})()"), g.evaluate('document.documentElement.scrollWidth'))
g.evaluate("document.querySelector('#pb').click();document.querySelector('#pq').click()"); g.evaluate("STOP=0"); g.wait_for_timeout(6000); g.evaluate("STOP=1"); g.screenshot(path='m3.png'); g.evaluate("document.querySelector('#mb').click()"); g.evaluate('shot()'); g.screenshot(path='m4.png')
b.close();p.stop()
