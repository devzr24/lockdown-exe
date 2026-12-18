import unreal as u
u.EditorLevelLibrary.load_level('/Game/Maps/L_Night1_3D')
S=u.get_editor_subsystem(u.EditorActorSubsystem)
act=[a for a in S.get_all_level_actors() if a.get_actor_label()=='Choix_Serveur'][0]
b=[c for c in act.get_components_by_class(u.StaticMeshComponent) if c.get_name()=='Body'][0]
b.set_editor_property('hidden_in_game',False);b.set_editor_property('visible',True)
b.set_editor_property('render_in_main_pass',False);b.set_editor_property('render_in_depth_pass',False);b.set_editor_property('cast_shadow',False)
print('LK body',b.get_editor_property('render_in_main_pass'),b.get_editor_property('visible'))
u.EditorLoadingAndSavingUtils.save_dirty_packages(True,True)
u.SystemLibrary.quit_editor()
