import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
b=u.load_asset('/Game/Blueprints/BP_DoorLever')
ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
for h in ss_.k2_gather_subobject_data_for_blueprint(b):
    o=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
    if isinstance(o,u.StaticMeshComponent):
        o.set_collision_profile_name('NoCollision' if o.get_name()=='Lamp' else 'BlockAll')
    if o.get_name().startswith('Pivot'):o.set_editor_property('relative_rotation',u.Rotator(0,-40,0))
    if isinstance(o,u.TextRenderComponent):o.set_collision_profile_name('NoCollision')
save(b);print('LK done')
u.SystemLibrary.quit_editor()
