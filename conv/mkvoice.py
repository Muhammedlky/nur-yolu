import json,glob,os,shutil,subprocess
idx={}
import numpy as np
def mrg():
    for lg in ('tr','en','ru'):
        for a,b in (('quiz','qx'),('words','wx')):
            A,B=f'conv/v4/{a}_{lg}',f'conv/v4/{b}_{lg}'
            if not(os.path.exists(A+'.json') and os.path.exists(B+'.json')): continue
            J=json.load(open(A+'.json')); X=json.load(open(B+'.json'))
            Y={k:v for k,v in X.items() if k not in J}   # yalnız ana pakette olmayan yeni cümleler eklenir
            if not Y: continue
            P=[np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',x+'.mp3','-ac','1','-ar','32000','-f','s16le','-']),np.int16) for x in (A,B)]; B_=[P[0]]; n=len(P[0])
            for k,v in Y.items(): c=P[1][int(v[0]*32000):int((v[0]+v[1]+.2)*32000)]; J[k]=[round(n/32000,2)]+v[1:]; B_.append(c); n+=len(c)
            subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar','32000','-ac','1','-i','-','-b:a','64k','conv/_t.mp3'],input=np.concatenate(B_).tobytes(),check=True); os.replace('conv/_t.mp3',A+'.mp3')
            json.dump(J,open(A+'.json','w'))
mrg()
for d in ('conv/v','conv/v3','conv/v4'):
    for f in sorted(glob.glob(d+'/*_*.json')):
        n=os.path.basename(f)[:-5]
        if n.startswith(('bad','qx','wx')): continue
        if d=='conv/v4' and n.split('_')[0] in ('quiz','words') and not os.path.exists(f'conv/v4/{n}.mp3'): continue
        idx[n]=(d,json.load(open(f)))
def yap(n):
    d=idx[n][0]
    o=f'game/audio/{n}.mp3'; s=f'{d}/{n}.mp3'
    if not os.path.exists(s) and os.path.exists(o): return  # ham kayıt depoda yok: oyundaki ses aynen kalır
    if d in ('conv/v3','conv/v4'):
        c=f'conv/v6/{n}.mp3'; os.makedirs('conv/v6',exist_ok=True)
        if not os.path.exists(c) or os.path.getmtime(c)<os.path.getmtime(s): subprocess.run(['ffmpeg','-y','-loglevel','error','-i',s,'-af','aresample=32000:filter_size=64','-ac','1','-c:a','libmp3lame','-b:a','40k','-cutoff','12500','-compression_level','0',c],check=True)
        shutil.copy(c,o); return
    c=f'conv/vm/{n}.mp3'; os.makedirs('conv/vm',exist_ok=True)
    if not os.path.exists(c): subprocess.run(['ffmpeg','-y','-loglevel','error','-i',s,'-af','treble=g=2.5:f=8000,deesser=i=0.2,aecho=0.9:0.25:23|41:0.06|0.04,loudnorm=I=-17:TP=-1.5:LRA=9','-ac','1','-ar','44100','-b:a','64k',c],check=True)
    shutil.copy(c,o)
from concurrent.futures import ThreadPoolExecutor
list(ThreadPoolExecutor(os.cpu_count()).map(yap,idx))
idx={k:v[1] for k,v in sorted(idx.items())}
def hiz(n):
    h=open(f'game/audio/{n}.mp3','rb').read(60)[45:49]; assert h[0]==255 and (h[2]>>2&3)==2,('kare duzeni degisti (sound.js kirp)',n); return [0,32,40,48,56,64,80,96,112,128,160][h[2]>>4]
K={n:hiz(n) for n in idx}; K={n:k for n,k in K.items() if k!=40}
open('game/js/voices.js','w').write('// Her cümlenin başlangıcı, süresi ve cümle içi zamanları (sn)\nexport const VOICE='+json.dumps(idx,separators=(',',':')).replace('}},"','}},\n"').replace('},"','},\n"')+';\nexport const KBPS='+json.dumps(K)+';\n'); print(len(idx),[k for k in idx])
