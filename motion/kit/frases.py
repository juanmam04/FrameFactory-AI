import glob,json,base64,re,subprocess,sys,os
DESDE=int(sys.argv[1]) # milisegundos: solo los audios generados desde esa hora
os.makedirs('voz',exist_ok=True)
fs=[f for f in sorted(glob.glob('/tmp/claude-tool-results/*/mcp-FrameFactory-generar_voz-*.txt')) if int(f.split('generar_voz-')[1].split('-')[0])>=DESDE]
out=[]
for i,f in enumerate(fs):
    s=open(f).read(); tj=s.index('TIEMPOS_JSON:')+13; a=s.index(' AUDIO_MP3_BASE64:')
    w=json.loads(s[tj:a]); b=re.match(r'[A-Za-z0-9+/=]+',s[a+18:]).group(0)
    open(f'voz/{i}.mp3','wb').write(base64.b64decode(b)); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'voz/{i}.mp3','-ac','1','-ar','44100',f'voz/{i}.wav'])
    if i==0: print(w[0], s[:160])
    k=w[0].keys(); kw=[x for x in k if isinstance(w[0][x],str)][0]; ks=[x for x in k if x.startswith('in')][0]; ke=[x for x in k if x.startswith('f')][0]
    cur=[]
    for x in w:
        cur.append(x)
        if re.search(r'[.?!:]$',x[kw]): out.append(dict(c=i,a=cur[0][ks],b=cur[-1][ke],t=' '.join(y[kw] for y in cur),w=[[y[kw],y[ks],y[ke]] for y in cur])); cur=[]
    if cur: print('resto',i,cur)
json.dump(out,open('voz/frases.json','w'),ensure_ascii=False)
for n,o in enumerate(out): print(n,o['c'],round(o['a'],2),round(o['b'],2),o['t'])
