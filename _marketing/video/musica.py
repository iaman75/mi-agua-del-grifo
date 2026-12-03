# genera musica.wav: base rítmica sencilla de 21 s a 120 bpm (sin derechos de autor)
import numpy as np, wave
sr=44100; dur=21.0; n=int(sr*dur); t=np.arange(n)/sr; out=np.zeros(n)
beat=0.5
def add(start,sig):
    i=int(start*sr); j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]
k=np.arange(int(0.35*sr))/sr
kick=np.sin(2*np.pi*(45+90*np.exp(-k*35))*k)*np.exp(-k*9)*0.9
h=np.arange(int(0.06*sr))/sr
hat=(np.random.RandomState(1).rand(len(h))*2-1)*np.exp(-h*70)*0.18
c=np.arange(int(0.9*sr))/sr
clap=(np.random.RandomState(2).rand(len(c))*2-1)*np.exp(-c*25)*0.25
prog=[[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7],[164.8,196,246.9]]  # Am F G Em
bassn=[110,87.3,98,82.4]
for b in range(int(dur/beat)):
    s=b*beat
    if s<0.2: continue
    add(s,kick)
    add(s+beat/2,hat); add(s+beat/4*3,hat*0.6)
    if b%2==1: add(s,clap)
for bar in range(int(dur/2)+1):
    ch=prog[bar%4]; s=bar*2.0
    for st in (0,0.75,1.5):
        L=int(0.35*sr); x=np.arange(L)/sr
        sig=sum(np.sign(np.sin(2*np.pi*f*x))*0.5+np.sin(2*np.pi*f*x)*0.5 for f in ch)*np.exp(-x*7)*0.05
        add(s+st,sig)
    L=int(2*sr); x=np.arange(L)/sr
    add(s,np.sin(2*np.pi*bassn[bar%4]*x)*0.22*np.minimum(1,x*40)*np.exp(-x*0.6))
out*=np.minimum(1,t/0.2)*np.minimum(1,(dur-t)/1.5)
out=out/np.max(np.abs(out))*0.8
w=wave.open(__file__.replace('musica.py','musica.wav'),'w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr)
w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
