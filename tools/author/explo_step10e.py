import unreal as u
V=u.Vector
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label() in ('Panneau_Sas_Payer','Panneau_Sas_Manuel'):
        for t in a.get_components_by_class(u.TextRenderComponent):
            if t.get_name().startswith('Label'):t.set_editor_property('relative_location',V(0,-14,6))
            t.set_editor_property('text_render_color',u.Color(255,255,200,255) if t.get_name().startswith('Label') else u.Color(235,235,235,255))
        for m in a.get_components_by_class(u.StaticMeshComponent):print('LK',a.get_actor_label(),m.get_name(),m.get_editor_property('relative_scale3d'),m.get_editor_property('relative_location'))
ls.save_current_level();print('LK step10e OK');u.SystemLibrary.quit_editor()
