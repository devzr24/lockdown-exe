import unreal as u
u.EditorLevelLibrary.load_level('/Game/Maps/L_Night1_3D')
S=u.get_editor_subsystem(u.EditorActorSubsystem)
for a in S.get_all_level_actors():
    if a.get_actor_label().startswith('Rack_'):
        c=a.static_mesh_component;print('LK',a.get_actor_label(),c.get_collision_enabled(),c.get_collision_profile_name(),a.get_attach_parent_actor().get_actor_label() if a.get_attach_parent_actor() else None)
u.SystemLibrary.quit_editor()
