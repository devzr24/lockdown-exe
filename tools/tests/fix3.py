import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label().startswith('Lumiere_'):
        c=a.get_component_by_class(u.PointLightComponent);c.set_editor_property('cast_shadows',False);c.set_editor_property('intensity',400.0)
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
