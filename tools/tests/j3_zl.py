import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from rescue_rules import not_
from radio import strcall
Bt=B.get_basic_type_by_name
ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
V=u.Vector
p='/Game/Blueprints/BP_ZoneLight'
if A.does_asset_exist(p):A.delete_asset(p)
f=u.BlueprintFactory();f.set_editor_property('parent_class',u.Actor)
b=u.AssetToolsHelpers.get_asset_tools().create_asset('BP_ZoneLight','/Game/Blueprints',u.Blueprint,f)
hs=ss_.k2_gather_subobject_data_for_blueprint(b)
h,fail=ss_.add_new_subobject(u.AddNewSubobjectParams(parent_handle=hs[0],new_class=u.PointLightComponent,blueprint_context=b));assert not str(fail),fail
ss_.rename_subobject(h,'Light');lt=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
lt.set_editor_property('intensity',1000.0);lt.set_editor_property('attenuation_radius',1500.0)
g=graph(b)
for n,t,d in (('ZoneId',Bt('string'),'B1'),('BaseIntensity',Bt('real'),'1000'),('LastInf',Bt('int'),'0'),('Pulsing',Bt('bool'),'false'),('Dim',Bt('bool'),'false')):
    assert g.add_member_variable(n,t,d),n
for n in ('ZoneId','BaseIntensity'):B.set_blueprint_variable_instance_editable(b,n,True)
assert g.add_member_variable('State',B.get_object_reference_type(gs.generated_class()),'')
f=func(b,'GetInfection');RET=f.add_graph_output_parameter('Level',Bt('int'))
for nm in ('Refresh','PulseStep'):func(b,nm)
save(b)
def sc(g,n):return call(g,yfunc(b,n))
def pcall(g,path,**kw):
    n=call(g,path)
    for k,v in kw.items():put(n,k,v)
    return n
def comp_(g,name):return src(getv(g,name),name)
def snd(g,path,pitch=1.0,vol=1.0):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySoundAtLocation');val(n,'Sound',path);val(n,'PitchMultiplier',pitch);val(n,'VolumeMultiplier',vol)
    put(n,'Location',src(call(g,'/Script/Engine.Actor:K2_GetActorLocation'),'ReturnValue'));return n
K='/Script/Engine.KismetMathLibrary:'
g=graph(b,'GetInfection');e=entry(g)
ident=gval(g,'ZoneId')
acc=sv(g,'B6Infection')
for z in '12345':
    acc=calc(g,'SelectInt',A=sv(g,'B%sInfection'%z),B=acc,bPickA=strcall(g,'EqualEqual_StrStr',A=ident,B='B'+z))
put(RET,'Level',acc);seq(e,RET);layout(g,e)
g=graph(b,'Refresh');clean(g);e=entry(g)
G=sc(g,'GetInfection');put(G,'self',src(paste(g,'Self',''),'self'));seq(e,G);inf=src(G,'Level')
lvl=sv(g,'CorruptionLevel')
t=calc(g,'FMax',A=calc(g,'Divide_DoubleDouble',A=calc(g,'Conv_IntToDouble',InInt=inf),B='3'),B=calc(g,'Multiply_DoubleDouble',A=calc(g,'Divide_DoubleDouble',A=calc(g,'Conv_IntToDouble',InInt=lvl),B='3'),B='0.5'))
lc=call(g,K+'LinearColorLerp');val(lc,'A','(R=0.85,G=0.93,B=1.0,A=1.0)');val(lc,'B','(R=1.0,G=0.06,B=0.04,A=1.0)');put(lc,'Alpha',t)
sl=pcall(g,'/Script/Engine.LightComponent:SetLightColor',self=comp_(g,'Light'),NewLightColor=src(lc,'ReturnValue'))
seq(G,sl)
rise=branch(g,calc(g,'Greater_IntInt',A=inf,B=gval(g,'LastInf')));seq(sl,rise)
hi=branch(g,calc(g,'GreaterEqual_IntInt',A=inf,B='3'));seq(rise,hi)
sA=snd(g,'/Game/LOCKDOWN/Audio/Alarms/SW_Alarm.SW_Alarm',1.0,0.3);sB=snd(g,'/Game/LOCKDOWN/Audio/UI/SW_Radio_Static.SW_Radio_Static',1.3,0.25)
seq(hi,sA);seq(hi,sB,'else')
last=gset(g,'LastInf',inf)
seq(sA,last);seq(sB,last);seq(rise,last,'else')
want=both(g,calc(g,'GreaterEqual_IntInt',A=inf,B='3'),not_(g,sv(g,'ReduceEffects')))
pb=branch(g,want);seq(last,pb)
st=branch(g,not_(g,gval(g,'Pulsing')));seq(pb,st)
go(g,st,[gset(g,'Pulsing','true'),timer(g,'PulseStep',0.5,True)])
cl=branch(g,gval(g,'Pulsing'));seq(pb,cl,'else')
si=pcall(g,'/Script/Engine.LightComponent:SetIntensity',self=comp_(g,'Light'),NewIntensity=gval(g,'BaseIntensity'))
go(g,cl,[gset(g,'Pulsing','false'),gset(g,'Dim','false'),timer(g,'PulseStep'),si])
layout(g,e)
g=graph(b,'PulseStep');clean(g);e=entry(g)
d=gset(g,'Dim',not_(g,gval(g,'Dim')))
mul=calc(g,'Multiply_DoubleDouble',A=gval(g,'BaseIntensity'),B=calc(g,'Add_DoubleDouble',A=calc(g,'Multiply_DoubleDouble',A=calc(g,'Conv_IntToDouble',InInt=calc(g,'Conv_BoolToInt',InBool=gval(g,'Dim'))),B='-0.7'),B='1.0'))
si=pcall(g,'/Script/Engine.LightComponent:SetIntensity',self=comp_(g,'Light'),NewIntensity=mul)
go(g,e,[d,si]);layout(g,e)
save(b)
g=graph(b)
for n in g.list_all_nodes():
    if n.get_class().get_name()!='K2Node_Event':g.remove_nodes([n])
bp_=g.find_event_node('ReceiveBeginPlay') or B.add_event_override(b,'ReceiveBeginPlay',(0,0))
props='DelegateReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C\'",MemberName="OnStateChanged")'
r1=getter(g,gs)
bind=paste(g,'AddDelegate',props);put(bind,'self',state(g))
cb=g.add_custom_event_node('StateChanged');wire(cb,'OutputDelegate',bind,'Delegate')
go(g,bp_,[r1,gset(g,'State',src(r1,'ReturnValue')),bind,sc(g,'Refresh')])
seq(cb,sc(g,'Refresh'))
try:
    ep=B.add_event_override(b,'ReceiveEndPlay',(0,0))
    rm=paste(g,'RemoveDelegate',props);put(rm,'self',state(g));wire(cb,'OutputDelegate',rm,'Delegate');seq(ep,rm)
except Exception as ex:print('LK endplay skip',ex)
layout(g,bp_);save(b);print('LK zonelight done')
u.SystemLibrary.quit_editor()
