import unreal as u
l=u.get_editor_subsystem(u.LevelEditorSubsystem);assert l.load_level('/Game/Maps/L_Night1_3D')
for a in u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors():
    n=a.get_class().get_name()
    if any(k in n for k in ('BP_','PlayerStart','FPPawn','Pawn')):
        p=a.get_actor_location();r=a.get_actor_rotation();print('LK',a.get_actor_label(),n,round(p.x),round(p.y),round(p.z),'yaw',round(r.yaw))
u.SystemLibrary.quit_editor()
