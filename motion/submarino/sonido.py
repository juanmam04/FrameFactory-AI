src=open('../piloto/sonido2.py').read()
ini=src[:src.index("# motor: presente")].replace("TD=a(141);ST=a(148)","")
her=src[src.index("def pad("):src.index("Dm=[")]+src[src.index("def put("):src.index("put(a(9)+.1")]
exec(ini+her)
w=lambda i,k:[x[1] for x in S[i]['w'] if x[0].lower().startswith(k)][0]
br=lambda lo,hi,o=2:f(N(n),lo,hi,o).astype(np.float32)
ad=lambda x:L.__iadd__(x[:,None].astype(np.float32))
CUT=b(14)+.02;IMP=a(26)-.4
hz=br(30,220);hi=br(250,1800)
# agua viva arriba, zumbido grave abajo, caida que crece
ad((hz*.11+hi*.018*(1+.5*np.sin(t*1.3)))*env(0,CUT,1,.1))
k=np.clip((t-CUT)/(IMP-CUT),0,1);ad((hz*.55+hi*.10)*(.12+.75*k)*env(CUT,IMP,.2,.03))
ad((np.sin(2*np.pi*38*t)*.02+np.sin(2*np.pi*57.3*t)*.010*(1+.4*np.sin(t*.5))+hz*.035)*env(a(28),a(131),3,1))
ad((hz*.16+hi*.03)*env(a(131),a(149)+2,.6,1.5));ad((hz*.05+hi*.02)*env(a(149),a(153),1,.5))
sea=f(N(n),180,2600).astype(np.float32)*(.55+.45*np.sin(t*.9))
for s,e,v in[(a(40)-.2,a(42)-.15,.05),(a(107)-.3,a(109)-.3,.06),(w(153,'cede'),a(157)-.4,.06),(a(157)-.4,b(159)+1,.02)]:ad(sea*v*env(s,e,.5,.4))
Dm=[73.4,110,146.8,174.6];Bb=[58.3,116.5,146.8,174.6];Gm=[98,116.5,146.8,196];A_=[55,110,138.6,164.8];F_=[87.3,130.8,174.6,220];C_=[65.4,130.8,164.8,196]
for s,e,fr,v in[(0,a(5),F_,.010),(a(5)-.3,a(11),A_,.015),(a(11)-.5,CUT,Bb,.018),(a(15),IMP-.05,A_,.016),(a(33)-.5,a(40),Dm,.009),(a(40)-1,a(44),F_,.009),(a(44)-1,a(49),Dm,.010),(a(49)-.5,a(54),Bb,.013),(a(54)-1,a(57),Gm,.011),(a(59)-.5,a(64),A_,.010),(a(64)-1,a(68),Bb,.014),(a(68)-1,a(76),Dm,.010),(a(76)-.2,a(85),A_,.013),(a(86),a(94)-1.6,Gm,.008),(a(94)-.6,a(99),F_,.015),(a(99)-.4,a(107),Dm,.010),(a(107)-.5,a(112)+1,Bb,.011),(a(113)-.5,a(120),A_,.011),(a(120)-.4,a(122),F_,.010),(a(125)-.3,a(131),F_,.013),(a(131)-.5,a(136)+.8,C_,.014),(a(136)+.8,a(141),A_,.013),(a(141)-.3,a(147),Bb,.010),(a(147)-.7,a(150),F_,.018),(a(150),a(153),Dm,.010),(w(153,'cede'),a(157),C_,.020),(a(157)-.8,b(159)+1,Dm,.009),(a(160)-.7,a(165),Bb,.011),(a(165)-1,a(170),F_,.011),(a(170)-1,a(174),Gm,.010),(a(174)-1,a(177),C_,.012),(a(177)-1,D-.5,Dm,.011)]:pad(s,e,fr,v,1.6,.06 if e in(CUT,IMP-.05) else 1.6)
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
put(.3,burb(3),.05);put(a(1)-.1,thud(60,.6),.2);put(a(3)-.1,burb(3),.07);put(a(4)-.1,creak(1),.05)
# alarma
s=a(5)-.1
while s<a(26):
    v=.075 if s<a(6)-.1 else .028 if s<CUT else .020*(1-(s-CUT)/(IMP-CUT))+.006
    put(s,f(np.sign(beep(660,.22)),250,2200),v,.45);put(s+.27,f(np.sign(beep(495,.22)),250,2200),v,.55);s+=.57 if s<CUT else .9
put(a(6)-.1,thud(48,.8),.5);put(a(6),burb(a(10)-a(6)),.13)
m=(t>a(6))&(t<CUT);L[m]+=(f(N(m.sum()),120,900)*.07*np.clip((CUT-t[m])/6,.2,1))[:,None].astype(np.float32)
put(a(10)-.1,casco(2.2,70),.30);put(a(10)+.6,thud(45,.8),.4);put(a(10)+.9,ring(900,.5),.08);put(a(10)+1.2,ring(1300,.4),.06)
for s,v in[(a(11),.10),(a(11)+1.1,.12),(a(12)+.2,.15),(a(12)+1.3,.17),(a(13)-.2,.2),(a(13)+.8,.22)]:put(s,creak(1.2),v)
m=(t>a(11))&(t<CUT);u=(t[m]-a(11))/(CUT-a(11));L[m]+=(np.sin(2*np.pi*np.cumsum(70+130*u**2)/sr)*u**2*.11)[:,None].astype(np.float32)
put(CUT,snap(1.4),.7);put(CUT+.02,boom(36),.55);put(CUT+.1,burb(4),.14)
for i in(16,18,20,25):put(a(i)-.1,thud(42,1.1),.28);put(b(i)-.1,casco(1.6,85),.16)
for s in np.arange(a(21),a(25),1.6):put(s,casco(1.3,70+g.random()*50),.13,.3+.4*g.random())
put(a(22)+.4,ring(1500,.4),.05);put(a(23)+.6,ring(1100,.5),.05);put(a(23)+.3,click(),.3);put(a(23)+.6,click(),.3);put(a(23)+.9,click(),.3)
put(IMP,boom(34,3.2),1.0);put(IMP+.02,clac(),.45);put(IMP+.15,casco(2.4,60),.3);put(IMP+.5,f(N(int(3*sr)),60,500)*np.exp(-tt(3)*1.1),.2)
for i,s in enumerate([a(28)+.3,a(28)+1.5,a(31)+.4,a(34)-.3]):put(s,gota(),.06,.3+.12*i)
for i in(29,30,31):put(a(i)-.35,resp(1.0,.9),.04)
put(w(33,'linterna')-.3,click(),.6)
for i in(34,37,38,39):put(a(i)-.12,thud(90,.25),.15)
put(a(42)-.1,click(),.35);put(a(40)+.1,stat(.3),.02)
for s in(a(43)+.5,a(48),a(54)+.2,a(63)+.4,a(87)+1,a(89),a(112),a(118),a(140)):put(s,casco(2,75+g.random()*30),.07,.3+.4*g.random())
for s in(a(47)+.4,a(47)+1.1,a(53)+.3,a(53)+1.0):put(s,creak(.5),.10)
put(a(48)-.05,thud(45,1),.5);put(a(49)-.3,woosh(.8),.06)
m=(t>a(49)-.2)&(t<a(52)-.2);u=(t[m]-a(49))/(a(52)-a(49));L[m]+=(np.sin(2*np.pi*41*t[m])*.06*np.clip(u,0,1))[:,None].astype(np.float32)
put(w(51,'ciento'),boom(38,2),.35)
s0_=a(52)-.2;dur=a(53)-.2-s0_
for q in range(100):put(s0_+dur*(.07+.62*q/100),thud(120+q%7*9,.1),.10,.3+.4*(q%10)/10)
put(w(55,'antes')-.02,boom(40,1.8),.6);put(w(55,'antes'),f(N(int(.9*sr)),80,2500)*np.exp(-tt(.9)*3),.25)
for s in(a(59)+.2,a(60)+.2,a(62)-.1,a(86),a(90)-.5):put(s,resp(1.5,.8),.05)
corazon(a(64)-.1,a(68)-.8,.97,.22)
put(a(69)-.2,click(),.5);m=(t>a(69)-.15)&(t<a(71)-.2);L[m]+=((np.sin(2*np.pi*118*t[m])*.02+f(N(m.sum()),300,1600)*.028)*np.clip((t[m]-a(69)+.15)/.5,0,1)*np.clip((a(71)-.2-t[m])/.6,0,1))[:,None].astype(np.float32)
u0=a(71)-.2;T=b(73)-a(71)+.3
for x in[0,40,80,125,175,232,297,370]:put(u0+T*x/370,beep(660,.14),.035)
s=a(74)-.2
while s<a(75)+.05:put(s,click(2000),.14);s+=.25
u=tt(1.1);put(a(75)-.1,(ring(2100,1.1)+ring(2350,1.1)*.8)*(np.sin(2*np.pi*23*u)>-.2)*np.clip((1.1-u)*9,0,1),.09)
for i in(76,79,82):put(a(i)-.05,thud(50,.7),.42);put(a(i)-.12,woosh(.5),.05)
corazon(a(82),a(85),.84,.2)
put(a(85)+.75-.02,click(),.6)
for s in np.arange(a(86)+.3,a(91)-.3,1.35):put(s,gota(),.05,.2+.6*g.random())
for i in(91,92,93):put(a(i)-.1,thud(44,1.1),.45)
s=a(91)
while s<b(93)+.5:put(s,click(1500),.10);s+=.5
# llegan luces: helices
hel=lambda s,e,v,q=47:L.__iadd__(((np.sin(2*np.pi*q*t)+.5*np.sin(2*np.pi*q*2.02*t)+.3*np.sin(2*np.pi*q*3.9*t)*(np.sin(2*np.pi*9*t)>0))*.05*v*env(s,e,1.4,1.2))[:,None].astype(np.float32))
u=tt(3.2);put(a(94)-.5,sum(np.sin(2*np.pi*q*u) for q in(440,660,880))*np.sin(np.pi*u/3.2)**2,.018)
hel(a(94)-.5,a(101)-.3,.7);hel(a(101)-.3,a(104),.6,52);hel(a(104)-.2,a(107)-.3,.6,44);hel(a(109)-.5,a(112),.5,50)
put(w(99,'suelta'),snap(.6),.25);put(w(99,'suelta')+.5,thud(70,.5),.2);put(a(100),burb(2.6),.09);put(a(105)-.1,burb(3.6),.13);put(a(105)-.05,thud(50,.5),.3)
z=w(108,'rompe')+.1;put(z,snap(.8),.4);put(z,f(N(int(.8*sr)),1500,8000)*np.exp(-tt(.8)*5)*(g.random(int(.8*sr))<.4),.3);put(z+.35,f(N(int(.4*sr)),1500,8000)*np.exp(-tt(.4)*9),.15)
put(a(113)-.35,thud(44,1.1),.45);corazon(a(114),a(120)-.6,1.12,.17)
for s in(a(115)-.3,a(116)+.9,a(118)-.4,a(119)+1.7):put(s,resp(1.9,.7),.06)
h=a(123)-.5;put(h,clac(),.75)
put(a(124)-.55,clac(1.1),.85);put(a(125)-.1,creak(1),.06);put(b(126)+.1,clac(),.7)
put(a(128)+.35,f(N(int(.5*sr)),2500,9000)*np.exp(-tt(.5)*7),.09);put(a(128)-.1,click(2600),.4);put(a(129)+.4,f(N(int(.4*sr)),300,2500)*np.sin(np.pi*tt(.4)/.4)**2,.05)
put(a(131)+.4,boom(38),.5);put(a(131)+.4,casco(2.4,62),.28);put(a(131)+.8,burb(5),.08)
for s in(a(132)+.2,a(132)+.8,a(133)+.1,a(133)+.6,a(133)+1.2):put(s,thud(70+g.random()*50,.35),.35,.25+.5*g.random())
for s in(a(134),a(135),a(141)+.2,a(142)-.3):put(s,creak(1.2),.07);put(s,burb(2),.05)
put(a(136)+.7,thud(48,.9),.6);put(a(136)+.75,creak(1.5),.16);put(a(138)+.2,creak(1.3),.12);corazon(a(139),a(141)-.3,.95,.14)
put(a(142)+.6,thud(50,.8),.5);put(a(144)+1.2,clac(),.35);s=a(146)-.2
while s<a(147)-.3:put(s,click(2000),.12);s+=.25
put(a(147),burb(a(150)-a(147)-.5),.06)
for s in(a(150)+.1,a(150)+1.3,a(151)+.1,a(151)+.5,a(152)+.4,a(152)+1.2):put(s,creak(.55),.14);put(s+.1,thud(120,.2),.2)
c=w(153,'cede');put(c-.05,thud(55,.8),.4);put(c,ring(230,1.2),.14);put(c+.05,f(N(int(2.2*sr)),300,5000)*np.exp(-tt(2.2)*1.6),.13);put(a(154)-.9,resp(1.5,1.3),.13);put(a(156)-.3,resp(1.6,1.1),.06)
put(b(159)+.05,boom(41,2.8),.42)
put(a(161)-.1,snap(),.2);put(a(162)-.1,thud(80,.3),.2);put(a(163)-.1,clac(),.25);put(a(164)-.1,thud(48,.8),.4)
put(a(165)-.4,woosh(1),.06);put(a(165)+.45,beep(880,.5)*np.exp(-tt(.5)*6),.06);put(a(165)+2.4,beep(880,.5)*np.exp(-tt(.5)*6),.04)
put(w(167,'dos'),thud(60,.5),.25)
s=w(168,'ochenta')-.1
while s<b(168)-1.2:put(s,click(1700),.10);s+=.12
put(a(169),thud(44,1.2),.3);put(w(171,'mitad')-.05,beep(660,.14),.04);put(a(173)-.2,woosh(.9),.10);put(a(173)+.7,thud(62,.4),.3)
def timbre(d=.9):u=tt(d);return(np.sin(2*np.pi*1320*u)+np.sin(2*np.pi*1660*u)+.5*np.sin(2*np.pi*2900*u))*(np.sin(2*np.pi*20*u)>0)*np.clip(u*30,0,1)*np.clip((d-u)*8,0,1)
for s in(a(174)+.9,a(174)+2.2,a(174)+3.5):put(s,timbre(),.018)
s=a(175)
while s<a(177)-.4:put(s,click(1700),.09);s+=.5
put(a(178)-.1,click(),.35);put(a(179)-.1,click(),.4);put(b(179)+.3,f(np.sin(2*np.pi*425*tt(1.2))*np.clip((1.2-tt(1.2))*9,0,1)*np.clip(tt(1.2)*30,0,1),300,900),.03);corazon(b(179)+.6,D-.6,1.0,.2)
L*=(np.clip(t/.6,0,1)*np.clip((D-.1-t)/.6,0,1))[:,None].astype(np.float32)
# silencio despues del golpe
z=np.interp(t,[0,b(26)-.2,a(27)-.7,a(28)-.1,a(28)+1.2,D],[1,1,.05,.05,1,1]);L*=z[:,None].astype(np.float32)
fin=src[src.index("v=wavfile.read('voz.wav')"):];print(fin);exec(fin)
B=(L*1.15*duck[:,None]).mean(1);r_=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
print('frases con poco margen',[(i,round(r_(v[int(s['a']*sr):int(s['b']*sr)]*.62)-r_(B[int(s['a']*sr):int(s['b']*sr)]),1)) for i,s in enumerate(S) if r_(v[int(s['a']*sr):int(s['b']*sr)]*.62)-r_(B[int(s['a']*sr):int(s['b']*sr)])<9])
