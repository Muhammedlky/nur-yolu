import base64,glob,os
from playwright.sync_api import sync_playwright
N='/src/tilakverse-assets/quaternius/'
nat=[N+'stylized-nature-megakit/FBX/'+n+'.fbx' for n in ['Grass_Wispy_Tall','Flower_3_Group','Flower_4_Group','Fern_1']]
def save(n,b): open('conv/out/'+n,'wb').write(base64.b64decode(b)); print(n,os.path.getsize('conv/out/'+n))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader']); g=b.new_page(); g.on('console',lambda m:print('C',m.text[:200])); g.on('pageerror',lambda e:print('E',e))
    g.goto('http://localhost:8123/conv/conv.html'); g.wait_for_function('window.ready')
    r=g.evaluate('f=>nature(f)',nat); save('nature.glb',r[0]); [print(i) for i in r[1]]
