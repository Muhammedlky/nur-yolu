# qx/wx paketlerini quiz/words paketlerine ekler
import json,subprocess,os,sys
for lg in ('tr','en','ru'):
    for a,b in (('quiz','qx'),('words','wx')):
        d='conv/v3' if os.path.exists(f'conv/v3/{a}_{lg}.json') else 'conv/v'
        J=json.load(open(f'{d}/{a}_{lg}.json')); X=json.load(open(f'conv/v3/{b}_{lg}.json'))
        if any(k in J for k in X): continue
        src=f'{d}/{a}_{lg}.mp3'
        dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]))
        if d=='conv/v': src=f'conv/vm/{a}_{lg}.mp3'
        pcm=[subprocess.check_output(['ffmpeg','-loglevel','error','-i',s,'-ac','1','-ar','44100','-f','s16le','-']) for s in (src,f'conv/v3/{b}_{lg}.mp3')]
        off=len(pcm[0])/2/44100
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar','44100','-ac','1','-i','-','-b:a','64k',f'conv/v3/_t.mp3'],stdin=subprocess.PIPE); p.communicate(pcm[0]+pcm[1])
        os.rename('conv/v3/_t.mp3',f'conv/v3/{a}_{lg}.mp3')
        for k,v in X.items(): J[k]=[round(v[0]+off,2)]+v[1:]
        json.dump(J,open(f'conv/v3/{a}_{lg}.json','w')); print(a,lg,off)
    for b in ('qx','wx'): 
        for e in ('json','mp3'): os.rename(f'conv/v3/{b}_{lg}.{e}',f'conv/x_{b}_{lg}.{e}')
