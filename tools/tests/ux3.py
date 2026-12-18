import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label()=='Joueur' or isinstance(a,u.PlayerStart):a.set_actor_location(u.Vector(600,520,92),False,False)
    if a.get_actor_label()=='AideMurale':
        a.set_actor_location(u.Vector(962,12,260),False,False);a.get_component_by_class(u.TextRenderComponent).set_editor_property('world_size',8.5);a.get_component_by_class(u.TextRenderComponent).set_editor_property('text_render_color',u.Color(25,25,25,255))
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
