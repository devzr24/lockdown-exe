import unreal as u
ss=u.get_engine_subsystem(u.SubobjectDataSubsystem)
b=u.load_asset('/Game/Blueprints/BP_WallScreen')
for h in ss.k2_gather_subobject_data_for_blueprint(b):
    o=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss.k2_find_subobject_data_from_handle(h))
    print('LK comp',o.get_class().get_name(),o.get_name())
    if isinstance(o,u.WidgetComponent):
        o.set_editor_property('relative_scale3d',u.Vector(1,1,1));o.set_editor_property('draw_size',u.IntPoint(640,360))
u.BlueprintEditorLibrary.compile_blueprint(b);print('LK',u.EditorAssetLibrary.save_loaded_asset(b,False));u.SystemLibrary.quit_editor()
