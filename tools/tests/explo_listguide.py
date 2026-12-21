import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    l=a.get_actor_label()
    if l.startswith('Guide') or 'Plaque' in l or 'Menu' in l or 'Mural' in l:
        txt=[str(t.get_editor_property('text')) for t in a.get_components_by_class(u.TextRenderComponent)]
        print('LK',l,a.get_class().get_name(),a.get_actor_location(),txt[:2])
u.SystemLibrary.quit_editor()
