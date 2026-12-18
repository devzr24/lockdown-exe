import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from radio import strcall
Bt=B.get_basic_type_by_name
ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
p='/Game/Blueprints/BP_Door'
if A.does_asset_exist(p):A.delete_asset(p)
f=u.BlueprintFactory();f.set_editor_property('parent_class',u.Actor)
b=u.AssetToolsHelpers.get_asset_tools().create_asset('BP_Door','/Game/Blueprints',u.Blueprint,f)
def comp(cls,name,parent=None):
    hs=ss_.k2_gather_subobject_data_for_blueprint(b)
    h,fail=ss_.add_new_subobject(u.AddNewSubobjectParams(parent_handle=parent or hs[0],new_class=cls,blueprint_context=b));assert not str(fail),fail
    ss_.rename_subobject(h,name);return h,u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
MK='/Game/LOCKDOWN/Environment/Megakit/Platforms/'
V=u.Vector
_,fr=comp(u.StaticMeshComponent,'Frame');fr.set_editor_property('static_mesh',u.load_asset(MK+'Door_Frame_Square'));fr.set_collision_profile_name('NoCollision')
_,pa=comp(u.StaticMeshComponent,'PanelA');pa.set_editor_property('static_mesh',u.load_asset(MK+'Door_Simple'));pa.set_collision_profile_name('NoCollision');pa.set_editor_property('relative_location',V(-211,0,0))
_,pb=comp(u.StaticMeshComponent,'PanelB');pb.set_editor_property('static_mesh',u.load_asset(MK+'Door_Simple'));pb.set_collision_profile_name('NoCollision');pb.set_editor_property('relative_rotation',u.Rotator(0,0,180));pb.set_editor_property('relative_location',V(211,0,0))
_,bx=comp(u.BoxComponent,'Block');bx.set_editor_property('box_extent',V(215,40,205));bx.set_editor_property('relative_location',V(0,0,205));bx.set_collision_profile_name('BlockAll')
g=graph(b)
for n,t,d in (('DoorId','string','b1 b2'),('CurPos','real','211'),('TargetPos','real','211'),('OpenDist','real','211'),('Speed','real','420')):
    assert g.add_member_variable(n,Bt(t),d),n
B.set_blueprint_variable_instance_editable(b,'DoorId',True)
for n,o in (('State',gs),):assert g.add_member_variable(n,B.get_object_reference_type(o.generated_class()),'')
RET=[]
for nm in ('IsLocked','Refresh','AnimStep'):
    f=func(b,nm)
    if nm=='IsLocked':RET.append(f.add_graph_output_parameter('Locked',Bt('bool')))
save(b)
def sc(g,n):return call(g,yfunc(b,n))
def pcall(g,path,**kw):
    n=call(g,path)
    for k,v in kw.items():put(n,k,v)
    return n
def comp_(g,name):return src(getv(g,name),name)
g=graph(b,'IsLocked');e=entry(g)
ident=strcall(g,'ToLower',SourceString=strcall(g,'Trim',SourceString=gval(g,'DoorId')))
terms=[both(g,strcall(g,'EqualEqual_StrStr',A=ident,B='b%s b%s'%(x[0],x[1])),sv(g,doorvar(x))) for x in edges]
put(RET[0],'Locked',anyof(g,terms));seq(e,RET[0]);layout(g,e)
g=graph(b,'Refresh');clean(g);e=entry(g)
L=sc(g,'IsLocked');put(L,'self',src(paste(g,'Self',''),'self'));seq(e,L)
br=branch(g,src(L,'Locked'));seq(L,br)
c1=pcall(g,'/Script/Engine.PrimitiveComponent:SetCollisionEnabled',self=comp_(g,'Block'));val(c1,'NewType','QueryAndPhysics')
c2=pcall(g,'/Script/Engine.PrimitiveComponent:SetCollisionEnabled',self=comp_(g,'Block'));val(c2,'NewType','NoCollision')
go(g,br,[gset(g,'TargetPos','0'),c1]);go(g,br,[gset(g,'TargetPos',gval(g,'OpenDist')),c2],'else')
tm=timer(g,'AnimStep',0.02,True);seq(c1,tm);seq(c2,tm);layout(g,e)
g=graph(b,'AnimStep');clean(g);e=entry(g)
ip=call(g,K+'FInterpTo_Constant');put(ip,'Current',gval(g,'CurPos'));put(ip,'Target',gval(g,'TargetPos'));put(ip,'DeltaTime',0.02);put(ip,'InterpSpeed',gval(g,'Speed'))
s1=gset(g,'CurPos',src(ip,'ReturnValue'))
na=calc(g,'Multiply_DoubleDouble',A=gval(g,'CurPos'),B='-1')
va=call(g,K+'MakeVector');put(va,'X',na);put(va,'Y',0);put(va,'Z',0)
vb=call(g,K+'MakeVector');put(vb,'X',gval(g,'CurPos'));put(vb,'Y',0);put(vb,'Z',0)
sa=pcall(g,'/Script/Engine.SceneComponent:K2_SetRelativeLocation',self=comp_(g,'PanelA'),NewLocation=src(va,'ReturnValue'))
sb=pcall(g,'/Script/Engine.SceneComponent:K2_SetRelativeLocation',self=comp_(g,'PanelB'),NewLocation=src(vb,'ReturnValue'))
done=branch(g,calc(g,'EqualEqual_DoubleDouble',A=gval(g,'CurPos'),B=gval(g,'TargetPos')))
go(g,e,[s1,sa,sb,done]);seq(done,timer(g,'AnimStep'));layout(g,e)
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
layout(g,bp_);save(b);print('LK door done')
u.SystemLibrary.quit_editor()
