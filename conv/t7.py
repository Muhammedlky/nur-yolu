import sys; sys.path.insert(0,'conv'); from h import *
from playwright.sync_api import sync_playwright
p=sync_playwright().start(); b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']); g=b.new_page(viewport={'width':1100,'height':640})
g.on('console',lambda m:print('C',m.text[:700]) if m.type=='error' or m.type=='warning' and 'ReadPixels' not in m.text else None); g.on('pageerror',lambda e:print('ERR',str(e)[:900],(e.stack or '')[:600]))
g.add_init_script("localStorage.setItem('nuryolu_q','2')")
g.goto('http://localhost:8123/game/index.html'); g.wait_for_function('window.READY',timeout=80000); g.evaluate(JS); g.wait_for_timeout(700); snap(g,'h1.png')
g.click('#start'); g.wait_for_timeout(500); g.screenshot(path='h2.png'); g.evaluate("document.querySelectorAll('#tabs button')[3].click()"); g.wait_for_timeout(400); g.screenshot(path='h3.png')
g.evaluate("document.querySelectorAll('.node')[1].click();document.querySelector('#dp').click()"); g.wait_for_timeout(900); g.screenshot(path='h4.png'); g.click('#lnext'); g.wait_for_timeout(400); 
for i in range(3): g.evaluate(f"document.querySelectorAll('.ww button')[{i}].click()")
g.wait_for_timeout(300); g.screenshot(path='h5.png'); g.evaluate("document.querySelector('#lx').click()"); g.evaluate("document.querySelectorAll('.node')[5].click();document.querySelector('#dp').click()"); g.wait_for_timeout(300); g.click('#lnext'); g.wait_for_timeout(200); g.click('#lnext'); g.wait_for_timeout(300); g.screenshot(path='h6.png')
b.close();p.stop()
