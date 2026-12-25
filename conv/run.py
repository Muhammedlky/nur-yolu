import base64,glob,os
from playwright.sync_api import sync_playwright
N='/src/tilakverse-assets/quaternius/'
nat=[N+'stylized-nature-megakit/FBX/'+os.path.basename(f) for f in sorted(glob.glob('src/tilakverse-assets/quaternius/stylized-nature-megakit/FBX/*.fbx'))]+[N+f'stylized-nature-pack/FBX/PalmTree_{i}.fbx' for i in (1,2,3)]
def save(n,b): open('game/models/'+n,'wb').write(base64.b64decode(b)); print(n,os.path.getsize('game/models/'+n))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader']); g=b.new_page(); g.on('console',lambda m:print('C',m.text[:200])); g.on('pageerror',lambda e:print('E',e))
    g.goto('http://localhost:8123/conv/conv.html'); g.wait_for_function('window.ready')
    r=g.evaluate('f=>nature(f)',nat); save('nature.glb',r[0]); [print(i) for i in r[1]]
    for a in ['Sheep','Cow','Horse']:
        r=g.evaluate('f=>animal(f)',N+f'farm-animals/FBX/{a}.fbx'); save(a+'.glb',r[0]); print(r[1])
    for s in ['Male','Female']: save(s+'.glb',g.evaluate('s=>person(s)',s))
    save('anims.glb',g.evaluate('a=>anims(a[0],a[1])',[['Idle_Loop','Idle_Talking_Loop','Idle_Torch_Loop','Interact','Jog_Fwd_Loop','PickUp_Table','Walk_Loop','Fixing_Kneeling','Sword_Attack','Sitting_Idle_Loop','Jump_Loop'],['Farm_PlantSeed','Farm_Watering','Farm_Harvest','Idle_Lantern_Loop','TreeChopping_Loop','Walk_Carry_Loop','Idle_FoldArms_Loop']]))
