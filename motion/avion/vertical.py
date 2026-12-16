s=open('full.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
r("const W=1280,H=720,","const W=720,H=1280,")
r("window.ready=1;\n</script>",'''window.ready=1;
// ---- vertical: campo de visión por cámara y subtítulos grandes ----
for(const[c,v]of[[cam,1.3],[ec,1.9],[yc,1.2],[kc,1.75],[rc,1.3],[xc,1.75]]){c.vf=v;const p=THREE.PerspectiveCamera.prototype.updateProjectionMatrix;c.updateProjectionMatrix=function(){const f=this.fov;this.fov=2*Math.atan(Math.tan(f*Math.PI/360)*this.vf)*180/Math.PI;p.call(this);this.fov=f};c.updateProjectionMatrix()}
const CAPS=[];SE.forEach(o=>{let g=[];const push=()=>{if(g.length)CAPS.push(g);g=[]};o.w.forEach((w,i)=>{const len=g.reduce((a,b)=>a+b[0].length+1,0)+w[0].length;if(len>17||g.length>3)push();g.push(w);if(/[.,:?!]$/.test(w[0]))push()});push();CAPS[CAPS.length-1].fin=o.b});
CAPS.forEach((c,i)=>{const n=CAPS[i+1];c.a=c[0][1];c.b=Math.min(n?n[0][1]:1e9,(c.fin||1e9)+.45)});
const caps=t=>{const c=CAPS.find(c=>t>=c.a-.04&&t<c.b-.04);if(!c)return;let sz=62;cx.font=`800 ${sz}px ${FT}`;const sp=15;let w=c.reduce((a,x)=>a+cx.measureText(x[0]).width,0)+sp*(c.length-1);if(w>630){sz=sz*630/w;cx.font=`800 ${sz}px ${FT}`;w=c.reduce((a,x)=>a+cx.measureText(x[0]).width,0)+sp*(c.length-1)}const k=ss(c.a-.04,c.a+.07,t);cx.save();cx.translate(W/2,H*.715);cx.scale(.9+.1*k,.9+.1*k);cx.globalAlpha=k;cx.textAlign='left';cx.textBaseline='middle';cx.lineJoin='round';let x=-w/2;c.forEach((q,i)=>{const on=t>=q[1]-.04&&(!c[i+1]||t<c[i+1][1]-.04);cx.lineWidth=13;cx.strokeStyle='rgba(0,0,0,.85)';cx.strokeText(q[0],x,0);cx.fillStyle=on?'#ffc04d':'#fff';cx.fillText(q[0],x,0);x+=cx.measureText(q[0]).width+sp});cx.restore()};
const rV=window.renderAt;window.renderAt=t=>{rV(t);caps(t)};</script>''')
# mismo encuadre para el fondo que para la cabina
r("b.fov=fov;b.quaternion.copy","b.fov=fov;b.vf=cam.vf;b.quaternion.copy"); r("ec.fov=fov;ec.position","ec.vf=1.9;ec.fov=fov;ec.position"); 
r("xp.scale.set(hh*W/H,hh,1)","xp.scale.set(hh*1.9*1.78,hh*1.9,1)")
r("hud(330,","hud(190,"); r("hud(412,","hud(262,")
a=s.index("const lb=(s,x,y,c,v)=>"); b=s.index("lb('RADIO'")
s=s[:a]+"const lb=(s,x,y,c,v)=>al(v,()=>{const R_=s==='RADIO',m=H/720/1.2,px=W/2+(x[0]-640)*m,py=H/2+(y[0]-360)*m,ex=R_?170:470,ey=R_?py-150:py-235;cx.strokeStyle=c;cx.lineWidth=3;cx.beginPath();cx.moveTo(px,py-40);cx.lineTo(ex,ey);cx.stroke();tx(s,ex,ey-28,36,'#fff')});"+s[b:]
r('[.034,.28]]','[.033,.28],[.037,.36],[.041,.46],[.046,.6]]');r('*.9+y*y*1.15','*.9+Math.min(y,.22)**2*1.15+Math.max(0,y-.22)*.42')
open('vertical.html','w').write(s)
