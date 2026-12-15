import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr=44100;F=json.load(open('voz/frases.json'));A={i:wavfile.read(f'voz/{i}.wav')[1].astype(float)/32768 for i in range(6)}
gap={0:1.6,3:.5,7:.4,9:.5,12:.4,15:.4,16:.7,18:.6,22:.3,23:1.5,26:.5,30:.4,33:1.3,36:.4,44:.4,47:1.0,48:.5,49:.8,52:.4,54:.4,60:.4,63:.3,66:1.3,68:.6,70:.9,71:.5,76:1.4,77:.5,80:.3,82:1.8,84:.6,86:1.2,90:.4,94:.4,96:.6,97:1.6,99:1.2,104:.5,108:.5,111:.9,112:.2,114:.4,117:.5,124:.6,126:.9,127:.5,129:1.6,133:.3,134:.5,135:.4,138:.2,140:.2,141:.9,145:.3,148:.4,149:2,150:.4,152:.5,155:.6,157:.8,158:.5,160:1.3,161:.6,165:.8,166:.5}
out=[];pos=0;S=[]
rng=np.random.default_rng(1)
def band(x,lo,hi):return sosfilt(butter(3,[lo,hi],'band',fs=sr,output='sos'),x)
def radio(x):
    y=np.tanh(band(x,420,2700)*5)*.42;e=np.convolve(np.abs(x),np.ones(900)/900,'same');n=band(rng.standard_normal(len(x)),600,3200)*.035
    return y+n*(.6+np.clip(e*8,0,1)*.4)
RAD={76:None,82:None,83:None,99:'dice',111:'dice',113:None,126:None,133:None}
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
out.append(np.zeros(int(5*sr)));v=np.concatenate(out);D=len(v)/sr
wavfile.write('voz.wav',sr,(v*32767).clip(-32768,32767).astype(np.int16))
h=sr//30;e=np.sqrt(np.convolve(v**2,np.ones(1500)/1500,'same'))[::h];json.dump(dict(D=round(D,3),S=S,env=[round(float(q),3) for q in e/e.max()]),open('guia.json','w'),ensure_ascii=False)
def ts(x):return f"{int(x//3600):02d}:{int(x//60)%60:02d}:{int(x)%60:02d},{int(x*1000)%1000:03d}"
open('subtitulos.srt','w').write('\n'.join(f"{i+1}\n{ts(s['a'])} --> {ts(s['b'])}\n{s['t']}\n" for i,s in enumerate(S)))
print('dur',D)
