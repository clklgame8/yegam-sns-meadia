import sys,subprocess,numpy as np
v,L=sys.argv[1],int(sys.argv[2])
raw=subprocess.run(['ffmpeg','-v','quiet','-i',v,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.int16).astype(float)
n=len(a)//8000; e=np.sqrt((a[:n*8000].reshape(n,8000)**2).mean(1))
w=np.convolve(e,np.ones(L),'valid')
print(max(0,int(np.argmax(w))-3) if len(w) else 0)
