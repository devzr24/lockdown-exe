import unreal as u
V=u.Vector
# Supports et poses des batteries (cahier batterie, placements_exploration_decor.csv) :
#  - B2 et B5 : caisse Megakit 100 cm reduite a 0,85, batterie posee dessus a Z=85
#  - B4 : batterie petit format (x0,8) sur le plateau du chariot, Z=91
# Face avant (+X du pivot) tournee vers -Y, donc vers l'approche du joueur.
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
crate=u.load_asset('/Game/LOCKDOWN/Environment/Megakit/Props/Prop_Crate3');assert crate
acts={a.get_actor_label():a for a in ea.get_all_level_actors()}
assert not any(k.startswith('Support_') for k in acts),'deja pose'
def support(label,x,y):
    a=ea.spawn_actor_from_class(u.StaticMeshActor,V(x,y,42.5));a.set_actor_label(label)
    c=a.get_components_by_class(u.StaticMeshComponent)[0];c.set_static_mesh(crate);c.set_editor_property('mobility',u.ComponentMobility.STATIC)
    a.set_actor_scale3d(V(0.85,0.85,0.85));a.set_folder_path('Decor');return a
def put(label,loc,yaw,scale=1.0):
    a=acts[label];a.set_actor_location(V(*loc),False,False);a.set_actor_rotation(u.Rotator(0,0,yaw),False);a.set_actor_scale3d(V(scale,scale,scale))
    print('LK',label,a.get_actor_location(),a.get_actor_scale3d())
support('Support_B2',1800,1060);put('Batterie_B2',(1800,1060,85),-90)
support('Support_B5',1640,2240);put('Batterie_B5',(1640,2240,85),-90)
put('Batterie_B4',(3317,2070,91),-90,0.8)
ls.save_current_level();print('LK step14b OK')
u.SystemLibrary.quit_editor()
