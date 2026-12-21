import unreal as u
V=u.Vector
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
acts={a.get_actor_label():a for a in ea.get_all_level_actors()}
for lab,z in (('Panneau_Sas_Payer',205),('Panneau_Sas_Manuel',100)):
    a=acts[lab];l=a.get_actor_location();a.set_actor_location(V(l.x,l.y,z),False,False);print('LK',lab,a.get_actor_location())
c=acts['Compteur_B4'];c.set_actor_rotation(u.Rotator(0,0,-90),False);print('LK compteur',c.get_actor_rotation())
ls.save_current_level();print('LK step4d OK')
u.SystemLibrary.quit_editor()
