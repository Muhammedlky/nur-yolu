import json,glob,os,shutil,subprocess
idx={}
import numpy as np
def mrg():
    for lg in ('tr','en','ru'):
        for a,b in (('quiz','qx'),('words','wx')):
            A,B=f'conv/v4/{a}_{lg}',f'conv/v4/{b}_{lg}'
            if not(os.path.exists(A+'.json') and os.path.exists(B+'.json')): continue
            J=json.load(open(A+'.json')); X=json.load(open(B+'.json'))
            if not any(k in J for k in X):
                P=[subprocess.check_output(['ffmpeg','-loglevel','error','-i',x+'.mp3','-ac','1','-ar','44100','-f','s16le','-']) for x in (A,B)]; off=len(P[0])/88200
                p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar','44100','-ac','1','-i','-','-b:a','72k','conv/_t.mp3'],stdin=subprocess.PIPE); p.communicate(P[0]+P[1]); os.rename('conv/_t.mp3',A+'.mp3')
                for k,v in X.items(): J[k]=[round(v[0]+off,2)]+v[1:]
                json.dump(J,open(A+'.json','w'))
mrg()
for d in ('conv/v','conv/v3','conv/v4'):
    for f in sorted(glob.glob(d+'/*_*.json')):
        n=os.path.basename(f)[:-5]
        if n.startswith(('bad','qx','wx')): continue
        if d=='conv/v4' and n.split('_')[0] in ('quiz','words') and not os.path.exists(f"conv/v4/{'qx' if n[0]=='q' else 'wx'}_{n[-2:]}.json"): continue
        idx[n]=(d,json.load(open(f)))
for n,(d,_) in idx.items():
    o=f'game/audio/{n}.mp3'; s=f'{d}/{n}.mp3'
    if not os.path.exists(s) and os.path.exists(o): continue  # ham kayıt depoda yok: oyundaki ses aynen kalır
    if d in ('conv/v3','conv/v4'):
        c=f'conv/v6/{n}.mp3'; os.makedirs('conv/v6',exist_ok=True)
        if not os.path.exists(c) or os.path.getmtime(c)<os.path.getmtime(s): subprocess.run(['ffmpeg','-y','-loglevel','error','-i',s,'-af','aresample=32000:filter_size=64','-ac','1','-c:a','libmp3lame','-b:a','48k','-cutoff','13000','-compression_level','2',c],check=True)
        shutil.copy(c,o); continue
    c=f'conv/vm/{n}.mp3'; os.makedirs('conv/vm',exist_ok=True)
    if not os.path.exists(c): subprocess.run(['ffmpeg','-y','-loglevel','error','-i',s,'-af','treble=g=2.5:f=8000,deesser=i=0.2,aecho=0.9:0.25:23|41:0.06|0.04,loudnorm=I=-17:TP=-1.5:LRA=9','-ac','1','-ar','44100','-b:a','64k',c],check=True)
    shutil.copy(c,o)
idx={k:v[1] for k,v in sorted(idx.items())}
open('game/js/voices.js','w').write('// Her cümlenin başlangıcı, süresi ve cümle içi zamanları (sn)\nexport const VOICE='+json.dumps(idx,separators=(',',':')).replace('}},"','}},\n"').replace('},"','},\n"')+';\n'); print(len(idx),[k for k in idx])
