import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if isinstance(a,u.PlayerStart) or a.get_actor_label()=='Joueur':
        a.set_actor_rotation(u.Rotator(0,0,-90),False);r=a.get_actor_rotation();print('LK rot',a.get_actor_label(),round(r.pitch),round(r.yaw),round(r.roll))
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
