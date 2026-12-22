# L_Night1_3D : pupitres du choix final en B1. Etiquettes reprises du Blueprint, bouton vert pour le serveur, baie posee entre les deux pupitres. Rejouable. Sauvegarde avec EXIT_SAVE=1.
import unreal as u,os
S=u.get_editor_subsystem(u.EditorActorSubsystem);level=u.get_editor_subsystem(u.LevelEditorSubsystem);assert level.load_level('/Game/Maps/L_Night1_3D')
A=S.get_all_level_actors();by={a.get_actor_label():a for a in A}
for a in A:
    if a.actor_has_tag('LK_Pupitres'):S.destroy_actor(a)
for n in('Choix_Serveur','Choix_B6'):
    a=by[n];C={c.get_name():c for c in a.get_components_by_class(u.SceneComponent)}
    C['Label'].set_editor_property('relative_location',u.Vector(-20,0,150));C['Body'].set_editor_property('relative_location',u.Vector(0,0,48));C['Body'].set_editor_property('relative_scale3d',u.Vector(.6,.9,.88));C['Body'].set_material(0,u.load_asset('/Game/LOCKDOWN/Materials/M_Gray'))
by_c={c.get_name():c for c in by['Choix_Serveur'].get_components_by_class(u.StaticMeshComponent)};by_c['Bouton'].set_material(0,u.load_asset('/Game/LOCKDOWN/Materials/M_LampGreen'))
X,Y=1082,810
for i in range(12):by['Rack_%d'%i].set_actor_location(u.Vector(X,Y,0),False,False)
m=S.spawn_actor_from_class(u.StaticMeshActor,u.Vector(X,Y,107));m.set_actor_label('Baie_Limite');m.set_folder_path('Pupitres');m.set_editor_property('tags',['LK_Pupitres'])     # la baie bloque le joueur, comme l'ancien cube
k=m.static_mesh_component;k.set_static_mesh(u.load_asset('/Engine/BasicShapes/Cube'));m.set_actor_scale3d(u.Vector(1.1,.54,2.14));k.set_visibility(False);k.set_editor_property('cast_shadow',False);k.set_collision_profile_name('BlockAll')
for n in('Rack_5','Choix_Serveur','Choix_B6','Baie_Limite'):
    o,e=(m if n=='Baie_Limite' else by[n]).get_actor_bounds(False);print('LK',n,[round(v) for v in (o-e).to_tuple()],[round(v) for v in (o+e).to_tuple()])
if os.environ.get('EXIT_SAVE')=='1':assert level.save_current_level()
print('LK PASS pup_carte');u.SystemLibrary.quit_editor()
