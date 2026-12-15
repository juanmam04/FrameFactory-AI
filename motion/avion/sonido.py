import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=44100;D=50.5;n=int(sr*D);t=np.arange(n)/sr;g=np.random.default_rng(3)
T=[0,7.1,13.1,17.9,21.7,29.7,38,40.8,47.1,50.5]
def f(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,'high',fs=sr,output='sos'),x)
    if hi:x=sosfilt(butter(o,hi,'low',fs=sr,output='sos'),x)
    return x
L=np.zeros((n,2))
for c in(0,1):
    w=g.standard_normal(n)
    L[:,c]+=f(w,30,170,3)*.5+f(g.standard_normal(n),200,900)*.055
L+=((np.sin(2*np.pi*86*t)+.6*np.sin(2*np.pi*86.7*t)+.3*np.sin(2*np.pi*172.4*t))*.022*(1+.2*np.sin(t*.7)))[:,None]
def env(a,b,fi=.6,fo=.6):return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
# afuera mas viento, en la cabina de pilotos mas agudo
L+=(f(g.standard_normal(n),300,1600)*.10*env(T[4],T[5],.15,.15))[:,None]
L+=(f(g.standard_normal(n),700,2600)*.035*env(T[7]+.5,50.5,1.5,.5))[:,None]
# tension: cuerdas graves que crecen
k=np.clip((t-T[5])/(T[8]-T[5]),0,1)**1.4*np.clip((T[8]-t)/.25,0,1)
L+=(sum(np.sin(2*np.pi*q*t+i)*a for i,(q,a) in enumerate([(55,1),(58.3,.7),(110.4,.35),(116.5,.25)]))*.075*k)[:,None]
k=np.clip(t/7,0,1)*np.clip((T[5]-t)/4,0,1)
L+=(sum(np.sin(2*np.pi*q*t+i) for i,q in enumerate([73.4,110,146.9]))*.013*k*(1+.3*np.sin(t*.5)))[:,None]
def put(at,x,v=1,p=.5):
    i=int(at*sr);m=min(len(x),n-i)
    if m>0:L[i:i+m,0]+=x[:m]*v*(1-p)*1.4;L[i:i+m,1]+=x[:m]*v*p*1.4
def tt(d):return np.arange(int(d*sr))/sr
def thud(q=70,d=.35):
    a=tt(d);return np.sin(2*np.pi*q*a*np.exp(-a*3))*np.exp(-a*16)+f(g.standard_normal(len(a)),80,600)*np.exp(-a*40)*.5
def creak(d=.8):
    a=tt(d);ph=2*np.pi*np.cumsum(300+90*np.sin(a*5)+g.standard_normal(len(a)).cumsum()*.02)/sr
    return f(np.sign(np.sin(ph))*(g.random(len(a))<.5)*np.sin(np.pi*a/d)**2,350,2200)*.5
# cinturon al pararse, puerta que golpea, pasos, entrada
put(T[3]+.1,f(g.standard_normal(int(.05*sr)),2000,7000)*np.exp(-tt(.05)*90),.35,.45)
put(T[3]+.5,f(g.standard_normal(int(.7*sr)),300,1400)*np.sin(np.pi*tt(.7)/.7)**2,.07)
for a in np.arange(T[5]+.5,T[6],2.513*1.0):
    put(a,creak(),.10);put(a+1.15,thud(95,.3),.16)
s=T[6]+.15
while s<T[7]+.5: put(s,thud(58,.25),.2,.42 if int(s*2)%2 else .58);s+=.507
put(T[7]+.35,creak(1.1),.17);put(T[7]+1.3,thud(62,.5),.3)
for a in np.arange(T[7]+2.2,50,1.6):
    b=tt(.09);put(a,np.sin(2*np.pi*1180*b)*np.sin(np.pi*b/.09),.018,.65)
# golpe final
a=tt(3.2);put(T[8]+.05,(np.sin(2*np.pi*41*a)+.5*np.sin(2*np.pi*61.7*a))*np.exp(-a*1.3)+f(g.standard_normal(len(a)),40,240)*np.exp(-a*5)*.8,.42)
# dormido al principio: todo apagado y se abre
m=np.clip((t-.6)/3,0,1)[:,None];low=np.stack([f(L[:,c],None,220) for c in(0,1)],1);L=low*(1-m)+L*m
L*=(np.clip(t/1,0,1)*np.clip((50.5-t)/.35,0,1))[:,None]
L=np.tanh(L*1.6);L*=.5/np.abs(L).max()
wavfile.write('amb.wav',sr,(L*32767).astype(np.int16))
