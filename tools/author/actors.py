import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from rescue_rules import not_
from radio import strcall
Bt=B.get_basic_type_by_name
ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
V=u.Vector;K='/Script/Engine.KismetMathLibrary:'
def newbp(name):
    p='/Game/Blueprints/'+name
    if A.does_asset_exist(p):A.delete_asset(p)
    f=u.BlueprintFactory();f.set_editor_property('parent_class',u.Actor)
    return u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/Blueprints',u.Blueprint,f)
class Ctx:
    def __init__(s,b):s.b=b
    def comp(s,cls,name):
        hs=ss_.k2_gather_subobject_data_for_blueprint(s.b)
        h,fail=ss_.add_new_subobject(u.AddNewSubobjectParams(parent_handle=hs[0],new_class=cls,blueprint_context=s.b));assert not str(fail),fail
        ss_.rename_subobject(h,name);return u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
def sc(b,g,n):return call(g,yfunc(b,n))
def pcall(g,path,**kw):
    n=call(g,path)
    for k,v in kw.items():put(n,k,v)
    return n
def comp_(g,name):return src(getv(g,name),name)
def snd(g,path,pitch=1.0,vol=1.0):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySoundAtLocation');val(n,'Sound',path);val(n,'PitchMultiplier',pitch);val(n,'VolumeMultiplier',vol)
    put(n,'Location',src(call(g,'/Script/Engine.Actor:K2_GetActorLocation'),'ReturnValue'));return n
def settext(g,name,string_src):
    t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',string_src)
    st=pcall(g,'/Script/Engine.TextRenderComponent:K2_SetText',self=comp_(g,name))
    if inp(st,'Value').is_valid():wire(t,'ReturnValue',st,'Value')
    else:wire(t,'ReturnValue',st,'Text')
    return st
def lightcolor(g,name,rgb):
    n=pcall(g,'/Script/Engine.LightComponent:SetLightColor',self=comp_(g,name));val(n,'NewLightColor','(R=%s,G=%s,B=%s,A=1.0)'%rgb);return n
def eventgraph(b,tag):
    g=graph(b)
    for n in g.list_all_nodes():
        if n.get_class().get_name()!='K2Node_Event':g.remove_nodes([n])
    bp_=g.find_event_node('ReceiveBeginPlay') or B.add_event_override(b,'ReceiveBeginPlay',(0,0))
    props='DelegateReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C\'",MemberName="OnStateChanged")'
    r1=getter(g,gs);r2=getter(g,gm)
    bind=paste(g,'AddDelegate',props);put(bind,'self',state(g))
    cb=g.add_custom_event_node('StateChanged');wire(cb,'OutputDelegate',bind,'Delegate')
    go(g,bp_,[r1,gset(g,'State',src(r1,'ReturnValue')),r2,gset(g,'Rules',src(r2,'ReturnValue')),bind,sc(b,g,'Refresh')])
    seq(cb,sc(b,g,'Refresh'))
    try:
        ep=B.add_event_override(b,'ReceiveEndPlay',(0,0))
        rm=paste(g,'RemoveDelegate',props);put(rm,'self',state(g));wire(cb,'OutputDelegate',rm,'Delegate');seq(ep,rm)
    except Exception as ex:print('LK endplay skip',ex)
    layout(g,bp_);save(b)
def basics(b):
    g=graph(b)
    assert g.add_member_variable('State',B.get_object_reference_type(gs.generated_class()),'')
    assert g.add_member_variable('Rules',B.get_object_reference_type(gm.generated_class()),'')
def txtcomp(c,name,loc,rot,size,color):
    t=c.comp(u.TextRenderComponent,name);t.set_editor_property('relative_location',loc);t.set_editor_property('relative_rotation',rot)
    t.set_editor_property('world_size',size);t.set_editor_property('text_render_color',color);t.set_editor_property('horizontal_alignment',u.HorizTextAligment.EHTA_CENTER)
    t.set_collision_profile_name('NoCollision');return t
