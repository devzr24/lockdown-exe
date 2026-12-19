import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from morale import isstate
Bt=B.get_basic_type_by_name
ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
p='/Game/Blueprints/BP_GuideMarker'
if A.does_asset_exist(p):A.delete_asset(p)
f=u.BlueprintFactory();f.set_editor_property('parent_class',u.Actor)
b=u.AssetToolsHelpers.get_asset_tools().create_asset('BP_GuideMarker','/Game/Blueprints',u.Blueprint,f)
def comp(cls,name,parent=None):
    hs=ss_.k2_gather_subobject_data_for_blueprint(b)
    h,fail=ss_.add_new_subobject(u.AddNewSubobjectParams(parent_handle=parent or hs[0],new_class=cls,blueprint_context=b));assert not str(fail),fail
    ss_.rename_subobject(h,name);return h,u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
V=u.Vector
_,lab=comp(u.TextRenderComponent,'Label')
lab.set_editor_property('world_size',26.0);lab.set_editor_property('horizontal_alignment',u.HorizTextAligment.EHTA_CENTER);lab.set_editor_property('vertical_alignment',u.VerticalTextAligment.EVRTA_TEXT_CENTER)
lab.set_editor_property('text_render_color',u.Color(255,214,90,255));lab.set_editor_property('text',u.Text('REPÈRE'))
lab.set_editor_property('visible',False)
g=graph(b)
assert g.add_member_variable('Mode',Bt('byte'),'0');B.set_blueprint_variable_instance_editable(b,'Mode',True)
assert g.add_member_variable('State',B.get_object_reference_type(gs.generated_class()),'')
func(b,'Refresh');save(b);assert B.compile_blueprint(b)
def selfn(g):return src(paste(g,'Self',''),'self')
g=graph(b,'Refresh');e=entry(g)
def N(x):return calc(g,'Not_PreBool',A=x)
def AND(*xs):
    r=xs[0]
    for x in xs[1:]:r=calc(g,'BooleanAND',A=r,B=x)
    return r
def OR(a,c):return calc(g,'BooleanOR',A=a,B=c)
def ph(k):return calc(g,'EqualEqual_ByteByte',A=sv(g,'Phase'),B=str(k))
base=AND(sv(g,'GuidedRun'),sv(g,'ShiftStarted'),N(sv(g,'Finished')))
c0=AND(base,ph(1),sv(g,'DoorLocked'),N(sv(g,'LockedB15')))
c1=AND(base,ph(1),N(sv(g,'LockedB15')))
c2=AND(base,ph(1),sv(g,'LockedB15'),N(sv(g,'DoorLocked')),N(sv(g,'LockedB12')))
waiting=OR(isstate(g,'G1',0),isstate(g,'G2',0))
c3=AND(base,ph(2),waiting,N(sv(g,'LockedB12')))
def m(k):return calc(g,'EqualEqual_ByteByte',A=src(getv(g,'Mode'),'Mode'),B=str(k))
show=OR(OR(AND(m(0),c0),AND(m(1),c1)),OR(AND(m(2),c2),AND(m(3),c3)))
sv_=call(g,'/Script/Engine.SceneComponent:SetVisibility');put(sv_,'self',src(getv(g,'Label'),'Label'));put(sv_,'bNewVisibility',show)
go(g,e,[sv_]);layout(g,e)
g=graph(b);clean(g)
bp_=g.find_event_node('ReceiveBeginPlay') or B.add_event_override(b,'ReceiveBeginPlay',(0,0))
r1=getter(g,gs)
props='DelegateReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C\'",MemberName="OnStateChanged")'
bind=paste(g,'AddDelegate',props);put(bind,'self',state(g))
cb=g.add_custom_event_node('StateChanged');wire(cb,'OutputDelegate',bind,'Delegate')
rf=call(g,yfunc(b,'Refresh'));put(rf,'self',selfn(g))
go(g,bp_,[r1,gset(g,'State',src(r1,'ReturnValue')),bind,rf])
rf2=call(g,yfunc(b,'Refresh'));put(rf2,'self',selfn(g));seq(cb,rf2)
layout(g,bp_)
assert B.compile_blueprint(b);save(b);print('LK guide bp ok')
u.SystemLibrary.quit_editor()
