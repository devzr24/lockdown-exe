import unreal as u
# Niveau : rayonnages et armoire en B5 (contre le mur nord), deux panneaux, fuite au sol
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
for a in list(ea.get_all_level_actors()):
    if a.get_actor_label().startswith('Deco_B5_'):ea.destroy_actor(a)
P='/Game/LOCKDOWN/Environment/Props/'
V=u.Vector
for mp in ('metal','metal_001'):
    m=u.load_asset(P+'Signs/'+mp);bo=m.get_editor_property('base_property_overrides');bo.set_editor_property('override_two_sided',True);bo.set_editor_property('two_sided',True);m.set_editor_property('base_property_overrides',bo);u.EditorAssetLibrary.save_loaded_asset(m)
def sm(label,mesh,loc,yaw=0,scale=1.0):
    a=ea.spawn_actor_from_class(u.StaticMeshActor,V(*loc));a.set_actor_label(label)
    a.static_mesh_component.set_static_mesh(u.load_asset(P+mesh));a.set_actor_rotation(u.Rotator(0,0,yaw),False);a.set_actor_scale3d(V(scale,scale,scale))
    a.set_folder_path('Decor');return a
# etageres : dos au mur nord (face interieure y=2340, profondeur 50 cm)
sm('Deco_B5_Etagere_1','Shelves/steel_frame_shelves_01_2k.steel_frame_shelves_01_2k',(2060,2310,0))
sm('Deco_B5_Etagere_2','Shelves/steel_frame_shelves_01_2k.steel_frame_shelves_01_2k',(2180,2310,0))
# armoire : pivot decale (centre des bornes en -56.8,-124.4) -> on compense pour centrer a (1420,2312)
sm('Deco_B5_Armoire','FilingCabinet/SM_filing_cabinet_2.SM_filing_cabinet_2',(1420+56.8,2312+124.4,-3.8))
# panneaux : danger biologique sur le mur ouest (face interieure x=1259), acces restreint sur le mur nord
sm('Deco_B5_Panneau_Danger','Signs/pCube1.pCube1',(1262,2000,170),-90,2.2)
sm('Deco_B5_Panneau_Acces','Signs/pCube1_001.pCube1_001',(1800,2338,175),180,1.8)
# fuite au sol devant le rayonnage
d=ea.spawn_actor_from_class(u.DecalActor,V(1960,2200,0));d.set_actor_label('Deco_B5_Fuite');d.set_actor_rotation(u.Rotator(0,90,0),False)
dc=d.decal;dc.set_decal_material(u.load_asset('/Game/LOCKDOWN/Environment/Decals/M_Leak01.M_Leak01'));dc.set_editor_property('decal_size',V(40,140,140));d.set_folder_path('Decor')
ls.save_current_level();print('LK step19b OK')
u.SystemLibrary.quit_editor()
