import unreal as u
V=u.Vector
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
acts={a.get_actor_label():a for a in ea.get_all_level_actors()}
for lab,z in (('Panneau_Sas_Payer',175),('Panneau_Sas_Manuel',120)):
    a=acts[lab];a.set_actor_location(V(2770,1130,z),False,False)
    for c in a.get_components_by_class(u.StaticMeshComponent):c.set_editor_property('relative_scale3d',V(0.16,0.16,0.16))
    t=a.get_components_by_class(u.TextRenderComponent)[0]
    t.set_editor_property('relative_location',V(0,-14,-27));t.set_editor_property('world_size',5.5);t.set_editor_property('text_render_color',u.Color(255,255,200,255))
    print('LK panneau',lab)
for lab,a in acts.items():
    if lab.startswith('Batterie'):
        t=a.get_components_by_class(u.TextRenderComponent)[0]
        t.set_editor_property('world_size',9.0);t.set_editor_property('text_render_color',u.Color(255,255,200,255));t.set_editor_property('relative_location',V(0,-18,75));print('LK batterie',lab)
for lab in ('Levier_B2-B3','Levier_B2-B3_cote_B3'):
    a=acts[lab]
    for t in a.get_components_by_class(u.TextRenderComponent):print('LK',lab,t.get_name(),t.get_editor_property('relative_location'),t.get_editor_property('relative_rotation'),t.get_editor_property('world_size'))
ls.save_current_level();print('LK step4a OK')
u.SystemLibrary.quit_editor()
