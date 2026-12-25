import sys; sys.path.insert(0,'conv'); from h import *
p,b,g=start(ch=0)
g.evaluate('sim(4)'); snap(g,'a1.png'); g.evaluate('G.skip()'); g.evaluate('sim(.5)'); snap(g,'a2.png')
g.evaluate('G.yaw+=2.6;G.dist=2.6;G.pitch=.05'); g.evaluate('sim(1)'); snap(g,'a3.png'); g.evaluate('G.dist=5'); print(g.evaluate('walk()')); g.evaluate('sim(1)'); g.evaluate('G.skip()'); g.evaluate('sim(1)'); snap(g,'a4.png'); g.evaluate('G.skip()'); g.evaluate('sim(20)'); snap(g,'a5.png')
print(g.evaluate('({goal:G.goal,say:G.sayOn,obj:document.getElementById("objt").textContent,mesh:G.R.info.render})'))
b.close();p.stop()
