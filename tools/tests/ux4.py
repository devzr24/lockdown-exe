import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label()=='AideMurale':
        r=a.get_actor_rotation();print('LK before',round(r.pitch),round(r.yaw),round(r.roll))
        a.set_actor_rotation(u.Rotator(roll=0.0,pitch=0.0,yaw=90.0),False)
        r=a.get_actor_rotation();print('LK after',round(r.pitch),round(r.yaw),round(r.roll))
        c=a.get_component_by_class(u.TextRenderComponent);print('LK align',c.get_editor_property('horizontal_alignment'),c.get_world_rotation())
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
