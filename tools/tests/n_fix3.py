import unreal as u
l=u.get_editor_subsystem(u.LevelEditorSubsystem);assert l.load_level('/Game/Maps/L_Night1_3D')
sub=u.get_editor_subsystem(u.EditorActorSubsystem)
for a in sub.get_all_level_actors():
    lab=a.get_actor_label()
    if lab=='Disjoncteur':
        print('LK delete',lab);sub.destroy_actor(a)
    elif lab in ('Radio_G1','Radio_G2'):
        t=[c for c in a.get_components_by_class(u.TextRenderComponent) if c.get_name()=='Label'][0]
        print('LK before',lab,t.relative_location.x,t.relative_location.y,t.relative_location.z)
        t.set_editor_property('relative_location',u.Vector(0,-45,95));t.set_editor_property('world_size',7.0)
        print('LK after',lab,t.relative_location.z)
l.save_current_level();print('LK saved');u.SystemLibrary.quit_editor()
