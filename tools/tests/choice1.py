import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from ui import textint
Bt=B.get_basic_type_by_name
ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
p='/Game/Blueprints/BP_ChoiceSwitch'
if A.does_asset_exist(p):A.delete_asset(p)
f=u.BlueprintFactory();f.set_editor_property('parent_class',u.Actor)
b=u.AssetToolsHelpers.get_asset_tools().create_asset('BP_ChoiceSwitch','/Game/Blueprints',u.Blueprint,f)
def comp(cls,name,parent=None):
    hs=ss_.k2_gather_subobject_data_for_blueprint(b)
    h,fail=ss_.add_new_subobject(u.AddNewSubobjectParams(parent_handle=parent or hs[0],new_class=cls,blueprint_context=b));assert not str(fail),fail
    ss_.rename_subobject(h,name);return h,u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
V=u.Vector
_,body=comp(u.StaticMeshComponent,'Body');body.set_editor_property('static_mesh',u.load_asset('/Engine/BasicShapes/Cube'));body.set_editor_property('relative_scale3d',V(0.6,0.9,1.8));body.set_editor_property('relative_location',V(0,0,90));body.set_collision_profile_name('BlockAll')
_,lab=comp(u.TextRenderComponent,'Label');lab.set_editor_property('relative_location',V(40,0,230));lab.set_editor_property('world_size',11.0);lab.set_editor_property('horizontal_alignment',u.HorizTextAligment.EHTA_CENTER);lab.set_editor_property('text_render_color',u.Color(240,220,120,255))
g=graph(b)
assert g.add_member_variable('Choice',Bt('byte'),'1');B.set_blueprint_variable_instance_editable(b,'Choice',True)
assert g.add_member_variable('State',B.get_object_reference_type(gs.generated_class()),'')
assert g.add_member_variable('Rules',B.get_object_reference_type(gm.generated_class()),'')
func(b,'Refresh');func(b,'Interact');save(b);assert B.compile_blueprint(b)
def selfn(g):return src(paste(g,'Self',''),'self')
# Refresh
g=graph(b,'Refresh');e=entry(g)
is1=calc(g,'EqualEqual_ByteByte',A=src(getv(g,'Choice'),'Choice'),B='1')
def pick(g,a,bb):
    n=call(g,'/Script/Engine.KismetMathLibrary:SelectString');put(n,'A',a);put(n,'B',bb);put(n,'bPickA',is1);return src(n,'ReturnValue')
op1='PRÉSERVER LES PREUVES\nServeur : conserve les preuves, isole l’aile'
op2='SACRIFIER B6\nB6 : rétablit le réseau, efface les preuves'
cl1='SERVEUR · commande de l’aube\nverrouillée jusqu’au choix final'
cl2='DISJONCTEUR B6 · commande de l’aube\nverrouillée jusqu’au choix final'
txt=call(g,'/Script/Engine.KismetMathLibrary:SelectString');put(txt,'A',pick(g,op1,op2));put(txt,'B',pick(g,cl1,cl2));put(txt,'bPickA',sv(g,'ChoiceOpen'))
tt=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(tt,'InString',src(txt,'ReturnValue'))
st=call(g,'/Script/Engine.TextRenderComponent:K2_SetText');put(st,'self',src(getv(g,'Label'),'Label'));put(st,'Value',src(tt,'ReturnValue'))
go(g,e,[st]);layout(g,e)
# Interact : demande au GameMode
g=graph(b,'Interact');e=entry(g)
click=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(click,'Sound','/Game/LOCKDOWN/Audio/UI/SW_UI_Click.SW_UI_Click')
rq=call(g,yfunc(gm,'RequestFinalChoice'));put(rq,'self',src(getv(g,'Rules'),'Rules'));put(rq,'Choice',src(getv(g,'Choice'),'Choice'))
go(g,e,[click,rq]);layout(g,e)
# EventGraph : liaison au GameState et au GameMode
g=graph(b);clean(g)
bp_=g.find_event_node('ReceiveBeginPlay') or B.add_event_override(b,'ReceiveBeginPlay',(0,0))
r1=getter(g,gs);r2=getter(g,gm)
props='DelegateReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C\'",MemberName="OnStateChanged")'
bind=paste(g,'AddDelegate',props);put(bind,'self',state(g))
cb=g.add_custom_event_node('StateChanged');wire(cb,'OutputDelegate',bind,'Delegate')
rf=call(g,yfunc(b,'Refresh'));put(rf,'self',selfn(g))
go(g,bp_,[r1,gset(g,'State',src(r1,'ReturnValue')),r2,gset(g,'Rules',src(r2,'ReturnValue')),bind,rf])
rf2=call(g,yfunc(b,'Refresh'));put(rf2,'self',selfn(g));seq(cb,rf2)
layout(g,bp_)
assert B.compile_blueprint(b);save(b);print('LK choice bp ok')
u.SystemLibrary.quit_editor()
