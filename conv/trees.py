import base64,os,json
from playwright.sync_api import sync_playwright
os.makedirs('conv/out',exist_ok=True)
L=[['OakN','Oak Medium',{'lod':.6,'leaf':.75}],['OakF','Oak Medium',{'lod':.35,'leaf':.3,'single':1}],['AshN','Ash Medium',{'lod':.6,'leaf':.75}],['AshF','Ash Medium',{'lod':.35,'leaf':.3,'single':1}],['OakBig','Oak Large',{'lod':.7,'leaf':1}],['PineN','Pine Medium',{'lod':.6,'leaf':.7}],['PineF','Pine Medium',{'lod':.35,'leaf':.35,'single':1}],['AspenN','Aspen Medium',{'lod':.6,'leaf':.7}],['AspenF','Aspen Medium',{'lod':.35,'leaf':.3,'single':1}],['Bush1','Bush 1',{'lod':.5,'leaf':.5}],['Bush2','Bush 2',{'lod':.5,'leaf':.5}]]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader']); g=b.new_page(); g.on('pageerror',lambda e:print('E',e)); g.on('console',lambda m:print('C',m.text[:200]) if m.type=='error' else 0)
    g.goto('http://localhost:8123/conv/trees.html'); g.wait_for_function('window.ready',timeout=60000)
    r=g.evaluate('l=>make(l)',L); open('conv/out/trees.glb','wb').write(base64.b64decode(r[0])); print(len(r[0])*3//4)
    for i in r[1]:
        if len(i)==6 and isinstance(i[5],str) and i[5].startswith('data:'): open(f'conv/out/{i[0]}_{i[1]}.png','wb').write(base64.b64decode(i[5].split(',')[1])); i[5]='img'
        print(i)
