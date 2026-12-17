# uso: exec(open('sonido_kit.py').read()) ; agregar efectos ; mezclar()
import json,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=44100;G=json.load(open('guia.json'));D=G['D'];S=G['S'];n=int(sr*D);t=np.arange(n)/sr;g=np.random.default_rng(3)
a=lambda i:S[i]['a'];b=lambda i:S[i]['b']
def f(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,'high',fs=sr,output='sos'),x)
    if hi:x=sosfilt(butter(o,hi,'low',fs=sr,output='sos'),x)
    return x
def env(s,e,i=.5,o=.5):return np.clip((t-s)/i,0,1)*np.clip((e-t)/o,0,1)
L=np.zeros((n,2),np.float32);N=lambda m:g.standard_normal(m)

def pad(s,e,fr,v,i=2.5,o=2.5):
    m=(t>=s)&(t<=e);u=t[m];x=sum(np.sin(2*np.pi*q*u+k)*(.8 if k%2 else 1)+.35*np.sin(2*np.pi*q*1.004*u) for k,q in enumerate(fr))*v*(1+.18*np.sin(u*.45));x*=np.clip((u-s)/i,0,1)*np.clip((e-u)/o,0,1);L[m,0]+=x*.95;L[m,1]+=np.roll(x,400)*.95
def put(at,x,v=1,p=.5):
    i=int(at*sr);i=max(i,0);k=min(len(x),n-i)
    if k>0:L[i:i+k,0]+=x[:k]*v*(1-p)*1.4;L[i:i+k,1]+=x[:k]*v*p*1.4
tt=lambda d:np.arange(int(d*sr))/sr
def thud(q=70,d=.35):u=tt(d);return np.sin(2*np.pi*q*u*np.exp(-u*3))*np.exp(-u*16)+f(N(len(u)),80,600)*np.exp(-u*40)*.5
def creak(d=.8):
    u=tt(d);ph=2*np.pi*np.cumsum(300+90*np.sin(u*5)+N(len(u)).cumsum()*.02)/sr
    return f(np.sign(np.sin(ph))*(g.random(len(u))<.5)*np.sin(np.pi*u/d)**2,350,2200)*.5
def click(q=2400,v=1):u=tt(.06);return(f(N(len(u)),1200,7000)*np.exp(-u*120)+np.sin(2*np.pi*q*.35*u)*np.exp(-u*80)*.5)*v
def beep(q,d=.12):u=tt(d);return np.sin(2*np.pi*q*u)*np.clip(u/.006,0,1)*np.clip((d-u)/.02,0,1)
def stat(d,v=1):u=tt(d);return f(N(len(u)),700,3400)*np.clip(u/.01,0,1)*np.clip((d-u)/.04,0,1)*v
def woosh(d=.7):u=tt(d);return f(N(len(u)),200,1800)*np.sin(np.pi*u/d)**2

w=lambda i,k:[x[1] for x in S[i]['w'] if x[0].lower().startswith(k)][0]
br=lambda lo,hi,o=2:f(N(n),lo,hi,o).astype(np.float32)
ad=lambda x:L.__iadd__(x[:,None].astype(np.float32))
def ring(q,d,v=1):u=tt(d);return sum(np.sin(2*np.pi*q*r*u)*np.exp(-u*(3+2*i))/(i+1) for i,r in enumerate([1,2.76,5.4,8.9]))*v
def snap(v=1):
    u=tt(1.6);return(f(N(len(u)),900,9000)*np.exp(-u*45)+np.sin(2*np.pi*(1500*np.exp(-u*7)+120)*u)*np.exp(-u*5)*.5+ring(310,1.6)*.35+np.sin(2*np.pi*55*u)*np.exp(-u*9)*.9)*v
def casco(d=1.8,q=90):
    u=tt(d);ph=2*np.pi*np.cumsum(q+22*np.sin(u*2.1)+N(len(u)).cumsum()*.01)/sr;x=np.sign(np.sin(ph))*(.4+.6*g.random(len(u)));return f(f(x,90,700)*np.sin(np.pi*u/d)**1.5,60,600)
def burb(d,v=1):
    x=np.zeros(int(d*sr))
    for s in np.arange(0,d-.15,.035):
        s+=g.random()*.03;q=250+g.random()*900;u=tt(.05+.06*g.random());i=int(s*sr);y=np.sin(2*np.pi*(q*u+q*3*u*u))*np.exp(-u*40)*g.random();m=min(len(y),len(x)-i);x[i:i+m]+=y[:m]
    return x*v
def gota():u=tt(.25);return np.sin(2*np.pi*(1500*u+2600*u*u))*np.exp(-u*32)
def resp(d=1.5,alta=1):u=tt(d);return f(N(len(u)),350*alta,1500*alta)*np.sin(np.pi*u/d)**2
def clac(v=1):
    u=tt(2.2);return(ring(212,2.2)*.8+ring(431,2.2)*.35+np.sin(2*np.pi*48*u)*np.exp(-u*5)*1.1+f(N(len(u)),700,6000)*np.exp(-u*55)*.8)*v
def boom(q=40,d=2.6):u=tt(d);return np.sin(2*np.pi*q*u*np.exp(-u*.35))*np.exp(-u*1.9)+f(N(len(u)),40,700)*np.exp(-u*3.2)*.7
def corazon(s,e,per,v):
    while s<e:put(s,thud(52,.35),v);put(s+.24,thud(46,.3),v*.65);s+=per
def timbre(d=.9):u=tt(d);return(np.sin(2*np.pi*1320*u)+np.sin(2*np.pi*1660*u)+.5*np.sin(2*np.pi*2900*u))*(np.sin(2*np.pi*20*u)>0)*np.clip(u*30,0,1)*np.clip((d-u)*8,0,1)

FIN='''v=wavfile.read('voz.wav')[1].astype(np.float32)[:n]/32768;v=np.pad(v,(0,n-len(v)))
v=f(v,75);v/=np.percentile(np.abs(v[np.abs(v)>.02]),99);v=np.tanh(v*.9)
env_=np.sqrt(np.maximum(sosfilt(butter(1,3,fs=sr,output='sos'),v**2),0));duck=1-.5*np.clip(env_*5,0,1)
M=L*1.15*duck[:,None]+v[:,None]*.62;M*=np.clip((D-.2-t)/.5,0,1)[:,None];M=np.tanh(M*1.05);M*=.89/np.abs(M).max()
wavfile.write('mezcla.wav',sr,(M*32767).astype(np.int16))
print('voz rms',20*np.log10(np.sqrt(np.mean((v*.62)[env_>.05]**2))),'fondo rms con voz',20*np.log10(np.sqrt(np.mean((L*1.15*duck[:,None])[env_>.05]**2))))
'''
def mezclar():
    g_=globals();exec(FIN,g_);r_=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9);B=(g_['L']*1.15*g_['duck'][:,None]).mean(1);v=g_['v']
    print('frases con poco margen',[(i,round(r_(v[int(s['a']*sr):int(s['b']*sr)]*.62)-r_(B[int(s['a']*sr):int(s['b']*sr)]),1)) for i,s in enumerate(S) if r_(v[int(s['a']*sr):int(s['b']*sr)]*.62)-r_(B[int(s['a']*sr):int(s['b']*sr)])<9])
