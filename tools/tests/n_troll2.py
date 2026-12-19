import unreal as u
level=u.get_editor_subsystem(u.LevelEditorSubsystem);eas=u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
for a in eas.get_all_level_actors():
    if a.get_actor_label()=='Deco_Chariot_B4':eas.destroy_actor(a)
m=u.load_asset('/Game/LOCKDOWN/Environment/Props/HospitalTrolley/hospital_trolley/StaticMeshes/hospital_trolley')
a=eas.spawn_actor_from_class(u.StaticMeshActor,u.Vector(3315,2085,0),u.Rotator(roll=0,pitch=0,yaw=-90));a.set_actor_label('Deco_Chariot_B4')
a.get_components_by_class(u.StaticMeshComponent)[0].set_static_mesh(m)
print('LK placed')
assert level.save_current_level();print('LK n_troll2 done')
u.SystemLibrary.quit_editor()
