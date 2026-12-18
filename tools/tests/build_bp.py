import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
ss=u.get_engine_subsystem(u.SubobjectDataSubsystem)
Bt=B.get_basic_type_by_name
def mk(name,parent):
    p='/Game/Blueprints/'+name
    if A.does_asset_exist(p):A.delete_asset(p)
    f=u.BlueprintFactory();f.set_editor_property('parent_class',parent)
    return u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/Blueprints',u.Blueprint,f)
def comp(b,cls,name,parent=None):
    hs=ss.k2_gather_subobject_data_for_blueprint(b)
    if parent is None:parent=hs[0]
    h,fail=ss.add_new_subobject(u.AddNewSubobjectParams(parent_handle=parent,new_class=cls,blueprint_context=b))
    assert not str(fail),fail
    ss.rename_subobject(h,name)
    d=ss.k2_find_subobject_data_from_handle(h)
    return h,u.SubobjectDataBlueprintFunctionLibrary.get_object(d)
def handle_of(b,cls):
    for h in ss.k2_gather_subobject_data_for_blueprint(b):
        o=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss.k2_find_subobject_data_from_handle(h))
        if isinstance(o,cls):return h
def cdo(b):return u.get_default_object(b.generated_class())
def inst_edit(b,n):
    try:B.set_blueprint_variable_instance_editable(b,n,True)
    except Exception as e:print('LK instedit fail',n,e)
GMC=assetpath(gm)
def gmcall(g,fn):
    r=getter(g,gm);c=call(g,yfunc(gm,fn));wire(r,'ReturnValue',c,'self');return r,c
# ---------- BP_ZoneVolume
zv=mk('BP_ZoneVolume',u.Actor)
h,box=comp(zv,u.BoxComponent,'Zone')
graph(zv).add_member_variable('ZoneId',Bt('int'),'1');graph(zv).add_member_variable('IsConsoleZone',Bt('bool'),'false')
inst_edit(zv,'ZoneId');inst_edit(zv,'IsConsoleZone')
assert B.add_event_dispatcher(zv,'OnPlayerEnter')
try:
    d=B.find_graph(zv,'OnPlayerEnter');d.add_graph_input_parameter('ZoneId',Bt('int'),'1');print('LK zv dispatcher param ok')
except Exception as e:print('LK zv dispatcher param FAIL',e)
save(zv)
# ---------- BP_FPPawn
fp=mk('BP_FPPawn',u.Character)
cap=handle_of(fp,u.CapsuleComponent)
hc,cam=comp(fp,u.CameraComponent,'Camera',cap)
hi,wic=comp(fp,u.WidgetInteractionComponent,'ScreenPointer',hc)
save(fp)
d=cdo(fp)
for n,o in (('Camera',None),):pass
camo=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss.k2_find_subobject_data_from_handle(hc))
camo.set_editor_property('relative_location',u.Vector(0,0,64));camo.set_editor_property('use_pawn_control_rotation',True)
wo=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss.k2_find_subobject_data_from_handle(hi))
wo.set_editor_property('interaction_source',u.WidgetInteractionSource.CENTER_SCREEN);wo.set_editor_property('interaction_distance',1500.0)
cm=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss.k2_find_subobject_data_from_handle(handle_of(fp,u.CharacterMovementComponent)))
cm.set_editor_property('max_walk_speed',400.0)
g=graph(fp)
def axis(name,fn,scale_src=None):
    ev=paste(g,'InputAxisEvent','InputAxisName="%s"'%name)
    if fn=='move':
        v=call(g,'/Script/Engine.Actor:'+scale_src)
        m=call(g,'/Script/Engine.Pawn:AddMovementInput');wire(v,'ReturnValue',m,'WorldDirection');wire(ev,'AxisValue',m,'ScaleValue');seq(ev,m)
    else:
        m=call(g,'/Script/Engine.Pawn:'+fn);wire(ev,'AxisValue',m,'Val');seq(ev,m)
axis('MoveForward','move','GetActorForwardVector');axis('MoveRight','move','GetActorRightVector')
axis('Turn','AddControllerYawInput');axis('LookUp','AddControllerPitchInput')
# interaction : touche E / clic gauche -> pression du pointeur sur l'ecran
ia=paste(g,'InputAction','InputActionName="Interact"')
for pin,fn in (('Pressed','PressPointerKey'),('Released','ReleasePointerKey')):
    n=call(g,'/Script/UMG.WidgetInteractionComponent:'+fn)
    gv=getv(g,'ScreenPointer');wire(gv,'ScreenPointer',n,'self');val(n,'Key','(KeyName="LeftMouseButton")')
    link(out(ia,pin),inp(n,'execute'))
# zone : overlap avec un BP_ZoneVolume -> GM.SetPlayerZone
ov=B.add_event_override(fp,'ReceiveActorBeginOverlap',(0,0))
cast=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%zv.generated_class().get_path_name().replace('"',''))
print('LK cast pins',pins(cast))
wire(ov,'OtherActor',cast,'Object');seq(ov,cast)
r,c=gmcall(g,'SetPlayerZone')
asz=[p for p in cast.list_output_pins() if str(p.get_pin_name()).startswith('As')][0]
zi=getv(g,'ZoneId',zv);link(asz,inp(zi,'self'));wire(zi,'ZoneId',c,'ZoneId')
ic=getv(g,'IsConsoleZone',zv);link(asz,inp(ic,'self'));wire(ic,'IsConsoleZone',c,'AtConsole')
seq(cast,r);seq(r,c)
save(fp)
# ---------- BP_ZoneVolume : diffusion a l'entree du pawn
g=graph(zv);ov=B.add_event_override(zv,'ReceiveActorBeginOverlap',(0,0))
cast=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%fp.generated_class().get_path_name())
wire(ov,'OtherActor',cast,'Object');seq(ov,cast)
call_d=paste(g,'CallDelegate','DelegateReference=(MemberName="OnPlayerEnter",bSelfContext=True)');print('LK zv delegate pins',pins(call_d))
seq(cast,call_d)
try:
    zz=getv(g,'ZoneId',zv);wire(zz,'ZoneId',call_d,'ZoneId')
except Exception as e:print('LK zv delegate wire',e)
save(zv)
# ---------- BP_WallScreen
ws=mk('BP_WallScreen',u.Actor)
h,wc=comp(ws,u.WidgetComponent,'Screen')
save(ws)
wco=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss.k2_find_subobject_data_from_handle(h))
wco.set_editor_property('widget_class',u.load_class(None,'/Game/UI/WBP_Main.WBP_Main_C'))
wco.set_editor_property('draw_size',u.IntPoint(1920,1080));wco.set_editor_property('widget_space',u.WidgetSpace.WORLD)
wco.set_editor_property('geometry_mode',u.WidgetGeometryMode.PLANE) if hasattr(u,'WidgetGeometryMode') else None
wco.set_editor_property('relative_scale3d',u.Vector(1,0.3125,0.3125))
save(ws)
A.save_loaded_asset(zv,False);A.save_loaded_asset(fp,False);A.save_loaded_asset(ws,False)
print('LK done')
u.SystemLibrary.quit_editor()
