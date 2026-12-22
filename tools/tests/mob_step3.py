# Infectes mobiles, etape 3 : BP_Infecte erre autour de son point, puis suit le joueur quand GM.InfectedChase le dit. Il reste dans sa zone et contourne les obstacles. Event Tick pour le seul mouvement 3D. A lancer sur une copie, apres mob_step1 et 2. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from actors import Bt,comp_
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
b=u.load_asset('/Game/Blueprints/BP_Infecte');assert 'Avancer' not in map(str,B.list_graph_names(b)),'deja applique'
VT=B.get_struct_type(u.Vector.static_struct());g=graph(b)
for n,t,v in(('Explo','bool','false'),('Rayon','real','300.0'),('Chasse','bool','false'),('Voit','bool','false'),('Attend','real','0.0'),('Limite','real','0.0'),('Vit','real','0.0'),('Allure','real','1.0')):assert g.add_member_variable(n,Bt(t),v),n
for n in('Maison','But','Dir'):assert g.add_member_variable(n,VT,''),n
for n in('Explo','Rayon'):B.set_blueprint_variable_instance_editable(b,n,True)
func(b,'Avancer').add_graph_input_parameter('Dt',Bt('real'),'0.0');assert B.compile_blueprint(b);save(b)
GS_='/Script/Engine.GameplayStatics:';AC='/Script/Engine.Actor:'
def f_(g,path,**k):
    n=call(g,path)
    for a,v in k.items():put(n,a,v)
    return n
rv=lambda n:src(n,'ReturnValue')
def brk(g,v):n=call(g,K+'BreakVector');put(n,'InVec',v);return n
def rule(g,n):
    k=getv(g,n,gm);put(k,'self',gval(g,'Rules'));return src(k,n)
def clampz(g,x,y):   # reste dans sa salle : carres de 12 m, 1,3 m de marge
    h=brk(g,gval(g,'Maison'))
    def c(v,a):
        lo=calc(g,'Multiply_DoubleDouble',A=calc(g,'Conv_IntToDouble',InInt=calc(g,'FFloor',A=calc(g,'Divide_DoubleDouble',A=src(h,a),B='1200'))),B='1200')
        return calc(g,'FClamp',Value=v,Min=calc(g,'Add_DoubleDouble',A=lo,B='130'),Max=calc(g,'Add_DoubleDouble',A=lo,B='1070'))
    return calc(g,'MakeVector',X=c(x,'X'),Y=c(y,'Y'),Z=src(h,'Z'))
# 1. apparition : jamais pendant l'epilogue ; les nouveaux (Explo) seulement en Exploration, nuit commencee
g=graph(b,'Refresh');ge=next(n for n in g.list_all_nodes() if n.get_node_title().startswith('integer >= integer') or 'GreaterEqual' in n.get_name() or '>=' in n.get_node_title())
o=out(ge,'ReturnValue');C=list(o.list_connected_pins());assert C,'seuil introuvable';o.break_pin_links()
new_=both(g,src(ge,'ReturnValue'),both(g,calc(g,'NotEqual_IntInt',A=sv(g,'SeqState'),B='4'),calc(g,'BooleanOR',A=not_(g,gval(g,'Explo')),B=both(g,sv(g,'ExploActive'),sv(g,'ShiftStarted')))))
for p in C:link(out(*new_),p)
layout(g,entry(g))
# 2. Guetter (0,1 s) : signaler sa distance, demander au GameMode s'il poursuit, choisir le prochain but
g=graph(b,'Guetter');clean(g);e=entry(g);pw=rv(call(g,GS_+'GetPlayerPawn'))
ok=both(g,gval(g,'Present'),rv(f_(g,SYS+'IsValid',Object=pw)))
me=rv(call(g,AC+'K2_GetActorLocation'));pl=rv(f_(g,AC+'K2_GetActorLocation',self=pw));dist=calc(g,'Vector_Distance2D',V1=me,V2=pl)
def say(d):return f_(g,yfunc(gm,'ReportInfected'),self=gval(g,'Rules'),Who=selfpin(g),Distance=d)
br=seq(e,branch(g,ok));go(g,br,[say('99999.0'),gset(g,'Chasse','false')],'else')
ask=f_(g,yfunc(gm,'InfectedChase'),self=gval(g,'Rules'),ZoneId=gval(g,'ZoneId'),Distance=dist,Chasing=gval(g,'Chasse'))
a=go(g,br,[say(dist),ask,gset(g,'Voit',src(ask,'Chase'))])
ch=seq(a,branch(g,calc(g,'NotEqual_BoolBool',A=gval(g,'Voit'),B=gval(g,'Chasse'))))
def ton(p,vol,col):
    l=f_(g,'/Script/Engine.LightComponent:SetLightColor',self=comp_(g,'Lueur'),NewLightColor=col)
    return [f_(g,'/Script/Engine.AudioComponent:SetPitchMultiplier',self=comp_(g,'Rale'),NewPitchMultiplier=p),f_(g,'/Script/Engine.AudioComponent:SetVolumeMultiplier',self=comp_(g,'Rale'),NewVolumeMultiplier=vol),l]
st=seq(ch,gset(g,'Chasse',gval(g,'Voit')));w=seq(st,branch(g,gval(g,'Chasse')))
go(g,w,ton('1.25','1.0','(R=1.0,G=0.25,B=0.15,A=1.0)'))
go(g,w,ton('1.0','0.7','(R=0.61,G=0.75,B=0.58,A=1.0)')+[gset(g,'But',gval(g,'Maison')),gset(g,'Attend',calc(g,'Add_DoubleDouble',A=clock(g),B='1.0')),gset(g,'Limite',calc(g,'Add_DoubleDouble',A=clock(g),B='10.0'))],'else')
p=brk(g,pl);c2=seq(ch,branch(g,gval(g,'Chasse')),'else');seq(c2,gset(g,'But',clampz(g,src(p,'X'),src(p,'Y'))))
arr=seq(c2,branch(g,calc(g,'BooleanOR',A=calc(g,'Less_DoubleDouble',A=calc(g,'Vector_Distance2D',V1=me,V2=gval(g,'But')),B='40'),B=calc(g,'Greater_DoubleDouble',A=clock(g),B=gval(g,'Limite')))),'else')
hm=brk(g,gval(g,'Maison'));rd=lambda:calc(g,'Multiply_DoubleDouble',A=gval(g,'Rayon'),B=calc(g,'RandomFloatInRange',Min='-1',Max='1'))
go(g,arr,[gset(g,'Attend',calc(g,'Add_DoubleDouble',A=clock(g),B=calc(g,'RandomFloatInRange',Min='0.8',Max='3.0'))),gset(g,'Limite',calc(g,'Add_DoubleDouble',A=gval(g,'Attend'),B='10.0')),
 gset(g,'But',clampz(g,calc(g,'Add_DoubleDouble',A=src(hm,'X'),B=rd()),calc(g,'Add_DoubleDouble',A=src(hm,'Y'),B=rd())))]);layout(g,e);assert B.compile_blueprint(b)
# 3. Avancer (chaque image, infecte present en Exploration)
g=graph(b,'Avancer');e=entry(g);dt=src(e,'Dt');me=rv(call(g,AC+'K2_GetActorLocation'));bt=gval(g,'But')
loin=calc(g,'Vector_Distance2D',V1=me,V2=bt)
vers=calc(g,'Normal',A=calc(g,'Multiply_VectorVector',A=calc(g,'Subtract_VectorVector',A=bt,B=me),B='1.0,1.0,0.0'))
arret=calc(g,'BooleanOR',A=calc(g,'Less_DoubleDouble',A=clock(g),B=gval(g,'Attend')),B=calc(g,'Less_DoubleDouble',A=loin,B='25'))
vis_=calc(g,'SelectFloat',A=rule(g,'ChaseSpeed'),B=calc(g,'SelectFloat',A='0.0',B=rule(g,'WanderSpeed'),bPickA=arret),bPickA=gval(g,'Chasse'))
vit=calc(g,'FInterpTo',Current=gval(g,'Vit'),Target=calc(g,'Multiply_DoubleDouble',A=vis_,B=gval(g,'Allure')),DeltaTime=dt,InterpSpeed='3.0')
up=lambda v:calc(g,'Add_VectorVector',A=v,B='0.0,0.0,90.0')
sc=lambda v,k:calc(g,'Multiply_VectorFloat',A=v,B=k)
D=gset(g,'Dir',vers)
# capsule de 25 a 155 cm de haut : murs et meubles bas compris
def sonde(k,r):return f_(g,SYS+'CapsuleTraceSingle',Start=up(me),End=up(calc(g,'Add_VectorVector',A=me,B=sc(gval(g,'Dir'),k))),Radius=r,HalfHeight='65.0',TraceChannel='TraceTypeQuery1')
plat=lambda v:calc(g,'Normal',A=calc(g,'Multiply_VectorVector',A=v,B='1.0,1.0,0.0'))
def hit_(t):h=call(g,GS_+'BreakHitResult');wire(t,'OutHit',h,'Hit');return h
tr=sonde('45.0','28.0');n_=plat(src(hit_(tr),'Normal'))
cote=calc(g,'Add_VectorVector',A=gval(g,'Dir'),B=sc(calc(g,'RotateAngleAxis',InVect=gval(g,'Dir'),AngleDeg='90.0',Axis='0.0,0.0,1.0'),'0.5'))
# obstacle : glisser le long, en s'ecartant un peu ; seconde sonde, plus fine, avant d'avancer
D2=gset(g,'Dir',plat(calc(g,'Add_VectorVector',A=calc(g,'ProjectVectorOnToPlane',V=cote,PlaneNormal=n_),B=sc(n_,'0.3'))))
tr2=sonde('20.0','24.0');libre=calc(g,'BooleanOR',A=not_(g,rv(tr2)),B=src(hit_(tr2),'bInitialOverlap'))
pas=calc(g,'FMin',A=calc(g,'Multiply_DoubleDouble',A=gval(g,'Vit'),B=dt),B=loin)
nl=brk(g,calc(g,'Add_VectorVector',A=me,B=sc(gval(g,'Dir'),pas)))
rot=rv(call(g,AC+'K2_GetActorRotation'))
tour=calc(g,'SelectRotator',A=calc(g,'RInterpTo',Current=rot,Target=calc(g,'Conv_VectorToRotator',InVec=gval(g,'Dir')),DeltaTime=dt,InterpSpeed='4.0'),B=rot,bPickA=calc(g,'Greater_DoubleDouble',A=gval(g,'Vit'),B='8.0'))
mv=f_(g,AC+'K2_SetActorLocationAndRotation',NewLocation=clampz(g,src(nl,'X'),src(nl,'Y')),NewRotation=tour)
si=paste(g,'DynamicCast','TargetType="/Script/CoreUObject.Class\'/Script/Engine.AnimSingleNodeInstance\'"');put(si,'Object',rv(f_(g,'/Script/Engine.SkeletalMeshComponent:GetAnimInstance',self=comp_(g,'Corps'))));aso=next(str(p.get_pin_name()) for p in si.list_output_pins() if str(p.get_pin_name()).startswith('As'))
m=calc(g,'FClamp',Value=calc(g,'Divide_DoubleDouble',A=gval(g,'Vit'),B='150'),Min='0',Max='1')   # part de marche
pos=f_(g,'/Script/Engine.AnimSingleNodeInstance:SetBlendSpacePosition',self=src(si,aso),InPosition=calc(g,'MakeVector',X=calc(g,'Multiply_DoubleDouble',A=m,B='100')))
# cadence : foulee de 450 cm en marche pleine ; la duree du cycle passe de 7,5 s (attente) a 1,5 s (marche)
cad=calc(g,'Divide_DoubleDouble',A=calc(g,'Multiply_DoubleDouble',A=gval(g,'Vit'),B=calc(g,'Lerp',A='7.5',B='1.5',Alpha=m)),B=calc(g,'Lerp',A='0',B='450',Alpha=calc(g,'FMax',A=m,B='0.05')))
ry=f_(g,'/Script/Engine.SkeletalMeshComponent:SetPlayRate',self=comp_(g,'Corps'),Rate=calc(g,'Lerp',A='0.9',B=cad,Alpha=calc(g,'FMin',A=calc(g,'Multiply_DoubleDouble',A=m,B='4'),B='1')))
s=go(g,e,[gset(g,'Vit',vit),D,tr]);h=seq(s,branch(g,rv(tr)));w2=branch(g,libre);go(g,h,[D2,tr2,w2]);seq(w2,mv);link(out(h,'else'),inp(mv,'execute'));go(g,mv,[ry,si,pos]);link(out(w2,'else'),inp(ry,'execute'));layout(g,e);assert B.compile_blueprint(b)
# 4. depart : point d'attache, allure propre ; puis Tick
g=graph(b);last=next(n for n in g.list_all_nodes() if n.get_node_title()=='Refresh' and inp(n,'execute').list_connected_pins()[0].get_owning_node().get_node_title().startswith('Bind Event'))
me=rv(call(g,AC+'K2_GetActorLocation'));before(g,last,[gset(g,'Maison',me),gset(g,'But',me),gset(g,'Allure',calc(g,'RandomFloatInRange',Min='0.9',Max='1.08'))])
t=g.find_event_node('ReceiveTick') or B.add_event_override(b,'ReceiveTick',(0,1800));k=seq(t,branch(g,both(g,gval(g,'Present'),sv(g,'ExploActive'))));av=selfcall(g,'Avancer') if False else call(g,yfunc(b,'Avancer'));put(av,'Dt',src(t,'DeltaSeconds'));seq(k,av)
assert B.compile_blueprint(b);save(b);print('LK PASS mob_step3');u.SystemLibrary.quit_editor()
