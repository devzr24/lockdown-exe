import unreal as u
V=u.Vector
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
acts={a.get_actor_label():a for a in ea.get_all_level_actors()}
# platines du sas : hors de la baie (X 2790-3210), meme hauteur de lecture
for lab,z in (('Panneau_Sas_Payer',205),('Panneau_Sas_Manuel',100)):
    a=acts[lab];a.set_actor_location(V(2730,1130,z),False,False)
    for t in a.get_components_by_class(u.TextRenderComponent):print('LK',lab,t.get_name(),t.get_editor_property('relative_location'),t.get_editor_property('world_size'))
# ordres de groupe : le texte (yaw relatif -90) doit faire face au joueur
for lab,yaw in (('Ordre_G1_B3',-90),('Ordre_G2_B5',56)):
    a=acts[lab];a.set_actor_rotation(u.Rotator(0,0,yaw),False)
    for t in a.get_components_by_class(u.TextRenderComponent):t.set_editor_property('world_size',8.0);t.set_editor_property('relative_location',V(0,-14,-20))
    print('LK',lab,a.get_actor_rotation())
ls.save_current_level();print('LK step10b OK');u.SystemLibrary.quit_editor()
