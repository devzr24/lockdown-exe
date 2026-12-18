import unreal as u
S=u.get_editor_subsystem(u.EditorActorSubsystem)
for a in S.get_all_level_actors():
    l=a.get_actor_label()
    if l=='Choix_B6':
        p=a.get_actor_location();a.set_actor_location(u.Vector(p.x,980,p.z),False,False);print('LK b6',a.get_actor_location())
    if l in('Choix_B6','Choix_Serveur'):
        for c in a.get_components_by_class(u.TextRenderComponent):c.set_editor_property('world_size',9.0)
u.EditorLoadingAndSavingUtils.save_dirty_packages(True,True)
u.SystemLibrary.quit_editor()
