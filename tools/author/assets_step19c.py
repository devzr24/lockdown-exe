import unreal as u
# Niveau : panneaux danger / acces en B2, B3, B4 (reperage Codex) et fuite au sol en B2
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
for a in list(ea.get_all_level_actors()):
    if a.get_actor_label().startswith(('Deco_B2_','Deco_B3_','Deco_B4_')):ea.destroy_actor(a)
P='/Game/LOCKDOWN/Environment/Props/Signs/';V=u.Vector
def sign(label,mesh,loc,yaw,scale):
    a=ea.spawn_actor_from_class(u.StaticMeshActor,V(*loc));a.set_actor_label(label)
    a.static_mesh_component.set_static_mesh(u.load_asset(P+mesh+'.'+mesh));a.set_actor_rotation(u.Rotator(0,0,yaw),False);a.set_actor_scale3d(V(scale,scale,scale));a.set_folder_path('Decor')
for z,(dx,dy,ax,ay),yaw in (('B2',(1950,1140,2180,1140),180),('B3',(3540,315,3540,965),90),('B4',(2720,2340,3060,2340),180)):
    sign('Deco_%s_Panneau_Danger'%z,'pCube1',(dx,dy,175),yaw,2.2)
    sign('Deco_%s_Panneau_Acces'%z,'pCube1_001',(ax,ay,175),yaw,1.8)
d=ea.spawn_actor_from_class(u.DecalActor,V(2060,915,0));d.set_actor_label('Deco_B2_Fuite');d.set_actor_rotation(u.Rotator(0,90,0),False)
d.decal.set_decal_material(u.load_asset('/Game/LOCKDOWN/Environment/Decals/M_Leak01.M_Leak01'));d.decal.set_editor_property('decal_size',V(40,140,140));d.set_folder_path('Decor')
ls.save_current_level();print('LK step19c OK')
u.SystemLibrary.quit_editor()
