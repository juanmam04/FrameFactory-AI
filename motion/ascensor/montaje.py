import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr=44100;F=json.load(open('voz/frases.json'));A={i:wavfile.read(f'voz/{i}.wav')[1].astype(float)/32768 for i in range(4)}
gap={0: 1.2, 3: 0.3, 4: 0.2, 5: 0.5, 6: 0.5, 8: 0.6, 9: 0.3, 10: 0.4, 12: 0.5, 13: 0.3, 14: 0.3, 16: 0.7, 17: 0.2, 19: 0.8, 20: 1.8, 22: 0.3, 24: 0.4, 27: 0.2, 28: 0.5, 30: 1.0, 31: 0.5, 33: 0.4, 34: 0.3, 35: 0.3, 36: 0.4, 37: 0.7, 38: 0.5, 39: 0.7, 41: 0.5, 44: 0.4, 47: 0.4, 49: 0.4, 50: 0.4, 51: 0.5, 52: 0.8, 54: 0.5, 57: 0.7, 58: 0.6, 59: 2.0, 61: 1.0, 62: 0.4, 63: 1.5, 64: 0.3, 65: 0.4, 67: 0.6, 68: 0.5, 70: 0.6, 72: 0.2, 74: 0.5, 75: 1.8, 77: 1.6, 78: 0.3, 79: 0.2, 80: 0.5, 82: 0.5, 83: 0.4, 85: 0.3, 86: 0.5, 87: 0.5, 88: 1.4, 89: 1.2, 91: 0.6, 93: 0.4, 94: 0.5, 97: 0.6, 99: 0.3, 100: 2.4, 101: 0.5, 102: 0.3, 103: 0.8, 105: 0.7, 106: 0.6, 107: 0.9, 108: 0.6, 109: 0.6, 110: 1.0}
out=[];pos=0;S=[]
rng=np.random.default_rng(1)
def band(x,lo,hi):return sosfilt(butter(3,[lo,hi],'band',fs=sr,output='sos'),x)
def radio(x):
    y=np.tanh(band(x,420,2700)*5)*.42;e=np.convolve(np.abs(x),np.ones(900)/900,'same');n=band(rng.standard_normal(len(x)),600,3200)*.035
    return y+n*(.6+np.clip(e*8,0,1)*.4)
RAD={}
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
