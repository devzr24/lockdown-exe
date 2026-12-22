# Rale en boucle de l'infecte : synthese (source glottale + formants + souffle), aucun enregistrement. Sortie : glb/SW_Infecte_Rale.wav
import numpy as np,wave
sr=32000;T=9.0;n=int(sr*T);t=np.arange(n)/sr;rng=np.random.default_rng(3);out=np.zeros(n)
def res(x,f,bw):
    r=np.exp(-np.pi*bw/sr);a1=2*r*np.cos(2*np.pi*f/sr);a2=-r*r;y=np.zeros(len(x));p=q=0.
    for i,v in enumerate(x*(1-r)):
        w=v+a1*p+a2*q;y[i]=w;q=p;p=w
    return y
for t0,d,f0,g in((.3,2.3,78,1.),(3.4,1.5,92,.7),(5.7,2.6,70,.95)):
    m=int(d*sr);u_=np.arange(m)/m;jit=np.repeat(rng.normal(0,1,m//400+2),400)[:m];jit=np.convolve(jit,np.ones(800)/800,'same')
    f=f0*(1+.18*np.sin(np.pi*u_)-.15*u_+.09*jit);ph=np.cumsum(f)/sr;s=((ph%1)**3-.25)*(1+.55*np.sign(np.sin(np.pi*ph)))+rng.normal(0,.16,m)
    s*=1-.45*(.5+.5*np.sin(2*np.pi*np.cumsum(23+6*jit)/sr))
    y=1.*res(s,430,90)+.6*res(s,880,130)+.18*res(s,2350,260);out[int(t0*sr):int(t0*sr)+m]+=g*y*np.sin(np.pi*u_**.7)**1.3
b=res(rng.normal(0,1,n),700,900)*.05*(.5-.5*np.cos(2*np.pi*3*t/T));out=out/abs(out).max()+b;out=np.tanh(out*1.3);out*=.7/abs(out).max()
k=int(.02*sr);out[:k]*=np.linspace(0,1,k);out[-k:]*=np.linspace(1,0,k)
w=wave.open('glb/SW_Infecte_Rale.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype('<i2').tobytes());w.close();print('rms',np.sqrt((out**2).mean()).round(3),'max',abs(out).max().round(2))
