import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label()=='AideMurale':
        c=a.get_component_by_class(u.TextRenderComponent)
        c.set_text('ZQSD / flèches : marcher\nSouris : viser (point rouge)\nClic gauche ou E : cliquer\nTab : écrire dans le terminal\n(Tab de nouveau : revenir à la marche)')
        print('LK ok')
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
