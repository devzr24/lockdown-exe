import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label()=='TmpCap':ea.destroy_actor(a)
print('LK left',[a.get_actor_label() for a in ea.get_all_level_actors() if 'Cap' in a.get_actor_label() or a.get_actor_label()=='Exposition'],ls.save_current_level());u.SystemLibrary.quit_editor()
