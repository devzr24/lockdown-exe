# apercu logiciel d'un GLB (face, dos) : python inf_vue.py sortie.png a.glb b.glb
import sys;from glbtool import *
def rend(g,ps,W=330,H=640,yaw=0,zoom=None):
    c,s=np.cos(yaw),np.sin(yaw);img=np.full((H,W,3),70,'f4');Z=np.full((H,W),-1e9)
    for P,N,U,I,m in ps:
        t=g.j['materials'][m]['pbrMetallicRoughness'].get('baseColorTexture');T=np.asarray(g.image(t['index']).convert('RGB'),'f4') if t else np.full((4,4,3),128.)
        X=P[:,0]*c+P[:,2]*s;D=-P[:,0]*s+P[:,2]*c;Y=P[:,1]
        z0,y0,x0=zoom or (330,0.93,0);sx=W/2+(X-x0)*z0;sy=H/2-(Y-y0)*z0
        for a,b,d in I:
            xs=sx[[a,b,d]];ys=sy[[a,b,d]];l,r=int(max(xs.min(),0)),int(min(xs.max()+1,W-1));t_,q=int(max(ys.min(),0)),int(min(ys.max()+1,H-1))
            if l>r or t_>q:continue
            A=(xs[1]-xs[0])*(ys[2]-ys[0])-(xs[2]-xs[0])*(ys[1]-ys[0])
            if abs(A)<1e-9:continue
            gy,gx=np.mgrid[t_:q+1,l:r+1];w1=((gx-xs[0])*(ys[2]-ys[0])-(xs[2]-xs[0])*(gy-ys[0]))/A;w2=((xs[1]-xs[0])*(gy-ys[0])-(gx-xs[0])*(ys[1]-ys[0]))/A;w0=1-w1-w2
            k=(w0>=-1e-3)&(w1>=-1e-3)&(w2>=-1e-3);dz=w0*D[a]+w1*D[b]+w2*D[d];k&=dz>Z[t_:q+1,l:r+1]
            if not k.any():continue
            uv=w0[...,None]*U[a]+w1[...,None]*U[b]+w2[...,None]*U[d];h,w=T.shape[:2]
            col=T[(uv[...,1]%1*h).astype(int)%h,(uv[...,0]%1*w).astype(int)%w];n=N[[a,b,d]].mean(0);nz=-n[0]*s+n[2]*c
            img[t_:q+1,l:r+1][k]=(col*(.55+.45*max(nz,0)))[k];Z[t_:q+1,l:r+1][k]=dz[k]
    return img.clip(0,255).astype('u1')
def mesh(g):return sum((g.tris(m,W) for m in g.w for _,W in g.w[m]),[])
if __name__=='__main__':
    R=[]
    for f in sys.argv[2:]:
        g=Glb(f);ps=mesh(g);lo,hi=bounds(ps);print(f,lo.round(2),hi.round(2),[(len(p[3]),p[4]) for p in ps],[im.get('name') for im in g.j['images']])
        R+=[rend(g,ps),rend(g,ps,yaw=np.pi),rend(g,ps,zoom=(1500,hi[1]-.17,0))]
    Image.fromarray(np.hstack(R)).save(sys.argv[1])
