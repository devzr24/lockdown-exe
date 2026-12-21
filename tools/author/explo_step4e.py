import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label()=='Compteur_B4':
        t=a.get_components_by_class(u.TextRenderComponent)[0];t.set_editor_property('world_size',13.0);t.set_editor_property('text_render_color',u.Color(215,255,220,255));print('LK compteur grossi')
ls.save_current_level();print('LK step4e OK');u.SystemLibrary.quit_editor()
