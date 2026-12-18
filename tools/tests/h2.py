import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label()=='Levier_B1-B2':
        for c in a.get_components_by_class(u.PrimitiveComponent):print('LK c',c.get_name(),c.get_collision_enabled(),c.get_collision_response_to_channel(u.CollisionChannel.ECC_VISIBILITY),c.get_world_location())
u.SystemLibrary.quit_editor()
