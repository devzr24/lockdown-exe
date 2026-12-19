import unreal as u
l=u.get_editor_subsystem(u.LevelEditorSubsystem);assert l.load_level('/Game/Maps/L_Night1_3D')
for a in u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors():
    c=a.get_class().get_name()
    if any(k in c for k in ('BP_','PlayerStart')) :
        loc=a.get_actor_location();r=a.get_actor_rotation()
        extra=''
        for p in ('DoorName','ZoneId','GroupId','Choice'):
            try: extra+=' %s=%s'%(p,a.get_editor_property(p))
            except Exception: pass
        print('LK',c,a.get_actor_label(),int(loc.x),int(loc.y),int(loc.z),'yaw',int(r.yaw),extra)
u.SystemLibrary.quit_editor()
