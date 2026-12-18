import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
b=u.load_asset('/Game/Blueprints/BP_ZoneLight')
for h in ss_.k2_gather_subobject_data_for_blueprint(b):
    o=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
    if isinstance(o,u.PointLightComponent):
        o.set_editor_property('intensity_units',u.LightUnits.CANDELAS);o.set_editor_property('intensity',250.0);o.set_editor_property('attenuation_radius',1400.0);o.set_editor_property('cast_shadows',False);print('LK fixed',o.get_name())
save(b)
for nm,comp,size in (('BP_Breaker','Label',10.0),('BP_RadioHandset','Label',6.0)):
    bb=u.load_asset('/Game/Blueprints/'+nm)
    for h in ss_.k2_gather_subobject_data_for_blueprint(bb):
        o=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
        if isinstance(o,u.TextRenderComponent):o.set_editor_property('world_size',size);print('LK text',nm)
    save(bb)
u.SystemLibrary.quit_editor()
