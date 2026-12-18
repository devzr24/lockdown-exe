import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from rescue_rules import not_
from radio import strcall
Bt=B.get_basic_type_by_name
ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
V=u.Vector;K='/Script/Engine.KismetMathLibrary:'
WHICH=os.environ.get('WHICH','both')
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
# ================= BP_Breaker
def breaker():
    b=newbp('BP_Breaker');c=Ctx(b)
    n=0
    for pth in sorted(A.list_assets('/Game/LOCKDOWN/Environment/Props/Switchboard',True,False)):
        m=u.load_asset(pth)
        if isinstance(m,u.StaticMesh):
            k=c.comp(u.StaticMeshComponent,'P%d'%n);n+=1;k.set_editor_property('static_mesh',m);k.set_collision_profile_name('NoCollision')
    hit=c.comp(u.BoxComponent,'Hit');hit.set_editor_property('box_extent',V(100,24,100));hit.set_editor_property('relative_location',V(0,-6,0));hit.set_collision_profile_name('BlockAll')
    txtcomp(c,'Label',V(0,-17,-62),u.Rotator(0,0,-90),9.0,u.Color(235,235,235,255))
    lt=c.comp(u.PointLightComponent,'Voyant');lt.set_editor_property('relative_location',V(0,-45,30));lt.set_editor_property('intensity',500.0);lt.set_editor_property('attenuation_radius',320.0);lt.set_editor_property('cast_shadows',False);lt.set_editor_property('light_color',u.Color(255,60,40,255))
    basics(b)
    for nm in ('Refresh','Interact'):func(b,nm)
    save(b)
    g=graph(b,'Refresh');clean(g);e=entry(g)
    on=anyof(g,[sv(g,cam(z)) for z in zones])
    br=branch(g,on);seq(e,br)
    word=calc(g,'SelectString',A='ACTIVES',B='COUPÉES',bPickA=on)
    en=strcall(g,'Conv_IntToString',InInt=calc(g,'Round',A=sv(g,'Energy')))
    txt=strcall(g,'Concat_StrStr',A=strcall(g,'Concat_StrStr',A='CAMÉRAS ',B=word),B=strcall(g,'Concat_StrStr',A=' · ÉNERGIE ',B=en))
    s1=settext(g,'Label',txt)
    go(g,br,[lightcolor(g,'Voyant',('0.2','1.0','0.35')),s1]);go(g,br,[lightcolor(g,'Voyant',('1.0','0.15','0.1')),s1],'else')
    layout(g,e)
    g=graph(b,'Interact');clean(g);e=entry(g)
    rq=call(g,yfunc(gm,'ToggleCameras'));put(rq,'self',gval(g,'Rules'));seq(e,rq)
    ok=branch(g,src(rq,'On'));seq(rq,ok)
    go(g,ok,[snd(g,'/Game/LOCKDOWN/Audio/UI/SW_Sys_PowerUp.SW_Sys_PowerUp'),snd(g,'/Game/LOCKDOWN/Audio/Doors/SW_Lever_Pull.SW_Lever_Pull',0.8)])
    go(g,ok,[snd(g,'/Game/LOCKDOWN/Audio/UI/SW_Sys_PowerOff.SW_Sys_PowerOff'),snd(g,'/Game/LOCKDOWN/Audio/Doors/SW_Lever_Pull.SW_Lever_Pull',0.8)],'else')
    layout(g,e);save(b)
    eventgraph(b,'breaker');print('LK breaker done')
# ================= BP_RadioHandset
def handset():
    b=newbp('BP_RadioHandset');c=Ctx(b)
    k=c.comp(u.StaticMeshComponent,'Body');k.set_editor_property('static_mesh',u.load_asset('/Game/LOCKDOWN/Environment/Props/Walkie/sci-fi_walkie-talkie/StaticMeshes/sci-fi_walkie-talkie'))
    k.set_editor_property('relative_scale3d',V(0.35,0.35,0.35));k.set_editor_property('relative_location',V(6,0,0));k.set_collision_profile_name('NoCollision')
    hit=c.comp(u.BoxComponent,'Hit');hit.set_editor_property('box_extent',V(12,9,19));hit.set_editor_property('relative_location',V(0,0,18));hit.set_collision_profile_name('BlockAll')
    txtcomp(c,'Label',V(0,-10,44),u.Rotator(0,0,-90),4.0,u.Color(235,235,235,255))
    lt=c.comp(u.PointLightComponent,'Led');lt.set_editor_property('relative_location',V(0,-12,30));lt.set_editor_property('intensity',120.0);lt.set_editor_property('attenuation_radius',140.0);lt.set_editor_property('cast_shadows',False);lt.set_editor_property('light_color',u.Color(255,160,30,255))
    basics(b);g=graph(b)
    assert g.add_member_variable('GroupId',Bt('string'),'G1');B.set_blueprint_variable_instance_editable(b,'GroupId',True)
    assert g.add_member_variable('Destination',Bt('string'),'B4');B.set_blueprint_variable_instance_editable(b,'Destination',True)
    f=func(b,'GetStatus');RET=f.add_graph_output_parameter('Status',Bt('int'))
    for nm in ('Refresh','Interact','AfterOrder'):func(b,nm)
    save(b)
    g=graph(b,'GetStatus');e=entry(g)
    def st_of(var):
        br=paste(g,'BreakStruct','StructType="/Game/Data/S_Group.S_Group"');put(br,'S_Group',sv(g,var))
        pin=next(str(p.get_pin_name()) for p in br.list_output_pins() if str(p.get_pin_name()).startswith('Status'))
        return calc(g,'Conv_ByteToInt',InByte=src(br,pin))
    sel=calc(g,'SelectInt',A=st_of('Group'),B=st_of('SecondGroup'),bPickA=strcall(g,'EqualEqual_StrStr',A=gval(g,'GroupId'),B='G1'))
    put(RET,'Status',sel);seq(e,RET);layout(g,e)
    g=graph(b,'Refresh');clean(g);e=entry(g)
    S=sc(b,g,'GetStatus');put(S,'self',src(paste(g,'Self',''),'self'));seq(e,S);st=src(S,'Status')
    eq=lambda v:calc(g,'EqualEqual_IntInt',A=st,B=str(v))
    w=calc(g,'SelectString',A='ÉVACUÉ',B=calc(g,'SelectString',A='PERDU',B=calc(g,'SelectString',A='EN ROUTE',B='E : GUIDER VERS B4',bPickA=eq(1)),bPickA=eq(2)),bPickA=eq(3))
    txt=strcall(g,'Concat_StrStr',A=strcall(g,'Concat_StrStr',A='RADIO ',B=gval(g,'GroupId')),B=strcall(g,'Concat_StrStr',A=' · ',B=w))
    s1=settext(g,'Label',txt);seq(S,s1)
    b0=branch(g,eq(0));seq(s1,b0)
    go(g,b0,[lightcolor(g,'Led',('1.0','0.6','0.1'))])
    b1=branch(g,eq(1));seq(b0,b1,'else');go(g,b1,[lightcolor(g,'Led',('0.2','1.0','0.35'))])
    b2=branch(g,eq(2));seq(b1,b2,'else');go(g,b2,[lightcolor(g,'Led',('1.0','0.1','0.08'))])
    go(g,b2,[lightcolor(g,'Led',('0.3','0.6','1.0'))],'else')
    layout(g,e)
    g=graph(b,'Interact');clean(g);e=entry(g)
    rq=call(g,yfunc(gm,'RequestMove'));put(rq,'self',gval(g,'Rules'));put(rq,'GroupId',gval(g,'GroupId'));put(rq,'Destination',gval(g,'Destination'))
    go(g,e,[rq,snd(g,'/Game/LOCKDOWN/Audio/UI/SW_Radio_Static.SW_Radio_Static',1.0,0.6),timer(g,'AfterOrder',0.4)]);layout(g,e)
    g=graph(b,'AfterOrder');clean(g);e=entry(g)
    S=sc(b,g,'GetStatus');put(S,'self',src(paste(g,'Self',''),'self'));seq(e,S)
    br=branch(g,calc(g,'EqualEqual_IntInt',A=src(S,'Status'),B='0'));seq(S,br)
    go(g,br,[snd(g,'/Game/LOCKDOWN/Audio/UI/SW_UI_Denied.SW_UI_Denied')]);layout(g,e)
    save(b);eventgraph(b,'handset');print('LK handset done')
if WHICH in('both','breaker'):breaker()
if WHICH in('both','handset'):handset()
u.SystemLibrary.quit_editor()
