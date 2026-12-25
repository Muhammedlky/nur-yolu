import sys; sys.path.insert(0,'conv'); from h import *
p,b,g=start(w=1366,h=768,q=1); g.wait_for_timeout(1500)
g.evaluate("document.querySelectorAll('.cd')[6].click()")
for i,t in enumerate((420,250,250)): g.wait_for_timeout(t); g.screenshot(path=f'h{i+1}.png')
g.wait_for_timeout(1500); g.evaluate("document.querySelector('#hb .pri').click()"); g.wait_for_function("!document.querySelector('#igo').disabled",timeout=90000); g.wait_for_timeout(400); g.screenshot(path='h4.png')
g.evaluate("document.querySelector('#ix').click()"); g.wait_for_timeout(900); g.evaluate("document.querySelectorAll('#tabs button')[2].click()"); g.wait_for_timeout(2500); g.screenshot(path='h5.png'); g.evaluate("document.querySelectorAll('.cd')[7].click()"); g.wait_for_timeout(2500); g.screenshot(path='h6.png')
b.close();p.stop()
