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
TD=a(141);ST=a(148)
# motor: presente en cabina, baja en las escenas de radio/mapa, se apaga al frenar
mot=np.interp(t,[0,1,a(66),a(66)+.1,a(68)-.4,a(68),a(86)-.7,a(86),a(97)-1,a(97),TD,ST,ST+3,D],[0,1,1,.9,.9,.45,.45,.22,.22,.8,.9,.35,0,0]).astype(np.float32)
for c in(0,1):L[:,c]+=((f(N(n),30,170,3)*.5+f(N(n),200,900)*.055)*mot).astype(np.float32)
L+=((np.sin(2*np.pi*86*t)+.6*np.sin(2*np.pi*86.7*t)+.3*np.sin(2*np.pi*172.4*t))*.02*(1+.2*np.sin(t*.7))*mot)[:,None].astype(np.float32)
w=f(N(n),300,1700).astype(np.float32)
for s,e,v in[(a(12)-.2,a(15)-.2,.10),(a(30),a(33)-.7,.10),(a(51)-.2,a(57)-.2,.10),(a(90),a(92)-.2,.10),(a(94),a(96)-.4,.09),(a(108),a(111)-.3,.13),(a(126)-.5,TD,.09),(a(150),a(151),.08),(a(152),a(153),.08)]:L+=(w*v*env(s,e,.3,.3))[:,None].astype(np.float32)
# musica: acordes graves muy lentos, siempre por debajo de la voz
def pad(s,e,fr,v,i=2.5,o=2.5):
    m=(t>=s)&(t<=e);u=t[m];x=sum(np.sin(2*np.pi*q*u+k)*(.8 if k%2 else 1)+.35*np.sin(2*np.pi*q*1.004*u) for k,q in enumerate(fr))*v*(1+.18*np.sin(u*.45));x*=np.clip((u-s)/i,0,1)*np.clip((e-u)/o,0,1);L[m,0]+=x*.95;L[m,1]+=np.roll(x,400)*.95
Dm=[73.4,110,146.8,174.6];Bb=[58.3,116.5,146.8,174.6];Gm=[98,116.5,146.8,196];A_=[55,110,138.6,164.8];F_=[87.3,130.8,174.6,220];C_=[65.4,130.8,164.8,196]
seq=[(1,a(12),Dm,.010),(a(12)-1.5,a(16),Bb,.011),(a(15),a(23),A_,.014),(a(23)-1,a(33),Dm,.010),(a(33)-1.5,a(44),Gm,.009),(a(51)-1,a(57),Bb,.010),(a(57)-1.5,a(66),A_,.012),(a(77)-.5,a(86),F_,.010),(a(86)-1,a(90),Dm,.014),(a(90)-1.5,a(94),Bb,.014),(a(94)-1.5,a(97)-.6,Gm,.015),(a(97)-1,a(104),F_,.010),(a(104)-1.5,a(111),Gm,.010),(a(112),a(117),Bb,.010),(a(117)-1,a(129),A_,.012),(a(149)-1,a(155),F_,.012),(a(155)-1.5,a(160)+.5,C_,.013),(a(161),a(165)+.5,Dm,.012),(a(165)-1,D-1.6,A_,.016)]
for s,e,fr,v in seq:pad(s,e,fr,v)
m=(t>a(129))&(t<TD);u=(t[m]-a(129))/(TD-a(129));x=sum(np.sin(2*np.pi*q*t[m]+i)*k for i,(q,k) in enumerate([(55,1),(58.3,.7),(110.4,.4),(116.5,.3)]))*.055*u**1.3;L[m]+=x[:,None].astype(np.float32)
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
put(a(9)+.1,click(),.5);put(a(9)+.4,woosh(),.06)
s=a(15)+.6
while s<a(16)-.8:put(s,creak(),.09);put(s+1.15,thud(95,.3),.15);s+=2.51
s=a(16)-.1
while s<a(18):put(s,thud(58,.25),.2,.42 if int(s*2)%2 else .58);s+=.507
put(a(18)+.1,creak(1.1),.15);put(a(18)+1.1,thud(62,.5),.3)
put(a(22)-.1,thud(41,2.5)*0+(np.sin(2*np.pi*41*tt(2.5))*np.exp(-tt(2.5)*1.5)),.3)
put(a(33)+.5,f(N(int(.5*sr)),200,1200)*np.sin(np.pi*tt(.5)/.5)**2,.07);put(a(44)+.3,thud(120,.2),.12);put(a(44)+.55,thud(110,.2),.12,.6)
for i in(42,43):put(a(i),beep(880 if i==42 else 440,.25),.03)
put(b(46)+.15,click(),.9)
# alarma de desconexion: dos tonos, baja mientras habla
s=a(47)-.25
while s<a(63)-.1:
    v=.085 if s<a(49)-.2 else .034 if s<b(62)-.3 else 0
    put(s,f(np.sign(beep(740,.16)),300,2600),v,.45);put(s+.18,f(np.sign(beep(590,.16)),300,2600),v,.55);s+=.46
put(b(62)-.35,click(),.8);put(b(62)-.15,beep(988,.1),.05);put(b(62),beep(1318,.16),.05)
put(b(67)+.1,click(),.8)
for x,y in[(a(68)-.3,.16),(b(69)+.05,.2)]:put(x,stat(y),.12)
put(b(69)+.3,stat(a(71)-b(69)-.6),.012)
s=a(71)+.2
while s<a(72)+.2:put(s,click(1800),.13);s+=.111
put(a(72)+.3,beep(1046,.12),.04);put(wd:=a(74)-.1,click(),.35);put(a(75)+2.4,click(),.35)
for i in(76,82,99,111,113,126,133):put(a(i)-.22,stat(.2),.13);put(a(i)-.25,click(),.3)
for i in(76,83,113,126,133):put(b(i)+.03,stat(.16),.12)
s=a(78)
while s<a(80)-.3:put(s,beep(1500,.07)*1,.02,.65);s+=1.6
for x in(a(86)-.5,a(90)-.2,a(104)-.2,a(106)-.1,a(107)-.1,a(114)-.1):put(x,woosh(.9),.07)
u=tt(4);put(a(96)-.3,np.sin(2*np.pi*36.7*u)*np.exp(-u*.9)+.4*np.sin(2*np.pi*73.4*u)*np.exp(-u*1.2),.3)
s=a(102)+.9
while s<b(102)+.2:put(s,click(1500),.16);s+=.075
put(a(116)+2.2,thud(70,.4),.3)
for i in range(117,123):put(b(i)-.3,click(),.35);put(b(i)-.22,beep(1175+40*(i-117),.09),.035)
u=tt(1.6);put(a(120)+.3,f(N(len(u)),60,500)*np.sin(np.pi*u/1.6)**.5,.13);put(a(120)+1.7,thud(60,.5),.35)
put(b(124)-.2,click(),.8);put(a(125)+.5,beep(1318,.12),.05);put(a(125)+.64,beep(1760,.22),.05)
put(a(129)-.3,woosh(1.4),.22)
# toque y frenada
u=tt(2.2);put(TD-.03,(np.sin(2*np.pi*44*u*np.exp(-u*.5))*np.exp(-u*4)+f(N(len(u)),50,400)*np.exp(-u*6)),.75);u=tt(.35);put(TD+.02,f(N(len(u)),1400,5200)*np.exp(-u*9),.16)
m=(t>TD)&(t<ST+.3);k=np.clip((ST-t[m])/(ST-TD),0,1);x=f(N(m.sum()),30,220,3)*.75*k**.7+f(N(m.sum()),250,1500)*.17*np.clip((t[m]-TD-1)/1.2,0,1)*k;L[m]+=x[:,None].astype(np.float32)
s=TD+.5;gp=.18
while s<ST-.4:put(s,thud(75,.15),.16);gp=.18+.5*((s-TD)/(ST-TD))**2;s+=gp
put(ST,creak(.6),.06);put(ST+.1,thud(50,.5),.2)
put(a(157)+1,thud(110,.2),.1);put(a(158)-.25,click(),.4);put(b(159)+.05,stat(.2),.12);put(b(159)+.4,stat(a(161)-b(159)-.8),.014)
w2=f(N(n),150,600)*(.6+.4*np.sin(t*.6));L+=(w2*.05*env(ST+2,D-1.4,2,.4))[:,None].astype(np.float32)
e=b(166);put(e+1.0,stat(.12),.2);put(e+1.35,stat(.08),.2);put(e+2.1,click(),.9);u=tt(2.2);put(e+2.1,np.sin(2*np.pi*36.7*u)*np.exp(-u*1.6),.4)
low=np.stack([f(L[:int(8*sr),c],None,220) for c in(0,1)],1);q=np.clip((t[:int(8*sr)]-1.4)/3.5,0,1)[:,None];L[:int(8*sr)]=low*(1-q)+L[:int(8*sr)]*q
v=wavfile.read('voz.wav')[1].astype(np.float32)[:n]/32768;v=np.pad(v,(0,n-len(v)))
v=f(v,75);v/=np.percentile(np.abs(v[np.abs(v)>.02]),99);v=np.tanh(v*.9)
env_=np.sqrt(np.maximum(sosfilt(butter(1,3,fs=sr,output='sos'),v**2),0));duck=1-.5*np.clip(env_*5,0,1)
M=L*1.15*duck[:,None]+v[:,None]*.62;M*=np.clip((D-.2-t)/.5,0,1)[:,None];M=np.tanh(M*1.05);M*=.89/np.abs(M).max()
wavfile.write('mezcla.wav',sr,(M*32767).astype(np.int16))
print('voz rms',20*np.log10(np.sqrt(np.mean((v*.62)[env_>.05]**2))),'fondo rms con voz',20*np.log10(np.sqrt(np.mean((L*1.15*duck[:,None])[env_>.05]**2))))
