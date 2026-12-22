# Pins, herbes, rochers et textures de sol depuis pine_forest_at_sunset.glb (Jagobo, CC BY 4.0) ; gravier du sentier : countryside_scene_free (abhayexe, CC BY 4.0).
# A lancer depuis un dossier de travail contenant tex/pin, tex/foret (voir glb_textures.py) et glb.
import numpy as np,json,math,sys,os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tests'))
from PIL import Image,ImageFilter,ImageDraw
from glbtool import *
import pathgeo as pg
g=Glb('C:/Users/6336749/Downloads/pine_forest_at_sunset.glb');J=g.j;M=J['materials'];T='tex/pin/'
def tx(i,k):
    p=M[i].get('pbrMetallicRoughness',{});t=p.get('baseColorTexture') if k=='c' else M[i].get('normalTexture');return g.image(t['index']) if t else None
for i,n in((0,'Pin_Ecorce'),(1,'Pin_Aiguilles'),(2,'Herbe_Fine'),(3,'Herbe_Haute'),(5,'Rocher'),(6,'Foret_Sol')):
    for k,s in(('c','BC'),('n','N')):
        im=tx(i,k)
        if im:
            im=im.convert('RGBA' if k=='c' and i in(1,2,3) else 'RGB')
            if im.mode=='RGBA': # couleur etendue sous les zones transparentes : pas de lisere noir
                a=np.array(im).astype('f4');w=a[...,3:]/255;bl=[np.array(Image.fromarray((np.clip(x,0,255)).astype('u1')).filter(ImageFilter.GaussianBlur(24))).astype('f4') for x in(a[...,:3]*w,np.repeat(w*255,3,2))]
                a[...,:3]=np.where(w>.5,a[...,:3],np.clip(bl[0]/np.maximum(bl[1]/255,.02),0,255));im=Image.fromarray(a.astype('u1'),'RGBA')
            im.save(T+'T_%s_%s.png'%(n,s))
for s,k in(('BC','c'),('N','n')):Image.open('tex/foret/coun_3_%s.png'%k).convert('RGB').save(T+'T_Foret_Sentier_%s.png'%s)
# masque du sentier : R = chemin, bord irregulier
W,H=1024,2048;kx,ky=W/(pg.X1-pg.X0),H/(pg.Y1_-pg.Y0_)
im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);rng=np.random.default_rng(3)
for i,(x,y) in enumerate(pg.S):
    r=150+45*math.sin(i*.37)+30*math.sin(i*.91+1);cx,cy=(x-pg.X0)*kx,(y-pg.Y0_)*ky;d.ellipse((cx-r*kx,cy-r*ky,cx+r*kx,cy+r*ky),fill=255)
no=Image.fromarray((rng.random((H//6,W//6))*255).astype('u1')).resize((W,H),Image.BICUBIC)
m=np.array(im.filter(ImageFilter.GaussianBlur(7))).astype('f4')/255;n=np.array(no).astype('f4')/255
m=np.clip((m*1.5-.25)+(n-.5)*.5*np.sin(np.clip(m,0,1)*math.pi),0,1);Image.fromarray((m*255).astype('u1')).convert('RGB').save(T+'T_Foret_Masque.png')
for x in M:x.pop('normalTexture',None);x.pop('extensions',None);x['pbrMetallicRoughness']={};
def mk(n,ids,**k):
    ps=sum((g.tris(i,g.w[i][0][1]) for i in ids),[]);write(g,ps,'glb/%s.glb'%n,n,**k)
for n,i in(('Pin_A',(4,5)),('Pin_B',(17,18)),('Pin_C',(19,20)),('Pin_D',(0,1))):mk(n,i)
rk=[]
for i,me in enumerate(J['meshes']):
    q=me['primitives'][0]
    if q.get('material')==5:a=J['accessors'][q['attributes']['POSITION']];sz=np.array(a['max'])-a['min'];rk.append((round(float(sz.max()),1),J['accessors'][q['indices']]['count']//3,i))
print('rochers',len(rk),sorted(rk)[::max(1,len(rk)//12)])
rk=sorted(rk)
for n,q in(('Rocher_A',rk[-1]),('Rocher_B',rk[len(rk)//2])):mk(n,(q[2],),scale=1/q[0])
for n,m,w,h in(('Herbe_Fine',2,.7,.55),('Herbe_Haute',3,.6,.5)):
    P,N,U,I=[],[],[],[]
    for a in(0,60,120):
        c,s=math.cos(math.radians(a))*w/2,math.sin(math.radians(a))*w/2;b=len(P);P+=[(-c,0,-s),(c,0,s),(c,h,s),(-c,h,-s)];N+=[(0,1,0)]*4;U+=[(0,1),(1,1),(1,0),(0,0)];I+=[(b,b+1,b+2),(b,b+2,b+3)]
    write(g,[[np.array(P,'f8'),np.array(N,'f8'),np.array(U,'f4'),np.array(I,'u4'),m]],'glb/%s.glb'%n,n)
