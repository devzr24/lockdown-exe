import unreal as u
ss_=u.get_engine_subsystem(u.SubobjectDataSubsystem)
b=u.load_asset('/Game/Blueprints/BP_DoorLever')
hs=ss_.k2_gather_subobject_data_for_blueprint(b)
names=[str(u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h)).get_name()) for h in hs]
print('LK comps',names)
if not any('Hit' in n for n in names):
    h,fail=ss_.add_new_subobject(u.AddNewSubobjectParams(parent_handle=hs[0],new_class=u.BoxComponent,blueprint_context=b));assert not str(fail),fail
    ss_.rename_subobject(h,'HitBox')
    bx=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
    bx.set_editor_property('box_extent',u.Vector(35,35,75));bx.set_editor_property('relative_location',u.Vector(0,0,75))
    bx.set_collision_enabled(u.CollisionEnabled.QUERY_ONLY)
    bx.set_collision_response_to_all_channels(u.CollisionResponseType.ECR_IGNORE)
    bx.set_collision_response_to_channel(u.CollisionChannel.ECC_VISIBILITY,u.CollisionResponseType.ECR_BLOCK)
    bx.set_hidden_in_game(True)
u.BlueprintEditorLibrary.compile_blueprint(b);u.EditorAssetLibrary.save_loaded_asset(b)
hs=ss_.k2_gather_subobject_data_for_blueprint(b);print('LK after',[str(u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h)).get_name()) for h in hs])
# portes plus lentes
d=u.load_asset('/Game/Blueprints/BP_Door');cdo=u.get_default_object(d.generated_class());cdo.set_editor_property('Speed',130.0);u.EditorAssetLibrary.save_loaded_asset(d)
print('LK done')
u.SystemLibrary.quit_editor()
