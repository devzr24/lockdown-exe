import unreal as u
level=u.get_editor_subsystem(u.LevelEditorSubsystem);level.load_level('/Game/Maps/L_Night1_3D')
ea=u.get_editor_subsystem(u.EditorActorSubsystem)
for a in ea.get_all_level_actors():
    c=a.get_class().get_name()
    if any(k in c for k in ('BP_Door','BP_ZoneVolume','PlayerStart','BP_WallScreen','PostProcess','Light')) and 'Lever' not in c:
        l=a.get_actor_location();extra=''
        try:extra=str(a.get_editor_property('DoorId'))
        except Exception:pass
        try:extra=str(a.get_editor_property('ZoneId'))
        except Exception:pass
        print('LK',c,a.get_actor_label(),round(l.x),round(l.y),round(l.z),round(a.get_actor_rotation().yaw),extra)
u.SystemLibrary.quit_editor()
