import unreal as u
A=u.EditorAssetLibrary
pass
pass
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
a=ea.spawn_actor_from_class(u.SceneCapture2D,u.Vector(0,0,200));a.set_actor_label('TmpCap')
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
