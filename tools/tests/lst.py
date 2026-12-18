import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    l=a.get_actor_location();print('LK',a.get_actor_label(),a.get_class().get_name(),round(l.x),round(l.y),round(l.z),round(a.get_actor_scale3d().x,2),round(a.get_actor_scale3d().y,2),round(a.get_actor_scale3d().z,2))
u.SystemLibrary.quit_editor()
