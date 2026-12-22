# Sons de la course, par synthese, aucun enregistrement : un pas (SW_Pas) et un souffle (SW_Souffle). Sorties : glb/SW_Pas.wav, glb/SW_Souffle.wav
import numpy as np,wave,os
sr=32000;rng=np.random.default_rng(23);os.makedirs('glb',exist_ok=True)
def bande(n,lo,hi):   # bruit filtre par bande, flancs doux
    X=np.fft.rfft(rng.normal(0,1,n));f=np.fft.rfftfreq(n,1/sr);X*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4);y=np.fft.irfft(X,n);return y/abs(y).max()
def ecrire(n,y,crete):
    y=y*crete/abs(y).max();k=int(.003*sr);y[:k]*=np.linspace(0,1,k);k=int(.02*sr);y[-k:]*=np.linspace(1,0,k)
    w=wave.open('glb/%s.wav'%n,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y*32767).astype('<i2').tobytes());w.close();print(n,round(len(y)/sr,2),'s')
n=int(.24*sr);t=np.arange(n)/sr
ecrire('SW_Pas',np.sin(2*np.pi*np.cumsum(70+90*np.exp(-t*60))/sr)*np.exp(-t*30)+.5*bande(n,200,1400)*np.exp(-t*38)+.18*bande(n,900,4000)*np.exp(-((t-.07)/.03)**2),.7)
n=int(1.05*sr);t=np.arange(n)/sr;b=lambda c,l:np.exp(-((t-c)/l)**2)
ecrire('SW_Souffle',.55*bande(n,900,3200)*b(.22,.13)+bande(n,350,1500)*b(.68,.17),.6)
