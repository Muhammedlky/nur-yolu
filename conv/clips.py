import sys; sys.path.insert(0,'conv'); from h import *
JS2="""async(list)=>{const W=await import('/game/js/world.js'),A=await import('/game/js/actors.js');for(const i of ['home','cine','fade'])document.getElementById(i).style.display='none';const g=G;g.hid=false;g.mode='idle';g.clear();g.h=()=>0;g.w.add(W.terrain(()=>0,{dry:1.1}));g.sky.set('day');g.p.o.visible=false;await g.era('arab');g.p.o.visible=false;const L=[];const all=list||Object.keys(new A.Person('boy',{i:1}).act);all.forEach((n,i)=>{const p=new A.Person('boy',{i:1});p.o.position.set((i%10-4.5)*1.25,0,0);p.play(n,0);p.tick(+(window.TT||.6));g.w.add(p.o);L.push(p)});g.upd=[()=>{}];g.camFn=(d,c)=>{c.position.set(0,1.5,9.5);c.lookAt(0,.8,0);if(c.fov!=36){c.fov=36;c.updateProjectionMatrix()}};await sim(1.3);return all}"""
p,b,g=start(w=1400,h=800,q=2); g.set_default_timeout(120000)

all='Idle_Loop Walk_Loop Jog_Fwd_Loop Idle_Talking_Loop Talk2_Loop Look_Loop Sit_Chair_Loop Walk_Carry_Loop Carry_Idle_Loop Headload_Walk_Loop Pick_Ground Use Wave_Loop Cheer_Loop Clap_Loop Sweep_Loop Point Sleep_Loop Guard_Loop Ride_Loop Row_Loop Push Fixing_Kneeling Idle_Torch_Loop Interact Jump_Loop PickUp_Table Sitting_Idle_Loop Sword_Attack Farm_Harvest Farm_PlantSeed Farm_Watering Idle_FoldArms_Loop Idle_Lantern_Loop TreeChopping_Loop'.split()
import cv2,numpy as np
o=[]
for i in range(0,35,9):
    g.evaluate(JS2,all[i:i+9]); snap(g,'c.png'); im=cv2.imread('c.png'); o.append(im[200:700])
cv2.imwrite('clips.jpg',np.vstack(o)); b.close();p.stop()
