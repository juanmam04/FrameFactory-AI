import json
s=open('index.html').read();g=open('guia.json').read();G=json.loads(g)['S']
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
L=lambda i:round(G[i]['a']-.25,3)
T=[0,L(3),L(7),L(9),L(12),L(15),L(16),L(18),L(22),round(G[23]['a']-.5,3)]
r('<script type="module">','<script>window.T=%s;window.GU=%s;window.MP=%s</script>\n<script type="module">'%(T,g,open('mapas.json').read()))
r("const W=1280,H=720,out=document.getElementById('out'),cx=out.getContext('2d');","const W=1280,H=720,Q=+(new URLSearchParams(location.search).get('q')||1),out=document.getElementById('out');out.width=W*Q;out.height=H*Q;const cx=out.getContext('2d');cx.scale(Q,Q);")
r("R.setSize(W,H);","R.setPixelRatio(Q);R.setSize(W,H);")
r("cx.drawImage(R.domElement,0,0);","cx.drawImage(R.domElement,0,0,W,H);")
r("small.width=W/4;small.height=H/4;","small.width=W*Q/4;small.height=H*Q/4;")
r("sc.drawImage(R.domElement,0,0,W/4,H/4)","sc.drawImage(R.domElement,0,0,small.width,small.height)")
r("contrast(1.6) blur(7px)'","contrast(1.6) blur('+7*Q+'px)'"); r("`blur(${blur}px)`","`blur(${blur*Q}px)`"); r("cx.filter='blur(14px)'","cx.filter=`blur(${14*Q}px)`")
r(";fade=1-ss(T[9]-.5,T[9]-.12,t)}","}")
r("Math.floor(t*30)%4","Math.floor(t*24)%4")
# el encendido de ojos y el HUD siguen la voz real
r("ss(.3,1.5,t)*(1-.95*Math.exp(-(((t-2.25)/.17)**2)))*(1-.8*Math.exp(-(((t-3.3)/.12)**2)))","ss(1.3,2.9,t)*(1-.95*Math.exp(-(((t-3.6)/.17)**2)))*(1-.8*Math.exp(-(((t-4.6)/.12)**2)))")
r("9*(1-ss(1.2,3.8,t))","9*(1-ss(2.6,5.4,t))")
r("ss(T[4]+.3,T[4]+2.6,t),k2=ss(T[4]+3.6,T[4]+5.6,t)",f"ss({G[13]['a']:.2f},{G[13]['b']-.3:.2f},t),k2=ss({G[14]['a']:.2f},{G[14]['b']-.6:.2f},t)")
e="window.jpg=t=>{renderAt(t);return out.toDataURL('image/jpeg',.93)};window.ready=1;\n</script>"
r(e,open('escenas.js').read()+"</script>")
open('full.html','w').write(s);print(T)
