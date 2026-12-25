import subprocess,numpy as np,soundfile as sf,os
R='dl/moodist/public/sounds/'; O='game/audio/'; T='/tmp/x.wav'
def rd(f,ss=0,t=None,ch=2,sr=44100):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',R+f+'.mp3','-ac',str(ch),'-ar',str(sr),T],check=True); a,_=sf.read(T,always_2d=True); return a.astype(np.float32)
def wr(n,a,br='72k',sr=44100): sf.write(T,a,sr); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',T,'-b:a',br,O+n+'.mp3'],check=True); print(n,round(len(a)/sr,1),os.path.getsize(O+n+'.mp3')//1000,'KB')
def rms(a): return np.sqrt((a**2).mean())+1e-9
SR=44100; LEN={}
def loop(n,f,ss,t,lv=.07,x=1.5,br='72k'):
    a=rd(f,ss,t+x); k=int(x*SR); w=np.sqrt(np.linspace(0,1,k))[:,None]; b=a[:-k].copy(); m=min(k,len(b)); b[:k]=a[:k]*w+a[-k:]*w[::-1]; b*=lv/rms(b); p=np.abs(b).max(); b=np.tanh(b/.85)*.85 if p>.85 else b; LEN[n]=round(len(b)/SR,4); wr('l_'+n,np.concatenate([b,b[:int(.25*SR)]]),br)
loop('wind','nature/wind',12,22); loop('howl','nature/howling-wind',8,22); loop('river','nature/river',20,18); loop('fire','nature/campfire',30,18,.05); loop('rain','rain/heavy-rain',1,17,.08); loop('sea','nature/waves',10,24)
loop('birds','animals/birds',15,26,.05); loop('crickets','places/night-village',10,24,.04); loop('trees','nature/wind-in-trees',6,20,.05); loop('crowd','urban/crowd',8,22,.05); loop('sheep','animals/sheep',1,26,.045); loop('gulls','animals/seagulls',2,24,.04)
# tekli sesler: kayıttaki vuruşları bul, birleşik dosyaya diz
spr=[];idx={};pos=0
def put(k,a):
    global pos
    a=a.copy(); f=int(.012*SR); f0=int(.002*SR); a[:f0]*=np.linspace(0,1,f0)[:,None]; g=min(len(a)//3,int(.06*SR)); a[-g:]*=np.linspace(1,0,g)[:,None]; a*=.7/max(.05,np.abs(a).max()); idx.setdefault(k,[]).append([round(pos/SR,3),round(len(a)/SR,3)]); spr.append(a); spr.append(np.zeros((int(.05*SR),1),np.float32)); pos+=len(a)+int(.05*SR)
def hits(k,f,ss,t,n,ln,gap,pre=.015):
    a=rd(f,ss,t,1); e=np.convolve(np.abs(a[:,0]),np.ones(441)/441,'same'); got=[]; ee=e.copy(); 
    while len(got)<n and ee.max()>0:
        i=int(ee.argmax()); th=e[i]*.18; j=i
        while j>0 and i-j<int(.09*SR) and e[j]>th: j-=1
        got.append(j); ee[max(0,i-int(gap*SR)):i+int(gap*SR)]=0
    for j in got[:n]: s=max(0,j-int(pre*SR)); q=a[s:s+int(ln*SR)]; 
    for j in got[:n]:
        s=max(0,j-int(pre*SR)); q=a[s:s+int(ln*SR)]
        if len(q)>1000: put(k,q)
hits('step','nature/walk-on-gravel',2,60,7,.34,.4); hits('leaf','nature/walk-on-leaves',1,19,6,.36,.45); hits('drop','nature/droplets',2,45,4,.4,.4); hits('thunder','rain/thunder',0,68,3,6.5,8,.3); hits('paper','things/paper',0,17,2,.7,1); hits('chime','things/wind-chimes',0,80,3,2.4,3); hits('oar','transport/rowing-boat',0,25,2,1.2,2); hits('baa','animals/sheep',0,31,3,1.5,2.5,.1); hits('moo','animals/cows',0,59,2,2.2,4,.15); hits('gull','animals/seagulls',0,43,2,1.4,3,.1); 
a=rd('animals/horse-gallop',1,7.5,1); hits('hoof','animals/horse-gallop',.5,8,6,.2,.13,.01); put('gallop',a); put('splash',rd('nature/river',30,1.4,1)); put('bowl',rd('things/singing-bowl',0,5,1))
wr('sprite',np.concatenate(spr),'80k'); import json; open('game/js/sprite.js','w').write('// Gerçek kayıtlardan kesilmiş tekli sesler: ad → [başlangıç, süre]\nexport const SPR='+json.dumps(idx,separators=(',',':'))+';\nexport const LEN='+json.dumps(LEN)+';\n'); print({k:len(v) for k,v in idx.items()})
