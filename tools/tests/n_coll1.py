import unreal as u
level=u.get_editor_subsystem(u.LevelEditorSubsystem);eas=u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
for a in eas.get_all_level_actors():
    n=a.get_actor_label()
    if n=='Deco_Chariot_B4':
        c=a.get_components_by_class(u.StaticMeshComponent)[0]
        print('LK chariot avant',c.get_collision_enabled(),c.get_collision_profile_name())
        c.set_collision_enabled(u.CollisionEnabled.NO_COLLISION);c.set_collision_profile_name('NoCollision')
        print('LK chariot apres',c.get_collision_enabled(),c.get_collision_profile_name())
    if n.startswith('SigLum_'):
        for c in a.get_components_by_class(u.LightComponent):print('LK lum',n,type(c).__name__,c.get_editor_property('mobility'))
        for c in a.get_components_by_class(u.StaticMeshComponent):print('LK mesh',n,c.get_editor_property('mobility'),c.get_collision_enabled())
assert level.save_current_level();print('LK n_coll1 done')
u.SystemLibrary.quit_editor()
