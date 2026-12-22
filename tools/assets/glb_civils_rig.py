# Cinq civils mis à la pose de référence de Manny (hauteur, bras, jambes) pour recevoir ses poids. Sortie : glb/Rig_<n>.glb
from glbtool import *
from PIL import ImageDraw
M=json.load(open('civ/manny.json'));B={k:np.array(v) for k,v in M['b'].items()};MV=np.array(M['v']);TOP=MV[:,2].max()
g=Glb('C:/Users/6336749/Desktop/assets/citizen_npc_pack_1_character_lowpoly_mobile.glb');ch={}
for m,me in enumerate(g.j['meshes']):ch.setdefault(me['name'].split('_')[1],[]).extend(sum((g.tris(m,W) for _,W in g.w[m]),[]))
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
A=np.array   # repère Manny : x gauche, y avant, z haut
arm=[B['upperarm_l'],B['lowerarm_l'],B['hand_l'],A([54.5,29.,86.])]
print('Manny haut',TOP,'main max x',MV[MV[:,0].argmax()],'bout',MV[(MV[:,0]>45)][:,2].min(),'pieds y',MV[MV[:,2]<8][:,1].min(),MV[MV[:,2]<8][:,1].max(),'torse y',[(z,MV[(abs(MV[:,2]-z)<3)&(abs(MV[:,0])<12)][:,1].min().round(1),MV[(abs(MV[:,2]-z)<3)&(abs(MV[:,0])<12)][:,1].max().round(1)) for z in(100,130,165)])
S=Image.new('RGB',(1500,900),'white');d=ImageDraw.Draw(S)
for i,k in enumerate(('005','006','010','013','012')):
    ps=ch[k];lo,hi=bounds(ps);s=TOP/(hi[1]-lo[1]);cx=(lo[0]+hi[0])/2
    for p in ps:p[0]=np.stack([(p[0][:,0]-cx)*s,p[0][:,2]*s,(p[0][:,1]-lo[1])*s],1);p[1]=p[1][:,[0,2,1]]
    V=np.vstack([p[0] for p in ps]);t=(abs(V[:,2]-130)<6)&(abs(V[:,0])<12);dy=1.0-(V[t,1].min()+V[t,1].max())/2
    for p in ps:p[0][:,1]+=dy
    V[:,1]+=dy
    for sd in (1,-1):
        X=V[:,0]*sd;j=X.argmax();tip=A([X[j],V[j,1],V[j,2]]);sh=A([.095*TOP,0,.812*TOP]);ax=tip-sh;L=np.linalg.norm(ax[[0,2]]);a=ax/np.linalg.norm(ax[[0,2]]);a[1]=0
        n0=A([-a[2],0,a[0]])   # perpendiculaire dans le plan, vers l'extérieur/haut
        # profondeur du bras le long de l'axe
        for p in ps:
            P=p[0];Q=P*A([sd,1,1])-sh;u_=Q@a;v_=Q@n0
            w=sm((u_+3)/14)*(abs(v_)<13.5)*(P[:,2]<.875*TOP)*sm((13.5-abs(v_))/2.)*sm((v_+(8 if k=='005' else 9.5))/2.)
            if not w.any():continue
            T=np.clip(u_/L,-.1,1.06);kn=[0,.43,.765,1.];C=np.stack([np.interp(T,kn,[c[q] for c in arm]) for q in range(3)],1)
            e=arm[3]-arm[2];C+=np.outer(np.maximum(T-1,0)*L,e/np.linalg.norm(e));e=arm[1]-arm[0];C+=np.outer(np.minimum(T,0)*L,e/np.linalg.norm(e))
            D=[(arm[q+1]-arm[q])/np.linalg.norm(arm[q+1]-arm[q]) for q in range(3)]
            b1=sm((T-.36)/.14)[:,None];b2=sm((T-.70)/.13)[:,None];dr=D[0]*(1-b1)+D[1]*b1;dr=dr*(1-b2)+D[2]*b2;dr/=np.linalg.norm(dr,axis=1,keepdims=True)
            yy=A([0,1.,0])-dr*dr[:,1:2];yy/=np.linalg.norm(yy,axis=1,keepdims=True);nn=np.cross(yy,dr);nn*=np.sign((nn@n0))[:,None]
            sel=(abs(v_)<9)&(u_>0);y0=np.interp(T,[0,.4,.75,1],[np.median(np.r_[Q[sel&(abs(T-z)<.13),1],0]) if (sel&(abs(T-z)<.13)).any() else 0 for z in(.08,.4,.75,.95)])
            N_=C+nn*v_[:,None]+yy*(Q[:,1]-y0)[:,None];N_[:,0]*=sd
            nv=p[1]*A([sd,1,1]);nr=(nv@a)[:,None]*dr+(nv@n0)[:,None]*nn+nv[:,1:2]*yy;nr[:,0]*=sd
            W=w[:,None];p[0]=P*(1-W)+N_*W;p[1]=p[1]*(1-W)+nr*W;p[1]/=np.maximum(np.linalg.norm(p[1],axis=1,keepdims=True),1e-9)
    # jambes : écartement des pieds de Manny
    V=np.vstack([p[0] for p in ps]);f=V[V[:,2]<10];fx=(f[f[:,0]>0,0].min()+f[f[:,0]>0,0].max())/2;fy=(f[:,1].min()+f[:,1].max())/2;MF=MV[MV[:,2]<10];mx=(MF[MF[:,0]>0,0].min()+MF[MF[:,0]>0,0].max())/2;my=(MF[:,1].min()+MF[:,1].max())/2
    print(k,'pied',round(fx,1),'->',round(mx,1),'y',round(fy,1),'->',round(my,1))
    for p in ps:
        P=p[0];arms=abs(P[:,0])>26;q=np.clip((88-P[:,2])/80,0,1)*(~arms);P[:,0]+=np.clip(P[:,0]/4,-1,1)*(mx-fx)*q;P[:,1]+=(my-fy)*q
    for v,(ax1,off) in enumerate(((0,0),(1,430))):
        for p in ps:
            P=p[0]
            for t in p[3]:
                q=[(150+i*300+P[j,ax1]*2.2,off+415-P[j,2]*2.2) for j in t];d.line(q+[q[0]],fill='black')
        for a_,b_ in (('upperarm_l','lowerarm_l'),('lowerarm_l','hand_l'),('thigh_l','calf_l'),('calf_l','foot_l'),('foot_l','ball_l'),('neck_01','head'),('pelvis','neck_01')):
            d.line([(150+i*300+B[z][ax1]*2.2,off+415-B[z][2]*2.2) for z in(a_,b_)],fill='red',width=3)
    for p in ps:p[0]=p[0][:,[0,2,1]]/100;p[1]=p[1][:,[0,2,1]]
    write(g,ps,f'glb/Rig_{k}.glb',f'Rig_{k}',1024,1.0,shift=np.zeros(3))
S.save('shots/_rig.png')
