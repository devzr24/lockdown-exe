# Infectes de l'essai : geometrie et vetements de civils du Citizen NPC Pack (CC BY 4.0), tete et mains repeintes entierement
# (aucun pixel de visage conserve), sang et salissures places en 3D. Sortie : glb/Infecte_A.glb, Infecte_B.glb
from inf_vue import *
rng=np.random.default_rng(7);G=rng.random((32,32,32)).astype('f4')
def vn(P):
    i=np.floor(P).astype(int);f=P-i;f=f*f*(3-2*f);r=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):r=r+G[(i[:,0]+a)%32,(i[:,1]+b)%32,(i[:,2]+c)%32]*(f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2])
    return r
fbm=lambda P,s,o=4:sum(vn(P*s*2**k+11.3*k)*.5**(k+1) for k in range(o))/(1-.5**o)
st=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mix=lambda A,B,t:A*(1-t[:,None])+np.array(B)*t[:,None]
def posmap(ps,m,n):
    M=np.zeros((n,n,3));K=np.zeros((n,n),bool)
    for P,N,U,I,mt in ps:
        if mt!=m:continue
        for t in I:
            x,y=(U[t]*n-.5).T;l,r,a,b=int(np.floor(x.min()))-1,int(np.ceil(x.max()))+1,int(np.floor(y.min()))-1,int(np.ceil(y.max()))+1
            l,a=max(l,0),max(a,0);r,b=min(r,n-1),min(b,n-1);D=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
            if abs(D)<1e-9 or l>r or a>b:continue
            gy,gx=np.mgrid[a:b+1,l:r+1];w1=((gx-x[0])*(y[2]-y[0])-(x[2]-x[0])*(gy-y[0]))/D;w2=((x[1]-x[0])*(gy-y[0])-(gx-x[0])*(y[1]-y[0]))/D;w0=1-w1-w2
            e=2.5/max(abs(D)**.5,1);k=(w0>-e)&(w1>-e)&(w2>-e);ins=(w0>=0)&(w1>=0)&(w2>=0);s=K[a:b+1,l:r+1];q=k&(~s|ins)
            M[a:b+1,l:r+1][q]=(w0[...,None]*P[t[0]]+w1[...,None]*P[t[1]]+w2[...,None]*P[t[2]])[q];s|=q
    return M,K
def flesh(P):
    n=fbm(P,14);v=np.abs(fbm(P+3,16,3)-.5);c=mix(np.full((len(P),3),[126.,130.,108.]),[88,96,82],st(n,.38,.66));c=mix(c,[118,84,86],st(fbm(P+7,26),.55,.72)*.6)
    c=mix(c,[52,38,58],(1-st(v,0,.014))*.38);return c*(.82+.36*fbm(P,120,2))[:,None]
def blood(c,P,m):
    m=np.clip(m,0,1);d=np.array([50.,9,7])*(.55+.8*fbm(P+5,40))[:,None];return c*(1-m[:,None]*.94)+d*m[:,None]*.94
def make(k,name,cx,ye,ym,ex):
    g=Glb(f'glb/Rig_{k}.glb');ps=mesh(g);out=[]
    head=max(range(2),key=lambda m:np.mean([p[0][:,1].mean() for p in ps if p[4]==m]))
    for m in range(2):
        ti=g.j['materials'][m]['pbrMetallicRoughness']['baseColorTexture']['index'];im=np.asarray(g.image(ti).convert('RGB'),'f8').copy();n=im.shape[0]
        M,K=posmap(ps,m,n);P=M[K];c=im[K];x,y,z=P.T;X=x-cx
        drip=fbm(P*np.array([1,.18,1]),38,3);spot=fbm(P+9,9)
        if m==head:
            c=flesh(P);front=st(z,.05,.09)
            hair=np.maximum(st(y,ye+.055,ye+.075),st(-z,-.045,-.02)*st(y,ym-.02,ym+.02));hair*=st(fbm(P+2,30),.3,.42);c=mix(c,[22,20,18],hair*.95)*(1-.25*hair*fbm(P*np.array([3,.4,3]),60,2))[:,None]
            for s in(-1,1):
                dx,dy=(X-s*ex)/.021,(y-ye)/.016;r=np.hypot(dx,dy)*(.85+.3*fbm(P,60,2));c=mix(c,[26,12,14],(1-st(r,.75,1.75))*front*.95)
                e=np.hypot((X-s*ex)/.0115,(y-ye)/.0048);c=mix(c,[196,190,160],(1-st(e,.8,1.1))*front);c=mix(c,[120,122,110],(1-st(np.hypot(X-s*ex,y-ye)/.0042,.7,1.1))*front)
                w=np.hypot(X-s*(ex-.012),(y-ym-.028)/1.)/.016;c=mix(c,[46,30,32],(1-st(w,.3,1.2))*front*.35)
            mo=np.hypot(X/.031,(y-ym)/.0105)*(.8+.4*fbm(P,70,2));lips=(1-st(mo,1.,1.7))*front
            run=st(ym+.012-y,0,.012)*(1-st(np.abs(X),.02,.042))*front*st(drip,.36,.5);sm=(1-st(np.hypot(X/.055,(y-ym+.012)/.03),.6,1.25))*front*st(fbm(P+4,34),.4,.55)
            c=blood(c,P,np.maximum.reduce([lips*.9,run*.95,sm*.9,(1-st(np.hypot((X+.055)/.04,(y-ye+.03)/.05),.35,1))*st(fbm(P+6,45),.42,.55)*front]))
            c=mix(c,[9,4,4],(1-st(mo,.75,1.05))*front)
            teeth=(np.abs(y-ym-.0035)<.0032)*(np.abs(X)<.021)*(np.abs(((X+.1)/.0062)%1-.5)<.4)*front;c=mix(c,[150,138,98],teeth*.5)
        else:
            R,Gc,Bc=c.T;arm=np.abs(x)>.30;skin=((R>Gc*1.13)&(R>Bc*1.05)&(R>95))|((np.abs(x)>.475)&(y<1.03))
            lum=c.mean(1,keepdims=True);c=(c*.6+lum*.4)*np.array([.86,.84,.74])*(.62+.55*fbm(P,11))[:,None];c=mix(c,[44,36,26],st(spot,.5,.72)*.6);c=mix(c,[40,33,25],(1-st(y,.0,.5))*.55)
            f=flesh(P);c=np.where(skin[:,None],f,c)
            ch=(1-st(np.hypot(X/.13,(y-1.36)/.24)+(.5-spot)*1.7,.5,.9))*st(z,.0,.06)
            hn=st(np.abs(x),.33,.47)*st(fbm(P+1,17),.36,.52);sp=st(fbm(P+13,55,2),.76,.82)*.7;th=st(drip,.6,.68)*(1-st(np.abs(y-.75),.1,.35))*st(z,0,.08)*.8
            c=blood(c,P,np.maximum.reduce([ch,hn,sp*(y>.4),th]))
        im[:]=c.mean(0)*.7;im[K]=c;out.append(Image.fromarray(im.clip(0,255).astype('u1')));print(k,m,'tete' if m==head else 'corps',n,round(K.mean(),2))
    g.image_=g.image;g.image=lambda ti:out[[g.j['materials'][m]['pbrMetallicRoughness']['baseColorTexture']['index'] for m in range(2)].index(ti)]
    write(g,ps,f'glb/Infecte_{name}.glb',f'Infecte_{name}',1024,1.0,shift=np.zeros(3))
make('008','A',.013,1.672,1.601,.030);make('011','B',.004,1.695,1.623,.031)
