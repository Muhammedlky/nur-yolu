import sys; sys.path.insert(0,'conv'); from h import *
mob=len(sys.argv)>1
p,b,g=start(w=390 if mob else 1366,h=780 if mob else 768,q=0,mobile=mob,lang='tr'); g.set_default_timeout(60000)
g.wait_for_timeout(2500); g.screenshot(path='h1.png')
g.evaluate("document.querySelectorAll('.cd')[4].click()"); g.wait_for_timeout(520); g.screenshot(path='h2.png'); g.wait_for_timeout(1600)
g.evaluate("document.querySelectorAll('#tabs button')[1].click()"); g.wait_for_timeout(1800); g.evaluate("document.querySelectorAll('.cd')[8].click()"); g.wait_for_timeout(2200); g.screenshot(path='h3.png')
g.evaluate("document.querySelector('#hb .pri').click()"); g.wait_for_timeout(1500); g.screenshot(path='h4.png'); g.wait_for_timeout(4500); g.screenshot(path='h5.png')
for _ in range(4): g.evaluate("document.querySelector('#snx').click()"); g.wait_for_timeout(700)
g.wait_for_selector('.pk button'); g.wait_for_timeout(900); g.screenshot(path='h6.png')
def right(n): 
    for k in range(3):
        g.evaluate(f"(()=>{{const b=[...document.querySelectorAll('.pk button')].filter(x=>!x.disabled)[0];b&&!document.querySelector('.pk .ok')&&b.click()}})()"); g.wait_for_timeout(350)
    g.wait_for_timeout(1700)
right(1); g.screenshot(path='h7.png'); right(2); g.screenshot(path='h8.png'); right(3); g.wait_for_timeout(1200); g.screenshot(path='h9.png')
print(g.evaluate("[document.documentElement.scrollWidth,innerWidth,document.querySelector('.wst')?.outerHTML.length]"))
g.evaluate("document.querySelectorAll('.sq .row button')[1].click()"); g.wait_for_timeout(1500); g.evaluate("document.querySelectorAll('#tabs button')[3].click()"); g.wait_for_timeout(2000); g.screenshot(path='h10.png'); g.evaluate("document.querySelector('#sb').click()"); g.wait_for_timeout(500); g.screenshot(path='h11.png')
b.close();p.stop()
