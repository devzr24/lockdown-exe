import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from radio import strcall
Bt=B.get_basic_type_by_name
ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
p='/Game/Blueprints/BP_Survivor'
assert not A.does_asset_exist(p),'delete file first'
f=u.BlueprintFactory();f.set_editor_property('parent_class',u.Actor)
b=u.AssetToolsHelpers.get_asset_tools().create_asset('BP_Survivor','/Game/Blueprints',u.Blueprint,f)
hs=ss_.k2_gather_subobject_data_for_blueprint(b)
h,fail=ss_.add_new_subobject(u.AddNewSubobjectParams(parent_handle=hs[0],new_class=u.SkeletalMeshComponent,blueprint_context=b));assert not str(fail),fail
ss_.rename_subobject(h,'Mesh');mesh=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
MP='/Game/Characters/Mannequins/'
mesh.set_editor_property('skeletal_mesh_asset',u.load_asset(MP+'Meshes/SKM_Manny_Simple'))
mesh.set_editor_property('relative_rotation',u.Rotator(0,0,-90));mesh.set_collision_profile_name('NoCollision')
g=graph(b)
vt=B.get_struct_type(u.Vector.static_struct())
for n,t,d in (('GroupId',Bt('string'),'G1'),('Mode',Bt('int'),'0'),('Leg',Bt('int'),'0'),('St',Bt('int'),'0'),('Arrived',Bt('bool'),'false'),('Speed',Bt('real'),'150'),('Home',vt,''),('Via',vt,''),('Exit',vt,'')):
    assert g.add_member_variable(n,t,d),n
assert g.add_member_variable('AliveMat',B.get_object_reference_type(u.MaterialInterface.static_class()),'')
assert g.add_member_variable('State',B.get_object_reference_type(gs.generated_class()),'')
for n in ('GroupId','Via','Exit','AliveMat','Speed'):B.set_blueprint_variable_instance_editable(b,n,True)
RET={}
for nm in ('GetStatus','GetTarget','Refresh','WalkStep','Face','Evacuate','ResetPose'):
    f=func(b,nm)
    if nm=='GetStatus':RET[nm]=f.add_graph_output_parameter('Status',Bt('int'))
    if nm=='GetTarget':RET[nm]=f.add_graph_output_parameter('Target',vt)
save(b)
def sc(g,n):return call(g,yfunc(b,n))
def pcall(g,path,**kw):
    n=call(g,path)
    for k,v in kw.items():put(n,k,v)
    return n
def comp_(g,name):return src(getv(g,name),name)
def selfn(g):return src(paste(g,'Self',''),'self')
IDLE=MP+'Anims/Unarmed/MM_Idle.MM_Idle';WALK=MP+'Anims/Unarmed/Walk/MF_Unarmed_Walk_Fwd.MF_Unarmed_Walk_Fwd';DEATH=MP+'Anims/Death/MM_Death_Back_01.MM_Death_Back_01'
def anim(g,path,loop):
    n=pcall(g,'/Script/Engine.SkeletalMeshComponent:PlayAnimation',self=comp_(g,'Mesh'));val(n,'NewAnimToPlay',path);val(n,'bLooping',str(loop).lower());return n
def mat(g,path=None):
    out=[]
    for i in (0,1):
        n=pcall(g,'/Script/Engine.PrimitiveComponent:SetMaterial',self=comp_(g,'Mesh'),ElementIndex=i)
        if path:val(n,'Material',path)
        else:put(n,'Material',gval(g,'AliveMat'))
        out.append(n)
    return out
def snd(g,path,pitch=1.0):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySoundAtLocation');val(n,'Sound',path);val(n,'PitchMultiplier',pitch)
    put(n,'Location',src(call(g,'/Script/Engine.Actor:K2_GetActorLocation'),'ReturnValue'));return n
def eqi(g,a,v):return calc(g,'EqualEqual_IntInt',A=a,B=str(v))
# GetStatus
g=graph(b,'GetStatus');e=entry(g)
def st_of(var):
    br=paste(g,'BreakStruct','StructType="/Game/Data/S_Group.S_Group"');put(br,'S_Group',sv(g,var))
    pin=next(str(p.get_pin_name()) for p in br.list_output_pins() if str(p.get_pin_name()).startswith('Status'))
    return calc(g,'Conv_ByteToInt',InByte=src(br,pin))
sel=calc(g,'SelectInt',A=st_of('Group'),B=st_of('SecondGroup'),bPickA=strcall(g,'EqualEqual_StrStr',A=gval(g,'GroupId'),B='G1'))
put(RET['GetStatus'],'Status',sel);seq(e,RET['GetStatus']);layout(g,e)
# GetTarget
g=graph(b,'GetTarget');e=entry(g)
t=call(g,K+'SelectVector');put(t,'A',gval(g,'Via'));put(t,'B',gval(g,'Exit'));put(t,'bPickA',eqi(g,gval(g,'Leg'),0))
put(RET['GetTarget'],'Target',src(t,'ReturnValue'));seq(e,RET['GetTarget']);layout(g,e)
# Face
g=graph(b,'Face');clean(g);e=entry(g)
T=sc(g,'GetTarget');put(T,'self',selfn(g));seq(e,T)
lk=call(g,K+'FindLookAtRotation');put(lk,'Start',src(call(g,'/Script/Engine.Actor:K2_GetActorLocation'),'ReturnValue'));put(lk,'Target',src(T,'Target'))
mk=call(g,K+'MakeRotator');put(mk,'Roll',0);put(mk,'Pitch',0)
br=call(g,K+'BreakRotator');put(br,'InRot',src(lk,'ReturnValue'));put(mk,'Yaw',src(br,'Yaw'))
sr=pcall(g,'/Script/Engine.Actor:K2_SetActorRotation',NewRotation=src(mk,'ReturnValue'));val(sr,'bTeleportPhysics','false');seq(T,sr);layout(g,e)
# Evacuate
g=graph(b,'Evacuate');clean(g);e=entry(g)
hd=pcall(g,'/Script/Engine.Actor:SetActorHiddenInGame');val(hd,'bNewHidden','true')
go(g,e,[gset(g,'Mode','3'),timer(g,'WalkStep'),hd,snd(g,'/Game/LOCKDOWN/Audio/UI/SW_Sys_PowerUp.SW_Sys_PowerUp',1.4)]);layout(g,e)
# ResetPose
g=graph(b,'ResetPose');clean(g);e=entry(g)
hd=pcall(g,'/Script/Engine.Actor:SetActorHiddenInGame');val(hd,'bNewHidden','false')
tp=pcall(g,'/Script/Engine.Actor:K2_SetActorLocation',NewLocation=gval(g,'Home'));val(tp,'bSweep','false');val(tp,'bTeleport','true')
go(g,e,[timer(g,'WalkStep'),gset(g,'Mode','0'),gset(g,'Leg','0'),gset(g,'Arrived','false'),tp,hd]+mat(g)+[anim(g,IDLE,True)]);layout(g,e)
# WalkStep
g=graph(b,'WalkStep');clean(g);e=entry(g)
T=sc(g,'GetTarget');put(T,'self',selfn(g));seq(e,T)
cur=src(call(g,'/Script/Engine.Actor:K2_GetActorLocation'),'ReturnValue')
ip=call(g,K+'VInterpTo_Constant');put(ip,'Current',cur);put(ip,'Target',src(T,'Target'));put(ip,'DeltaTime',0.02);put(ip,'InterpSpeed',gval(g,'Speed'))
mv=pcall(g,'/Script/Engine.Actor:K2_SetActorLocation',NewLocation=src(ip,'ReturnValue'));val(mv,'bSweep','false');val(mv,'bTeleport','false')
seq(T,mv)
dn=branch(g,calc(g,'EqualEqual_VectorVector',A=src(ip,'ReturnValue'),B=src(T,'Target'),ErrorTolerance=1.0));seq(mv,dn)
leg=branch(g,eqi(g,gval(g,'Leg'),0));seq(dn,leg)
go(g,leg,[gset(g,'Leg','1'),sc(g,'Face')])
S=sc(g,'GetStatus');put(S,'self',selfn(g))
go(g,leg,[timer(g,'WalkStep'),gset(g,'Arrived','true'),anim(g,IDLE,True),S],'else')
ev=branch(g,eqi(g,src(S,'Status'),3));seq(S,ev);seq(ev,sc(g,'Evacuate'));layout(g,e)
# Refresh
g=graph(b,'Refresh');clean(g);e=entry(g)
S=sc(g,'GetStatus');put(S,'self',selfn(g));seq(e,S);stt=src(S,'Status')
s1=gset(g,'St',stt);seq(S,s1)
dead=branch(g,eqi(g,gval(g,'St'),2));seq(s1,dead)
nd=branch(g,calc(g,'NotEqual_IntInt',A=gval(g,'Mode'),B='2'));seq(dead,nd)
go(g,nd,[gset(g,'Mode','2'),timer(g,'WalkStep')]+mat(g,'/Game/LOCKDOWN/Materials/MI_Surv_Dead.MI_Surv_Dead')+[anim(g,DEATH,False),snd(g,'/Game/LOCKDOWN/Audio/Alarms/SW_Siren.SW_Siren',1.0)])
mvg=branch(g,calc(g,'BooleanOR',A=eqi(g,gval(g,'St'),1),B=eqi(g,gval(g,'St'),3)));seq(dead,mvg,'else')
start=branch(g,eqi(g,gval(g,'Mode'),0));seq(mvg,start)
go(g,start,[gset(g,'Mode','1'),gset(g,'Leg','0'),gset(g,'Arrived','false'),sc(g,'Face'),anim(g,WALK,True),snd(g,'/Game/LOCKDOWN/Audio/UI/SW_Radio_Static.SW_Radio_Static',1.0),timer(g,'WalkStep',0.02,True)])
fin=branch(g,both(g,eqi(g,gval(g,'Mode'),1),both(g,gval(g,'Arrived'),eqi(g,gval(g,'St'),3))));seq(start,fin,'else');seq(fin,sc(g,'Evacuate'))
back=branch(g,calc(g,'NotEqual_IntInt',A=gval(g,'Mode'),B='0'));seq(mvg,back,'else');seq(back,sc(g,'ResetPose'));layout(g,e)
save(b)
# EventGraph
g=graph(b)
for n in g.list_all_nodes():
    if n.get_class().get_name()!='K2Node_Event':g.remove_nodes([n])
bp_=g.find_event_node('ReceiveBeginPlay') or B.add_event_override(b,'ReceiveBeginPlay',(0,0))
props='DelegateReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C\'",MemberName="OnStateChanged")'
r1=getter(g,gs)
bind=paste(g,'AddDelegate',props);put(bind,'self',state(g))
cb=g.add_custom_event_node('StateChanged');wire(cb,'OutputDelegate',bind,'Delegate')
home=gset(g,'Home',src(call(g,'/Script/Engine.Actor:K2_GetActorLocation'),'ReturnValue'))
mm=[]
for i in (0,1):
    n=pcall(g,'/Script/Engine.PrimitiveComponent:SetMaterial',self=comp_(g,'Mesh'),ElementIndex=i,Material=gval(g,'AliveMat'));mm.append(n)
pl=pcall(g,'/Script/Engine.SkeletalMeshComponent:PlayAnimation',self=comp_(g,'Mesh'));val(pl,'NewAnimToPlay',IDLE);val(pl,'bLooping','true')
go(g,bp_,[r1,gset(g,'State',src(r1,'ReturnValue')),home]+mm+[pl,bind,sc(g,'Refresh')])
seq(cb,sc(g,'Refresh'))
try:
    ep=B.add_event_override(b,'ReceiveEndPlay',(0,0))
    rm=paste(g,'RemoveDelegate',props);put(rm,'self',state(g));wire(cb,'OutputDelegate',rm,'Delegate');seq(ep,rm)
except Exception as ex:print('LK endplay skip',ex)
layout(g,bp_);save(b);print('LK survivor done')
u.SystemLibrary.quit_editor()
