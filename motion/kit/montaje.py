import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr=44100;F=json.load(open('voz/frases.json'));A={i:wavfile.read(f'voz/{i}.wav')[1].astype(float)/32768 for i in range(len(__import__('glob').glob('voz/*.wav')))}
C=json.load(open('pausas.json')) if __import__('os').path.exists('pausas.json') else {};gap={int(k):v for k,v in C.get('gap',{}).items()}
out=[];pos=0;S=[]
rng=np.random.default_rng(1)
def band(x,lo,hi):return sosfilt(butter(3,[lo,hi],'band',fs=sr,output='sos'),x)
def radio(x):
    y=np.tanh(band(x,420,2700)*5)*.42;e=np.convolve(np.abs(x),np.ones(900)/900,'same');n=band(rng.standard_normal(len(x)),600,3200)*.035
    return y+n*(.6+np.clip(e*8,0,1)*.4)
RAD={int(k):v for k,v in C.get('radio',{}).items()}
for i,f in enumerate(F):
    c=A[f['c']];same=lambda j:0<=j<len(F) and F[j]['c']==f['c']
    a=(F[i-1]['b']+f['a'])/2 if same(i-1) else 0; b=(f['b']+F[i+1]['a'])/2 if same(i+1) else len(c)/sr
    g=gap.get(i,0)+(0 if same(i-1) or i==0 else .25);pos+=g;out.append(np.zeros(int(g*sr)))
    x=c[int(a*sr):int(b*sr)].copy();k=min(220,len(x)//4);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k)
    pos=sum(map(len,out))/sr
    if i in RAD:
        e=len(x)
        if RAD[i]:
            w=[w for w in f['w'] if w[0].startswith(RAD[i])][-1];e=int((w[1]-a-.04)*sr)
        x[:e]=radio(x[:e])
    S.append(dict(a=round(pos+f['a']-a,3),b=round(pos+f['b']-a,3),t=f['t'],w=[[w[0],round(pos+w[1]-a,3)] for w in f['w']]));out.append(x)
out.append(np.zeros(int(4.5*sr)));v=np.concatenate(out);D=len(v)/sr
wavfile.write('voz.wav',sr,(v*32767).clip(-32768,32767).astype(np.int16))
h=sr//30;e=np.sqrt(np.convolve(v**2,np.ones(1500)/1500,'same'))[::h];json.dump(dict(D=round(D,3),S=S,env=[round(float(q),3) for q in e/e.max()]),open('guia.json','w'),ensure_ascii=False)
def ts(x):return f"{int(x//3600):02d}:{int(x//60)%60:02d}:{int(x)%60:02d},{int(x*1000)%1000:03d}"
open('subtitulos.srt','w').write('\n'.join(f"{i+1}\n{ts(s['a'])} --> {ts(s['b'])}\n{s['t']}\n" for i,s in enumerate(S)))
print('dur',D)
