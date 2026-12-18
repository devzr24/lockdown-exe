import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
b=u.load_asset('/Game/Blueprints/BP_DoorLever');ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
ml=u.MaterialEditingLibrary
p='/Game/LOCKDOWN/Materials/M_LeverYellow'
if not A.does_asset_exist(p):
    m=u.AssetToolsHelpers.get_asset_tools().create_asset('M_LeverYellow','/Game/LOCKDOWN/Materials',u.Material,u.MaterialFactoryNew())
    c=ml.create_material_expression(m,u.MaterialExpressionConstant3Vector,-300,0);c.set_editor_property('constant',u.LinearColor(0.9,0.65,0.05,1))
    ml.connect_material_property(c,'',u.MaterialProperty.MP_BASE_COLOR);ml.recompile_material(m);A.save_loaded_asset(m,False)
yel=u.load_asset(p);V=u.Vector
hs=ss_.k2_gather_subobject_data_for_blueprint(b);piv=None
for h in hs:
    o=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
    if o.get_name().startswith('Pivot'):piv=h
    if o.get_name().startswith('LeverMesh'):
        o.set_editor_property('static_mesh',u.load_asset('/Engine/BasicShapes/Cylinder.Cylinder'));o.set_material(0,yel)
        o.set_editor_property('relative_scale3d',V(0.05,0.05,0.5));o.set_editor_property('relative_location',V(0,0,25))
h,fail=ss_.add_new_subobject(u.AddNewSubobjectParams(parent_handle=piv,new_class=u.StaticMeshComponent,blueprint_context=b));assert not str(fail)
ss_.rename_subobject(h,'Knob');k=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
k.set_editor_property('static_mesh',u.load_asset('/Engine/BasicShapes/Sphere.Sphere'));k.set_material(0,yel);k.set_editor_property('relative_scale3d',V(0.12,0.12,0.12));k.set_editor_property('relative_location',V(0,0,52));k.set_collision_profile_name('BlockAll')
save(b);print('LK lever4 done')
u.SystemLibrary.quit_editor()
