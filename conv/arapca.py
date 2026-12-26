# Kelimelerin Arapça sesi: python3 conv/arapca.py <parça> <parça sayısı>; sonra python3 conv/arapca.py birlestir
# Her kelime iki kez okunur: önce tane tane (kadın sesi), sonra normal hızda (erkek sesi). Whisper ile en doğru okunan seçilir.
import sys,re,json,subprocess,os,pickle,difflib,numpy as np; sys.path.insert(0,'conv')
W=[l.split('|')[:2] for l in re.search(r'fromEntries\(`(.*?)`',open('game/js/arapca.js').read(),re.S)[1].split('\n')]
TMP=os.environ.get('TMPD','/tmp')+'/ar_'
if sys.argv[1]!='birlestir':
    import vt; t=vt.mk(); R=vt.asr('ar'); i,n=int(sys.argv[1]),int(sys.argv[2]); O={}
    N=lambda s:re.sub('[إأآٱ]','ا',re.sub(r'[^\u0621-\u064a]','',re.sub('[\u064b-\u0652\u0670]','',s))).replace('ة','ه').replace('ى','ي')
    def sc(a,sr,x):
        s=R.create_stream(); s.accept_waveform(sr,np.concatenate([np.zeros(sr//3,np.float32),a,np.zeros(sr//2,np.float32)])); R.decode_stream(s); h=s.result.text; return difflib.SequenceMatcher(None,N(x),N(h)).ratio(),h
    def trim(a,sr):
        k=np.where(np.abs(a)>.012)[0]; a=a[max(0,k[0]-sr//25):k[-1]+sr//8].copy(); m=sr//16; a[-m:]*=np.linspace(1,0,m); q=sr//80; a[:q]*=np.linspace(0,1,q); return a/np.abs(a).max()*.62
    old={}
    import glob
    for f in glob.glob(TMP+'?.pkl'): old.update(pickle.load(open(f,'rb')))
    WK=[(k,x) for k,x in W if k in old and min(b[0] for b in old[k][0])<.95] if len(sys.argv)>3 else W  # 3. değişken: yalnız zayıfları daha çok sesle dene
    for k,x in WK[i::n]:
        out=[]
        for j,(sids,sp) in enumerate((((0,3),.72),((7,2),.92)) if len(sys.argv)<4 else (((1,3,0,1),.8),((8,4,5,2,7),.85))):
            b=old[k][0][j] if len(sys.argv)>3 else None
            if b and b[0]>.95: out.append(b); continue
            for sid in sids:
                a,sr=vt.gen(t,x+'.','ar',sid,sp,10); a=trim(a,sr); q,h=sc(a,sr,x)
                if b is None or q>b[0]+.01: b=(q,h,sid,a)
                if q>.99: break
            out.append(b)
        O[k]=(out,sr); print(k,x,[(round(b[0],2),b[1].strip(),b[2],round(len(b[3])/sr,2)) for b in out],flush=True)
    pickle.dump(O,open(f"{TMP}{'z' if len(sys.argv)>3 else ''}{i}.pkl",'wb'))
else:
    import glob; O={}
    for f in sorted(glob.glob(TMP+'*.pkl')): O.update(pickle.load(open(f,'rb')))
    buf=[];p=0;M={}
    for k,_ in W:
        (a,b),sr=O[k]; a,b=(b,b) if a[0]<.9 and b[0]>.95 else (a,a) if b[0]<.85 and a[0]>.95 else (a,b); a,b=a[3],b[3]; g=np.zeros(int(.45*sr),np.float32); x=np.concatenate([a,g,b,np.zeros(int(.3*sr),np.float32)]); M[k]=[round(p/sr,3),round((len(a)+len(g)+len(b))/sr+.05,3),round((len(a)+len(g)*.6)/sr,3)]; buf.append(x); p+=len(x)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-ar','32000','-b:a','72k','game/audio/arapca.mp3'],input=np.concatenate(buf).astype(np.float32).tobytes(),check=True)
    s=open('game/js/arapca.js').read(); s=re.sub(r'\n// \[başlangıç.*','',s,flags=re.S).rstrip()+'\n// [başlangıç, süre, ikinci okuyuşun yeri] (conv/arapca.py yazar)\nexport const ARS='+json.dumps(M,separators=(',',':'))+';\n'; open('game/js/arapca.js','w').write(s); print(len(M),p/sr)
