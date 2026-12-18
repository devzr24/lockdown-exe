import unreal as u
ss=u.get_engine_subsystem(u.SubobjectDataSubsystem)
b=u.load_asset('/Game/Blueprints/BP_WallScreen')
for h in ss.k2_gather_subobject_data_for_blueprint(b):
    o=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss.k2_find_subobject_data_from_handle(h))
    if isinstance(o,u.WidgetComponent):
        o.set_editor_property('relative_scale3d',u.Vector(1,0.3125,0.3125));o.set_editor_property('draw_size',u.IntPoint(1920,1080))
u.BlueprintEditorLibrary.compile_blueprint(b);print('LK bp',u.EditorAssetLibrary.save_loaded_asset(b,False))
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
m=u.load_asset('/Game/LOCKDOWN/Materials/M_Gray')
for a in ea.get_all_level_actors():
    if a.get_actor_label().startswith('Lumiere_'):
        c=a.get_component_by_class(u.PointLightComponent);c.set_editor_property('intensity',600.0)
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
