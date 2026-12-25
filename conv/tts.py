import json,re,subprocess,numpy as np,sherpa_onnx,soundfile as sf,os
L=json.load(open('conv/lines.json')); V={'tr':'tr_TR-fahrettin-medium','en':'en_US-john-medium','ru':'ru_RU-dmitri-medium'}
FIX={'tr':[('â','a'),('î','i'),('û','u'),("Kur'an","Kuran"),('sübhanallah','sübhaanallah')],'en':[('ü','u'),('ö','o'),('ç','ch'),('ğ','g'),('Söğüt','Soghut'),("Qur'an",'Quran'),('Türkiye','Turkey')],'ru':[]}
def trim(a,th=.008):
    i=np.where(np.abs(a)>th)[0]; return a[max(0,i[0]-800):i[-1]+2200]
idx={}
for li,(lg,v) in enumerate(V.items()):
    d=f'voices/vits-piper-{v}/'
    t=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=d+v+'.onnx',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',noise_scale=.6,noise_scale_w=.75,length_scale=1.0),num_threads=2)))
    for ch,ls in L.items():
        buf=[];pos=0;m={}
        for k,tx in ls.items():
            s=tx[li]
            for a,b in FIX[lg]: s=s.replace(a,b)
            parts=[]
            for sen in re.split(r'(?<=[.!?])\s+',s):
                r=t.generate(sen,sid=0,speed=.93 if lg!='en' else .97); a=trim(np.array(r.samples,dtype=np.float32)); parts+= [a,np.zeros(int(r.sample_rate*.22),np.float32)]
            a=np.concatenate(parts); a*=.85/max(.1,np.abs(a).max()); m[k]=[round(pos/r.sample_rate,2),round(len(a)/r.sample_rate,2)]; a=np.concatenate([a,np.zeros(int(r.sample_rate*.35),np.float32)]); buf.append(a); pos+=len(a)
        sf.write('/tmp/x.wav',np.concatenate(buf),r.sample_rate)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/x.wav','-af','highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120:makeup=2,alimiter=limit=.95','-ac','1','-b:a','56k',f'game/audio/{ch}_{lg}.mp3'],check=True)
        idx[f'{ch}_{lg}']=m; print(ch,lg,round(pos/r.sample_rate),'s',os.path.getsize(f'game/audio/{ch}_{lg}.mp3')//1024,'KB',flush=True)
open('game/js/voices.js','w').write('// Ses dosyalarındaki her cümlenin başlangıcı ve süresi (sn)\nexport const VOICE='+json.dumps(idx,separators=(',',':')).replace('},"','},\n"')+';\n')
