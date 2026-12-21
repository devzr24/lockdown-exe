import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label() in ('Panneau_Sas_Payer','Panneau_Sas_Manuel'):
        l=a.get_actor_location();a.set_actor_location(u.Vector(l.x,1130,l.z),False,False);print('LK panneau',a.get_actor_label(),a.get_actor_location())
ls.save_current_level();print('LK step3d OK')
u.SystemLibrary.quit_editor()
