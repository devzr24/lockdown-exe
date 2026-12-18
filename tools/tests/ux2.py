import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label()=='AideMurale':
        a.set_actor_location(u.Vector(40,12,230),False,False)
        c=a.get_component_by_class(u.TextRenderComponent);c.set_editor_property('world_size',9.0)
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
