import unreal as u
level=u.get_editor_subsystem(u.LevelEditorSubsystem);eas=u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
for a in eas.get_all_level_actors():
    if a.get_actor_label().startswith('Guide_'):eas.destroy_actor(a);print('LK removed',a.get_actor_label())
assert level.save_current_level();print('LK n_guide4a done')
u.SystemLibrary.quit_editor()
