import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr=44100;F=json.load(open('voz/frases.json'));A={i:wavfile.read(f'voz/{i}.wav')[1].astype(float)/32768 for i in range(5)}
gap={0: 1.8, 2: 0.3, 3: 0.3, 4: 0.5, 5: 0.9, 6: 0.2, 7: 0.4, 8: 0.2, 10: 0.6, 11: 0.4, 12: 0.5, 13: 0.7, 14: 0.7, 15: 1.2, 16: 0.6, 18: 0.7, 20: 0.7, 22: 0.8, 24: 0.3, 25: 1.0, 26: 0.5, 27: 2.6, 28: 0.5, 29: 0.8, 31: 0.3, 33: 0.9, 34: 0.6, 36: 0.3, 37: 0.5, 38: 0.4, 39: 0.4, 40: 0.5, 43: 0.7, 44: 1.1, 46: 0.2, 47: 0.2, 48: 0.7, 49: 0.6, 51: 0.4, 52: 0.6, 53: 0.4, 54: 0.5, 56: 0.7, 57: 1.2, 59: 0.3, 60: 0.6, 61: 0.3, 63: 0.3, 64: 0.6, 65: 0.4, 66: 0.3, 67: 0.4, 68: 0.7, 71: 0.4, 72: 0.2, 74: 0.6, 75: 0.4, 76: 1.0, 78: 0.4, 79: 0.7, 81: 0.4, 82: 0.7, 83: 0.3, 84: 0.8, 85: 1.0, 86: 0.6, 88: 0.5, 89: 0.3, 90: 0.4, 91: 1.0, 92: 0.7, 93: 0.7, 94: 2.0, 95: 0.7, 97: 0.4, 98: 0.3, 99: 0.6, 101: 0.8, 103: 0.3, 104: 0.6, 107: 0.7, 108: 0.4, 109: 0.9, 110: 0.5, 111: 0.7, 112: 0.9, 113: 1.3, 114: 0.5, 117: 0.7, 119: 0.5, 120: 1.0, 121: 0.3, 122: 1.4, 123: 0.3, 124: 0.5, 125: 0.8, 126: 0.7, 127: 0.6, 128: 1.0, 130: 0.5, 131: 1.3, 134: 0.6, 135: 0.5, 136: 0.6, 137: 0.3, 139: 0.4, 140: 0.8, 141: 1.2, 142: 0.6, 143: 0.3, 146: 0.3, 147: 0.8, 148: 0.7, 149: 0.7, 150: 1.5, 152: 0.3, 153: 0.8, 154: 1.5, 155: 0.4, 157: 1.0, 158: 0.4, 159: 1.4, 160: 2.2, 161: 0.3, 162: 0.2, 163: 0.2, 164: 0.2, 165: 1.0, 166: 0.4, 167: 0.3, 168: 0.7, 170: 0.8, 171: 0.4, 173: 0.5, 174: 1.0, 176: 0.3, 177: 1.2, 178: 0.4, 179: 1.2}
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
