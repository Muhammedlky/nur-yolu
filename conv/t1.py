import sys
from playwright.sync_api import sync_playwright
p=sync_playwright().start(); b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']); g=b.new_page(viewport={'width':1100,'height':640})
g.on('console',lambda m:print('C',m.type,m.text[:600]) if m.type in('error','warning') else None); g.on('pageerror',lambda e:print('ERR',str(e)[:600]))
g.goto('http://localhost:8123/game/index.html'); 
try: g.wait_for_function('window.READY',timeout=150000)
except Exception as e: print('TO')
g.evaluate('STOP=1'); g.wait_for_timeout(1500); g.evaluate('G.frame(.03)'); g.screenshot(path='s_home.png')
g.click('#start'); g.wait_for_timeout(600); g.screenshot(path='s_map.png')
g.evaluate('G.R.info.reset?.()'); print(g.evaluate('G.R.info.render'),g.evaluate('document.documentElement.scrollWidth'))
b.close(); p.stop()
