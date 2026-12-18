import unreal as u
u.EditorLevelLibrary.load_level('/Game/Maps/L_Night1_3D')
S=u.get_editor_subsystem(u.EditorActorSubsystem)
for a in S.get_all_level_actors():
    if a.get_actor_label().startswith('Rack_'):
        c=a.static_mesh_component;c.set_collision_profile_name('NoCollision');c.set_editor_property('can_character_step_up_on',u.CanBeCharacterBase.ECB_NO)
        print('LK',a.get_actor_label(),c.get_collision_enabled(),c.get_collision_profile_name())
u.EditorLoadingAndSavingUtils.save_dirty_packages(True,True)
u.SystemLibrary.quit_editor()
