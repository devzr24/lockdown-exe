import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
p='/Game/Blueprints/BP_ControlDesk'
if A.does_asset_exist(p):A.delete_asset(p)
f=u.BlueprintFactory();f.set_editor_property('parent_class',u.Actor)
b=u.AssetToolsHelpers.get_asset_tools().create_asset('BP_ControlDesk','/Game/Blueprints',u.Blueprint,f)
def comp(cls,name):
    hs=ss_.k2_gather_subobject_data_for_blueprint(b)
    h,fail=ss_.add_new_subobject(u.AddNewSubobjectParams(parent_handle=hs[0],new_class=cls,blueprint_context=b));assert not str(fail),fail
    ss_.rename_subobject(h,name);return u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
V=u.Vector
n=0
for pth in sorted(u.EditorAssetLibrary.list_assets('/Game/LOCKDOWN/Environment/Props/Office',True,False)):
    m=u.load_asset(pth)
    if not isinstance(m,u.StaticMesh):continue
    nm=m.get_name()
    if any(k in nm for k in ('Folder','Phone','Tube','zier')):continue
    c=comp(u.StaticMeshComponent,'P%02d'%n);n+=1
    c.set_editor_property('static_mesh',m);c.set_collision_profile_name('NoCollision')
crt=comp(u.StaticMeshComponent,'Crt')
crt.set_editor_property('static_mesh',u.load_asset('/Game/LOCKDOWN/Environment/Props/Crt/crt_monitor/StaticMeshes/crt_monitor'))
s=0.0022;crt.set_editor_property('relative_scale3d',V(s,s,s));crt.set_editor_property('relative_rotation',u.Rotator(0,0,90));crt.set_editor_property('relative_location',V(60,20.8,132.6));crt.set_collision_profile_name('NoCollision')
bx=comp(u.BoxComponent,'Block');bx.set_editor_property('box_extent',V(88,48,52));bx.set_editor_property('relative_location',V(0,0,52));bx.set_collision_profile_name('BlockAll')
gl=comp(u.PointLightComponent,'CrtGlow');gl.set_editor_property('relative_location',V(60,-8,125));gl.set_editor_property('light_color',u.Color(80,255,120,255));gl.set_editor_property('intensity',800.0);gl.set_editor_property('attenuation_radius',260.0);gl.set_editor_property('cast_shadows',False)
print('LK parts',n)
assert B.compile_blueprint(b);assert A.save_loaded_asset(b,False);print('LK desk done')
u.SystemLibrary.quit_editor()
