import unreal as u
S=u.get_editor_subsystem(u.EditorActorSubsystem);A=u.EditorAssetLibrary
u.EditorLevelLibrary.load_level('/Game/Maps/L_Night1_3D') if hasattr(u,'EditorLevelLibrary') else None
act=[a for a in S.get_all_level_actors() if a.get_actor_label()=='Choix_Serveur'][0]
print('LK actor',act.get_actor_location(),act.get_actor_rotation())
for a in list(S.get_all_level_actors()):
    if a.get_actor_label().startswith('Rack_'):S.destroy_actor(a)
body=[c for c in act.get_components_by_class(u.StaticMeshComponent) if c.get_name()=='Body'][0]
print('LK body',body.get_editor_property('relative_location'))
body.set_editor_property('visible',False);body.set_editor_property('hidden_in_game',True)
n=0
for p in sorted(A.list_assets('/Game/LOCKDOWN/Environment/Props/ServerRack',True,False)):
    m=u.load_asset(p)
    if not isinstance(m,u.StaticMesh):continue
    sa=S.spawn_actor_from_class(u.StaticMeshActor,u.Vector(0,0,0));sa.set_actor_label('Rack_%d'%n);n+=1
    c=sa.static_mesh_component;c.set_mobility(u.ComponentMobility.MOVABLE);c.set_static_mesh(m)
    c.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
    sa.attach_to_actor(act,'',u.AttachmentRule.SNAP_TO_TARGET,u.AttachmentRule.SNAP_TO_TARGET,u.AttachmentRule.SNAP_TO_TARGET,False)
    sa.set_actor_relative_location(u.Vector(0,0,0),False,False);sa.set_actor_relative_rotation(u.Rotator(0,0,-90),False,False)
print('LK parts',n)
u.EditorLoadingAndSavingUtils.save_dirty_packages(True,True)
u.SystemLibrary.quit_editor()
