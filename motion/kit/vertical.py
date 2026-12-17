import subprocess;subprocess.run(['python3','build.py'],check=True)
s=open('full.html').read();k='window.ready=1;';assert s.count(k)==1
open('vertical.html','w').write(s.replace(k,"\n"+open('captions.js').read()+"\n"+k+"\n"))
