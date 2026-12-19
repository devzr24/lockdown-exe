import unreal as u
level=u.get_editor_subsystem(u.LevelEditorSubsystem);eas=u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
for a in eas.get_all_level_actors():
    n=a.get_actor_label()
    if n.startswith('Guide_') and abs(a.get_actor_rotation().pitch-90)<1:
        r=a.get_actor_rotation();a.set_actor_rotation(u.Rotator(roll=r.roll,pitch=-90,yaw=r.yaw),False);print('LK flip',n,r.yaw)
assert level.save_current_level();print('LK n_guide5 done')
u.SystemLibrary.quit_editor()
