import re
src=open('../piloto/sonido2.py').read()
# reutiliza las herramientas del primer video
ini=src[:src.index("# motor: presente")].replace("TD=a(141);ST=a(148)","")
her=src[src.index("def pad("):src.index("Dm=[")]+src[src.index("def put("):src.index("put(a(9)+.1")]
exec(ini+her)
w=lambda i,k:[x[1] for x in S[i]['w'] if x[0].lower().startswith(k)][0]
SN=[a(9)+.75,a(12)+.35,a(13)+.1,a(14)+.05,a(15)+.05,a(19)+.05];F0=SN[5]
br=lambda lo,hi,o=2:f(N(n),lo,hi,o).astype(np.float32)
hum=lambda s,e,v,i=.3,o=.3:(((np.sin(2*np.pi*50*t)+.5*np.sin(2*np.pi*100*t)+.22*np.sin(2*np.pi*200*t))*.03+br(40,260)*.10)*v*env(s,e,i,o))
L+=hum(0,F0,1.0,1.2,.05)[:,None].astype(np.float32)
L+=hum(a(75)-.1,a(78),.8)[:,None].astype(np.float32)
# viento de la caida: crece
wi=br(250,2200);ru=br(35,160,3)
def wind(s,e,v0,v1,i=.2,o=.15):
    k=np.clip((t-s)/(e-s),0,1);L[:]+=((wi*.16+ru*.5)*(v0+(v1-v0)*k)*env(s,e,i,o))[:,None].astype(np.float32)
wind(F0,a(22),.12,.3);wind(a(24)-.2,a(26)-.25,.9,1.1,.1,.1);wind(a(26)-.2,a(30)-.4,.22,.3);wind(a(36)-.2,a(37)-.3,1.1,1.5,.1,.1);wind(a(37)-.3,a(47)-.2,.32,.42);wind(a(54)-.2,a(58)+.9,.5,1.6,.2,.03);wind(a(78),a(80)-.3,.3,.8,.1,.1);wind(a(85)-.2,a(86)-.2,.9,.6,.1,.1)
# musica
Dm=[73.4,110,146.8,174.6];Bb=[58.3,116.5,146.8,174.6];Gm=[98,116.5,146.8,196];A_=[55,110,138.6,164.8];F_=[87.3,130.8,174.6,220];C_=[65.4,130.8,164.8,196]
for s,e,fr,v in[(1,a(9)+.5,Dm,.008),(a(8),a(16)+1,A_,.013),(a(16),F0+.1,Bb,.016),(F0+1,a(30),[146.8,220,293.7,349.2],.009),(a(30)-1.5,a(39),Gm,.011),(a(39)-1,a(47),Dm,.010),(a(47)-1.5,a(54),F_,.009),(a(54)-1,a(58)+.9,A_,.017),(a(61)-.8,a(64),Dm,.013),(a(64)-.5,a(67),Bb,.016),(a(67)-.1,a(75),F_,.012),(a(75),a(80),Gm,.010),(a(80)-1,a(88),A_,.014),(a(91)-1,a(97),Bb,.011),(a(97)-1,a(103),Dm,.009),(a(103)-.5,a(107),Gm,.010),(a(107)-1,D-1,F_,.010)]:pad(s,e,fr,v,1.6,1.6 if abs(e-F0-.1)>.01 and abs(e-a(58)-.9)>.01 else .05)
def ring(q,d,v=1):u=tt(d);return sum(np.sin(2*np.pi*q*r*u)*np.exp(-u*(3+2*i))/(i+1) for i,r in enumerate([1,2.76,5.4,8.9]))*v
def snap(v=1):
    u=tt(1.6);x=f(N(len(u)),900,9000)*np.exp(-u*45)+np.sin(2*np.pi*(1500*np.exp(-u*7)+120)*u)*np.exp(-u*5)*.5+ring(310,1.6)*.35+np.sin(2*np.pi*55*u)*np.exp(-u*9)*.9;return x*v
def ding():
    x=ring(1318,1.4)*.6;y=ring(1046,1.1)*.6;k=len(x)-len(y);x[k:]+=y;return x
# cabina
put(.25,ding(),.10);put(w(3,'cero')+.05,click(),.6);put(w(3,'cero')+.08,beep(1175,.1),.04)
def puerta(s,d):
    u=tt(d);put(s,(f(N(len(u)),120,900)*.5+np.sin(2*np.pi*70*u)*.25)*np.sin(np.pi*u/d)**.5,.12);put(s+d-.04,thud(80,.3),.3)
puerta(a(4)+.05,1.5);put(a(5),beep(988,.12),.035)
def tremor(s,v):put(s,thud(48,.9),v);put(s+.03,ring(180,1.4),v*.4);put(s+.2,creak(1.2),v*.5)
tremor(w(6,'golpe')-.05,.5)
for i,s in enumerate(SN[:5]):put(s,snap(),.30+.03*i,.3+.1*i);put(s+.12,creak(.9),.12)
s=a(16)-.3
while s<F0-.3:put(s,creak(1.0),.12);s+=1.15
u=tt(F0-a(16));put(a(16),np.sin(2*np.pi*np.cumsum(90+60*(u/u[-1])**2)/sr)*(u/u[-1])**2,.10)
put(F0,snap(1.4),.6);put(F0+.02,np.sin(2*np.pi*36*tt(2))*np.exp(-tt(2)*1.6),.45)
for s in np.arange(a(20)+.5,a(29),1.7):put(s,ring(2400+g.random()*900,.5),.018,.3+.4*g.random())
put(w(29,'ocho')-.05,thud(45,1),.5)
for i in(31,33,34,35):put(a(i)-.1,woosh(.8),.08);put(a(i)+.05,thud(60,.5),.25)
s=a(31)
while s<a(36)-.3:put(s,click(1900),.2);s+=.5
put(w(36,'trescientos')-.1,thud(42,1),.45);put(a(38)-.02,thud(50,.9),.5)
put(w(40,'justo')+.05,thud(90,.25),.2)
for i in(47,49,50):put(a(i)-.1,woosh(.6),.07)
put(w(48,'diez')-.05,beep(880,.2),.05);put(a(51)-.1,ding(),.05)
put(w(53,'entero')-.05,thud(55,.5),.35);put(a(54)+.1,ring(240,.7),.10);put(a(55)+.8,thud(70,.4),.25)
for i in(57,58):put(a(i)-.05,thud(45,1),.6)
put(b(58)+.1,np.zeros(10))
# 1945
m=(t>a(61)-.6)&(t<w(62,'choca')+.5);k=np.clip((t[m]-a(61))/(w(62,'choca')+.5-a(61)),0,1)
av=sum(np.sin(2*np.pi*np.cumsum(np.full(m.sum(),q))/sr+i)/(i+1) for i,q in enumerate([78,79.4,156,236]))*(.75+.25*np.sin(2*np.pi*13*t[m]))
L[m]+=((av*.10+f(N(m.sum()),100,700)*.10)*(.08+.92*k**2.4))[:,None].astype(np.float32)
h=w(62,'choca')+.55;u=tt(2.6);put(h,np.sin(2*np.pi*40*u*np.exp(-u*.4))*np.exp(-u*2)+f(N(len(u)),40,900)*np.exp(-u*3.4)*.8,.75)
bk=w(64,'cortaron')-.1
for i in range(4):put(bk+i*.05,snap(),.26)
m=(t>a(65)-.1)&(t<b(66)-.2);k=(t[m]-a(65))/(b(66)-a(65));L[m]+=((wi[m]*.12+ru[m]*.5)*np.clip(k,0,1)**1.5*1.2)[:,None].astype(np.float32)
for q in range(1,76):
    s=a(65)+(b(66)-.3-a(65))*np.sqrt(q/75);put(s,click(1500),.10)
put(b(66)-.28,thud(40,1.2),.6);put(a(67)-.1,pad and np.sin(2*np.pi*293.7*tt(2.2))*np.exp(-tt(2.2)*1.6),.05)
u=tt(2.4);put(w(72,'amontonaron')-.4,sum(np.roll(ring(200+60*i,2.4),int(i*.13*sr)) for i in range(5))*.3,.14);put(a(73)-.6,creak(1.4),.10)
# rebobinado
u=tt(1.05);put(a(75)-1.2,(np.sin(2*np.pi*np.cumsum(500+1500*u+300*np.sin(u*60))/sr)*.25+f(N(len(u)),800,5000)*.6)*np.sin(np.pi*u/1.05)**.6,.16)
put(a(78)+.05,snap(1.3),.5)
# regulador: rueda que acelera
s=a(80)-.2;e=w(81,'traba')
while s<e:put(s,click(1300),.22);s+=max(.035,.32*np.exp(-(s-a(80))*.42))
put(e,thud(60,.7),.6);put(e,ring(260,1.2),.3);put(w(81,'palanca')-.1,thud(90,.4),.35)
c=w(82,'cierran')+.15;put(c,thud(52,.9),.6);put(c,ring(330,1.4),.25)
m=(t>c)&(t<b(87)+.1);kk=np.interp(t[m],[c,c+.2,a(85),a(86),b(87)-.1,b(87)+.1],[0,.5,.5,.9,1,0]);ph=np.cumsum(np.interp(t[m],[c,a(86),b(87)],[2300,2100,700])+60*np.sin(t[m]*170))/sr*2*np.pi
L[m]+=((np.sin(ph)*.35+np.sin(ph*1.51)*.2+f(N(m.sum()),1200,6500)*.5+f(N(m.sum()),40,200)*.9)*.15*kk)[:,None].astype(np.float32)
tremor(b(87)+.08,.75)
s=a(88)+1.2
while s<a(91):put(s,creak(1.3),.06);s+=2.1
d=a(89)-.3+.495;put(d,ring(2300,.5),.14);put(d+.02,click(),.5);put(d+.2,ring(2700,.4),.07);put(a(90)-.05,thud(58,.5),.4)
L+=((np.sin(2*np.pi*100*t)*.010+np.sin(2*np.pi*200*t)*.006)*env(a(88),w(100,'abren'),1,.5))[:,None].astype(np.float32)
put(a(93)-.05,thud(46,.9),.5)
m=(t>a(95)-.2)&(t<a(97)-.2);L[m]+=(f(N(m.sum()),80,420)*.10)[:,None].astype(np.float32)
put(a(97)+.72,click(),.6);u=tt(1.3);put(a(97)+.75,sum(np.sin(2*np.pi*q*u) for q in(760,1140,1910))*(np.sin(2*np.pi*11*u)>0)*np.clip((1.3-u)*8,0,1),.035)
s=a(99)
while s<a(100)-.5:put(s,click(900),.12);s+=.5
puerta(w(100,'abren')-.3,1.2)
for s in np.arange(a(103),a(105)+.6,.62):put(s,thud(66,.22),.16)
put(a(106)-.1,np.sin(2*np.pi*41*tt(3))*np.exp(-tt(3)*1.2),.4)
op=a(109)+.55;put(op-.15,ding(),.16,.3);puerta(op,1.3)
e=b(110)+2.6;put(e+.6,thud(44,1),.4)
L+=((np.sin(2*np.pi*50*t)*.012+br(80,400)*.02)*env(a(103),D-.8,1,1))[:,None].astype(np.float32)
L*=(np.clip(t/.6,0,1)*np.clip((D-.1-t)/.4,0,1))[:,None].astype(np.float32)
# silencio total al congelar el tiempo
z=np.interp(t,[0,b(58)+.1,b(58)+.14,a(59)-.1,a(59)+.3,D],[1,1,0,0,1,1]);L*=z[:,None].astype(np.float32)
fin=src[src.index("v=wavfile.read('voz.wav')"):];exec(fin)
