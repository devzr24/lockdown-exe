# Sons de l'attaque : cri de l'infecte et battement de coeur (un "lub-dub"), par synthese, aucun enregistrement. Sorties : glb/SW_Infecte_Cri.wav, glb/SW_Coeur.wav
import numpy as np,wave,os
sr=32000;rng=np.random.default_rng(11);os.makedirs('glb',exist_ok=True)
def res(x,f,bw):
    r=np.exp(-np.pi*bw/sr);a1=2*r*np.cos(2*np.pi*f/sr);a2=-r*r;y=np.zeros(len(x));p=q=0.
    for i,v in enumerate(x*(1-r)):
        w=v+a1*p+a2*q;y[i]=w;q=p;p=w
    return y
def ecrire(n,y,crete):
    y=y*crete/abs(y).max();k=int(.004*sr);y[:k]*=np.linspace(0,1,k);k=int(.03*sr);y[-k:]*=np.linspace(1,0,k)
    w=wave.open('glb/%s.wav'%n,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
    print(n,round(len(y)/sr,2),'s rms',np.sqrt((y**2).mean()).round(3),'max',abs(y).max().round(2))
n=int(1.4*sr);t=np.arange(n)/sr;v=t/t[-1]
jit=np.convolve(np.repeat(rng.normal(0,1,n//200+2),200)[:n],np.ones(400)/400,'same')
f=(170+330*np.minimum(1,v/.18)**.6-210*np.maximum(0,(v-.45)/.55))*(1+.06*jit);ph=np.cumsum(f)/sr
s=((ph%1)**3-.25)*(1+.6*np.sign(np.sin(np.pi*ph)))+rng.normal(0,.35,n);s*=1-.5*(.5+.5*np.sin(2*np.pi*np.cumsum(31+8*jit)/sr))
y=res(s,820,140)+.8*res(s,1500,190)+.45*res(s,2900,320);y=y/abs(y).max()*np.minimum(1,v/.03)*(1-np.maximum(0,(v-.55)/.45))**1.4
choc=np.sin(2*np.pi*np.cumsum(95*np.exp(-t*5)+42)/sr)*np.exp(-t*6);ecrire('SW_Infecte_Cri',np.tanh(1.8*y+.9*choc),.8)
n=int(.5*sr);t=np.arange(n)/sr;y=np.zeros(n)
for t0,f0,g,d in((.01,62,1.,22),(.2,78,.7,28)):
    q=np.maximum(0,t-t0);e=(t>=t0)*np.minimum(1,q/.006)*np.exp(-q*d);p=2*np.pi*np.cumsum(f0*(1+.9*np.exp(-q*45)))/sr
    y+=g*e*(np.sin(p)+.45*np.sin(2*p)+.2*np.sin(3*p))   # harmoniques : audible sur de petits haut-parleurs
ecrire('SW_Coeur',np.tanh(1.4*y),.8)
