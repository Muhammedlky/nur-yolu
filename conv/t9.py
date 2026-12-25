import sys; sys.path.insert(0,'conv'); from h import *
p,b,g=start(ch=0,lang='tr',w=720,h=360,q=0)
g.evaluate("G.draw=()=>{}"); g.mouse.click(250,150); g.evaluate("STOP=0")
for i in range(8):
    g.wait_for_timeout(1500); print(g.evaluate("[+G.t.toFixed(1),document.querySelector('#capt .on')?.textContent,document.querySelectorAll('#capt .was').length,G.sayOn,Math.round(G.fps)]"))
print(g.evaluate("import('/game/js/sound.js').then(async S=>{S.unlock();await S.music('adventure');return [S.opt,performance.getEntriesByType('resource').filter(r=>/audio/.test(r.name)).map(r=>r.name.split('/').pop()+' '+Math.round(r.duration)+'ms')]})"))
g.keyboard.press('Space'); g.wait_for_timeout(200); print('air',g.evaluate("[G.air,G.gyo]"))
b.close();p.stop()
