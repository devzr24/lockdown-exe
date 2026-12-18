import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label()=='EcranMural':
        c=a.get_component_by_class(u.WidgetComponent);c.set_editor_property('widget_class',u.load_class(None,'/Game/UI/WBP_Main3D.WBP_Main3D_C'));print('LK swapped',c.get_editor_property('widget_class'))
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
