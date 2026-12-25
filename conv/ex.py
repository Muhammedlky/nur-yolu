# soru + sahnede gez: ex.py act idx lang prefix [m]
import sys,time; sys.path.insert(0,'conv'); from h import *
a,i,lg,pre=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]; m=len(sys.argv)>5
p,b,g=start(w=390 if m else 900,h=780 if m else 520,q=1,lang=lg,mobile=m); g.set_default_timeout(150000)
g.evaluate("window.STOP=0")
g.evaluate(f"document.querySelectorAll('#tabs button')[{a}].click()"); g.wait_for_timeout(400)
g.evaluate(f"(()=>{{const c=document.querySelectorAll('.cd')[{i}];if(!c.classList.contains('sel'))c.click()}})()"); g.wait_for_timeout(300); g.evaluate("window.STOP=1;document.querySelector('#hb .pri').click()")
g.wait_for_timeout(4000); g.evaluate("document.querySelector('#sfx').click()")
if a==0 and i<12: g.wait_for_function("!document.getElementById('intro').hidden"); g.wait_for_timeout(9000); g.screenshot(path=pre+'_0.png'); print('prolog->bolum',g.evaluate("document.getElementById('igo').disabled")); b.close();p.stop(); sys.exit()
for k in range(3):
    g.wait_for_function("document.querySelectorAll('#sg_ .pk button:not([disabled])').length>1"); g.wait_for_timeout(700); g.screenshot(path=f'{pre}_{k}.png')
    q=g.evaluate("document.querySelector('#sg_ h2').textContent")
    g.evaluate("(async()=>{const h=document.querySelector('#sg_ h2');for(const x of [...document.querySelectorAll('#sg_ .pk button')]){if(x.isConnected&&!x.disabled&&!document.querySelector('#sg_ .ok')){x.click();await new Promise(r=>setTimeout(r,200))}}})()"); g.wait_for_timeout(1900)
g.wait_for_selector('#sg_ .row'); g.wait_for_timeout(500); g.screenshot(path=pre+'_3.png')
g.evaluate("document.querySelector('#sg_ .row button').click()"); g.wait_for_function("!document.getElementById('igo').disabled&&!document.getElementById('intro').hidden"); g.evaluate("document.getElementById('igo').click()"); g.wait_for_timeout(900)
g.evaluate("sim(1)"); snap(g,pre+'_4.png'); print('hedef',g.evaluate("JSON.stringify(G.goal)"), 'orb',g.evaluate("G.orbs.length"))
for k in range(9):
    r=g.evaluate("walk(22)"); g.evaluate("sim(.6)")
    if k==0: snap(g,pre+'_5.png')
    s=g.evaluate("[document.getElementById('word').hidden,JSON.stringify(G.goal),document.getElementById('hud').hidden,document.getElementById('home').hidden,[...document.querySelectorAll('#hud button')].filter(b=>b.offsetParent).map(b=>b.id+':'+b.textContent.slice(0,14)).join('|')]"); print(k,r,s)
    if not s[3]: break
    if s[0]: g.evaluate("(()=>{const b=document.getElementById('act');b?.click();dispatchEvent(new KeyboardEvent('keydown',{code:'KeyE'}))})()"); g.evaluate("sim(.8)")
    if not g.evaluate("document.getElementById('word').hidden"):
        if k<2: g.screenshot(path=pre+f'_w{k}.png')
        g.evaluate("[...document.querySelectorAll('#word button')].at(-1).click()"); g.wait_for_timeout(400); g.evaluate("sim(.5)")
snap(g,pre+'_9.png'); b.close();p.stop()
