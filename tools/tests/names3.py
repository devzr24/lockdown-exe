import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label().startswith('Nom_B'):
        a.set_actor_rotation(u.Rotator(roll=0.0,pitch=-90.0,yaw=90.0),False)
        l=a.get_actor_location();a.set_actor_location(u.Vector(l.x,l.y,388),False,False)
        c=a.get_component_by_class(u.TextRenderComponent);c.set_editor_property('world_size',55.0);c.set_editor_property('text_render_color',u.Color(0,0,0,255))
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
