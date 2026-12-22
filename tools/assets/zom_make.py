# Zombie d'Oscar Creativo (CC BY 4.0) : pose de reference de Manny avec ses propres poids, textures reunies en 2 atlas. Sortie : glb/Infecte_C.glb, tex/T_Infecte_C_N.png
import sys;from inf_vue import *
SRC='C:/Users/6336749/Desktop/assets/zombie_3d_model_free_by_oscar_creativo.glb'
g=Glb(SRC);j=g.j;B={k:np.array(v) for k,v in json.load(open('civ/manny.json'))['b'].items()};A=np.array
s=j['skins'][0];IB=g.acc(s['inverseBindMatrices']).reshape(-1,4,4);nm=[j['nodes'][k]['name'] for k in s['joints']]
con=lambda p:p*A([1,-1,1])          # repere Manny : x gauche, y avant, z haut
J={n.replace('CC_Base_','').rsplit('_',1)[0]:con(np.linalg.inv(m.T)[:3,3]) for n,m in zip(nm,IB)}
SC=162.6/154.4                      # tete a la hauteur de celle de Manny
seg=[]                              # (nom, fonction)
def bone(a,b,a2,b2,rigid=False):
    d,e=b-a,b2-a2;L,M=np.linalg.norm(d),np.linalg.norm(e);d,e=d/L,e/M;v=np.cross(d,e);c=d@e;K=A([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);R=np.eye(3)+K+K@K/(1+c)
    k=SC if rigid else M/L
    def f(P,vec=False):
        if vec:return P@R.T
        Q=P-a;t=Q@d;return a2+(np.outer(t*k,d)+(Q-np.outer(t,d))*SC)@R.T
    return f
def torse(P,vec=False):
    if vec:return P
    Q=P*SC;zs=A([0,94.4*SC,146.5*SC,154.4*SC,200]);return Q+np.stack([0*Q[:,0],np.interp(Q[:,2],zs,[2.3,2.3,-1.0,0.7,0.7]),np.interp(Q[:,2],zs,[0,0,0,0,0])],1)
F={'torse':torse}
for S,q in(('L','_l'),('R','_r')):
    b=lambda n:B[n+q]
    F[S+'cuisse']=bone(J[S+'_ThighTwist01'],J[S+'_CalfTwist01'],b('thigh'),b('calf'));F[S+'mollet']=bone(J[S+'_CalfTwist01'],J[S+'_Foot'],b('calf'),b('foot'))
    F[S+'pied']=(lambda a,a2:lambda P,vec=False:P if vec else (P-a)*SC*A([1,1,a2[2]/(a[2]*SC)])+a2)(J[S+'_Foot'],b('foot'))
    F[S+'bras']=bone(J[S+'_UpperarmTwist01'],J[S+'_ForearmTwist01'],b('upperarm'),b('lowerarm'));F[S+'avant']=bone(J[S+'_ForearmTwist01'],J[S+'_Hand'],b('lowerarm'),b('hand'))
    F[S+'main']=bone(J[S+'_Hand'],J[S+'_Mid1'],b('hand'),b('middle_01'),True)
def segs(n):
    S=n[0] if n[1:2]=='_' else ''
    if S:
        for k,v in(('Thigh','cuisse'),('Knee','cuisse+mollet'),('Calf','mollet'),('Foot','pied'),('Toe','pied'),('Upperarm','bras'),('Elbow','bras+avant'),('Forearm','avant'),('Hand','main'),('Pinky','main'),('Ring','main'),('Mid','main'),('Index','main'),('Thumb','main'),('Clavicle','torse')):
            if k in n:return[(S+x if x!='torse' else x) for x in v.split('+')]
    return['torse']
names=list(F);T=np.zeros((len(nm),len(names)))
for i,n in enumerate(nm):
    q=segs(n.replace('CC_Base_',''))
    for x in q:T[i,names.index(x)]=1/len(q)
# maillage -> (atlas, colonne, ligne) ; atlas 0 peau (2048), atlas 1 petits elements (1024)
PL={1:(0,0,0),2:(0,1,0),3:(0,0,1),4:(0,1,1),5:(1,0,0),8:(1,1,0),10:(1,1,0),15:(1,0,1),16:(1,1,1),0:(1,0,0)};del PL[0]
AT=[Image.new('RGB',(2048,2048)),Image.new('RGB',(1024,1024))];NO=[Image.new('RGB',a.size,(128,128,255)) for a in AT];out=[[],[]];n0=[0,0]
for m,(a,c,r) in PL.items():
    p=j['meshes'][m]['primitives'][0];at=p['attributes'];P=con(g.acc(at['POSITION']).astype('f8'));N=con(g.acc(at['NORMAL']).astype('f8'));U=g.acc(at['TEXCOORD_0']).astype('f8');U=U-np.floor(np.median(U,0));I=g.acc(p['indices']).astype('u4').reshape(-1,3)
    W=g.acc(at['WEIGHTS_0']).astype('f8');W/=W.sum(1,keepdims=True);w=(T[g.acc(at['JOINTS_0']).astype(int)]*W[...,None]).sum(1)
    P2=sum(F[n](P)*w[:,k:k+1] for k,n in enumerate(names));N2=sum(F[n](N,True)*w[:,k:k+1] for k,n in enumerate(names));N2/=np.maximum(np.linalg.norm(N2,axis=1,keepdims=True),1e-9)
    z=AT[a].size[0]//2;mt=j['materials'][p['material']];im=g.image(mt['pbrMetallicRoughness']['baseColorTexture']['index']).convert('RGB').resize((z,z),Image.LANCZOS);AT[a].paste(im,(c*z,r*z))
    if 'normalTexture' in mt:
        q=np.asarray(g.image(mt['normalTexture']['index']).convert('RGB').resize((z,z),Image.LANCZOS)).copy();q[...,1]=255-q[...,1];NO[a].paste(Image.fromarray(q),(c*z,r*z))   # vert inverse : convention DirectX
    e=2/z;U=(np.clip(U,e,1-e)+[c,r])/2;out[a].append((P2,N2,U,I+n0[a]));n0[a]+=len(P2)
# Pantalon dechire : peint selon la hauteur (cm) sur le bassin et les jambes, tissu legerement decolle, peau assombrie
rng=np.random.default_rng(7)
def bruit(n,o):
    t=np.zeros((n,n))
    for k in o:t+=np.asarray(Image.fromarray(rng.random((k,k)).astype('f4')).resize((n,n),Image.BICUBIC))/len(o)
    return t
ourlet=lambda P:np.where(P[:,0]>0,34,25)+5*np.sin(np.arctan2(P[:,1]-1,abs(P[:,0])-12)*5)+3*np.sin(np.arctan2(P[:,1]-1,abs(P[:,0])-12)*11+1)
ceint=lambda P:98.5+.8*np.sin(P[:,0]*.4)
CO=np.asarray(AT[0]).astype('f4')*np.array([.72,.74,.72]);NN=np.asarray(NO[0]).astype('f4').copy();H=np.zeros((2048,2048),'f4')-1
for q in(1,3):
    P,N,U,I=out[0][q];d=np.minimum(P[:,2]-ourlet(P),ceint(P)-P[:,2]);P0=P.copy();P+=N*(np.clip(d/1.5,0,1)*.9)[:,None]
    X=U*2048
    for t in I-I.min():
        x,y=X[t,0],X[t,1];l,r,b,h_=int(x.min())-1,int(x.max())+2,int(y.min())-1,int(y.max())+2;l=max(l,0);b=max(b,0)
        D=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
        if abs(D)<1e-9 or d[t].max()<-1:continue
        gy,gx=np.mgrid[b:h_,l:r];w1=((gx-x[0])*(y[2]-y[0])-(x[2]-x[0])*(gy-y[0]))/D;w2=((x[1]-x[0])*(gy-y[0])-(gx-x[0])*(y[1]-y[0]))/D;w0=1-w1-w2;m=(w0>-.25)&(w1>-.25)&(w2>-.25)
        v=w0*d[t[0]]+w1*d[t[1]]+w2*d[t[2]];K=H[b:h_,l:r];mm=m[:K.shape[0],:K.shape[1]];K[mm]=v[:K.shape[0],:K.shape[1]][mm]
n1,n2=bruit(2048,(24,60,140)),bruit(2048,(700,1400));dech=(bruit(2048,(18,40))>.70);M=np.clip((H+n2*1.2-.6)/.35,0,1)*(1-dech*(H<30))
tis=np.stack([34+0*n1,40+0*n1,48+0*n1],2)*(.55+.9*n1+.5*(n2-.5))[...,None];sang=np.clip((n1-.56)*9,0,1)[...,None];tis=tis*(1-.7*sang)+np.array([48,14,10])*.7*sang
tis*=np.clip(.45+H/4,0,1)[...,None];CO=CO*(1-M[...,None])+tis*M[...,None];gy_,gx_=np.gradient(n1*60+n2*3);fab=np.stack([128-gx_*22,128-gy_*22,255+0*n1],2);NN=NN*(1-M[...,None])+fab*M[...,None]
AT[0]=Image.fromarray(CO.clip(0,255).astype('u1'));NO[0]=Image.fromarray(NN.clip(0,255).astype('u1'))
ps=[]
for a in(0,1):P,N,U,I=[np.concatenate(x) for x in zip(*out[a])];ps.append([P[:,[0,2,1]]/100,N[:,[0,2,1]],U.astype('f4'),I,a])
# con() est un miroir et l'echange y/z aussi : l'orientation des faces est conservee
g.j={'asset':j['asset'],'materials':[{'name':str(a),'doubleSided':True,'pbrMetallicRoughness':{'baseColorTexture':{'index':a},'metallicFactor':0,'roughnessFactor':.7}} for a in(0,1)]};g.image=lambda i:AT[i]
lo=ps[0][0].min(0);print('sol',lo,ps[0][0].max(0));fn=np.cross(ps[0][0][ps[0][3][:,1]]-ps[0][0][ps[0][3][:,0]],ps[0][0][ps[0][3][:,2]]-ps[0][0][ps[0][3][:,0]]);print('faces dans le sens des normales',((fn*ps[0][1][ps[0][3][:,0]]).sum(1)>0).mean())
write(g,ps,'glb/Infecte_C.glb','Infecte_C',2048,1.0,shift=np.zeros(3))
import os;os.makedirs('tex',exist_ok=True)
for a in(0,1):NO[a].save(f'glb/T_Infecte_C_{a}_N.png')
sub=ps
R=[rend(g,sub),rend(g,sub,yaw=np.pi),rend(g,ps,zoom=(600,.8,0),yaw=.5),rend(g,ps,zoom=(1300,1.64,0))];Image.fromarray(np.hstack(R)).save('shots/_zom1.png')
