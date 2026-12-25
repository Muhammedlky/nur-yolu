import sherpa_onnx as so,numpy as np,glob,difflib,re,time,sys,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
D=glob.glob('voices/sherpa-onnx-supertonic*')[0]+'/'
def mk():
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'),num_threads=2)))
def gen(t,tx,lang,sid,speed=1.0,steps=8):
    c=so.GenerationConfig(); c.sid=sid; c.speed=speed; c.num_steps=steps; c.extra={'lang':lang}; r=t.generate(tx,c); return np.array(r.samples,dtype=np.float32),r.sample_rate
W=glob.glob('voices/*whisper-small')[0]+'/'
def asr(lang): return so.OfflineRecognizer.from_whisper(encoder=W+'small-encoder.int8.onnx',decoder=W+'small-decoder.int8.onnx',tokens=W+'small-tokens.txt',language=lang,task='transcribe',num_threads=2)
norm=lambda s:re.sub(r'[^\w ]','',s.lower().replace('â','a').replace('î','i').replace('û','u').replace('i̇','i').replace('ё','е'))
def score(a,sr,R,ref):
    s=R.create_stream(); s.set_option('max_tokens_per_second','24'); s.accept_waveform(sr,a); R.decode_stream(s); h=s.result.text; return difflib.SequenceMatcher(None,norm(ref),norm(h)).ratio(),h
if __name__=='__main__':
    S={'tr':["Hazreti Nuh onları gece gündüz, gizlice ve açıkça çağırdı. Aralarında dokuz yüz elli yıl kaldı.","Rivayetlere göre Hazreti Adem toprağı işledi, ekip biçti. Haydi, sen de beş tohum ek!"],'ru':["Нух призывал их ночью и днём, тайно и открыто. Он пробыл среди них девятьсот пятьдесят лет.","По преданиям, Адам возделывал почву, сеял и собирал урожай. Давай и ты посади пять семян!"],'en':["Noah called them night and day, in secret and in the open. He stayed among them nine hundred and fifty years.","Traditions say that Adam worked the soil, sowing and harvesting. Come, plant five seeds too!"]}
    t=mk(); print('speakers',t.num_speakers)
    for lg,ss in S.items():
        R=asr(lg)
        for sid in range(t.num_speakers):
            q=[];d=0;t0=time.time();p=[]
            for x in ss:
                a,sr=gen(t,x,lg,sid); d+=len(a)/sr; q.append(score(a,sr,R,x)[0]); 
                f=np.abs(np.fft.rfft(a[:sr*3])); fr=np.fft.rfftfreq(len(a[:sr*3]),1/sr); b=(fr>75)&(fr<330); 
                z=a[sr:sr+int(.6*sr)]; ac=np.correlate(z,z,'full')[len(z)-1:]; lo,hi=int(sr/330),int(sr/75); p.append(sr/(lo+ac[lo:hi].argmax()))
            print(lg,sid,[round(v,3) for v in q],'dur',round(d,1),'pitch',[round(v) for v in p],'t',round(time.time()-t0,1),flush=True)
