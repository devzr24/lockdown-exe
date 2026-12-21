import unreal as u
V=u.Vector
# B3 : lampe d'angle et projecteur dirige sur les silhouettes de G1 (Repere_B3_Lampe)
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
assert not any(a.get_actor_label().startswith('Repere_B3') for a in ea.get_all_level_actors()),'deja pose'
mesh=u.load_asset('/Game/LOCKDOWN/Environment/Megakit/Props/Prop_Light_Small');assert mesh
pos=V(3070,380,285);target=V(3000,560,105)
m=ea.spawn_actor_from_class(u.StaticMeshActor,V(3070,380,295),u.Rotator(0,0,90));m.set_actor_label('Repere_B3_Lampe_Mesh')
mc=m.get_components_by_class(u.StaticMeshComponent)[0];mc.set_static_mesh(mesh);mc.set_editor_property('mobility',u.ComponentMobility.STATIC);mc.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
m.set_folder_path('Decor')
s=ea.spawn_actor_from_class(u.SpotLight,pos,u.MathLibrary.find_look_at_rotation(pos,target));s.set_actor_label('Repere_B3_Spot')
c=s.get_components_by_class(u.SpotLightComponent)[0]
c.set_mobility(u.ComponentMobility.MOVABLE)
c.set_editor_property('intensity',2500.0);c.set_editor_property('light_color',u.Color(255,205,150,255))
c.set_editor_property('attenuation_radius',700.0);c.set_editor_property('inner_cone_angle',18.0);c.set_editor_property('outer_cone_angle',40.0);c.set_editor_property('cast_shadows',False)
s.set_folder_path('Decor')
ls.save_current_level();print('LK step14c OK',s.get_actor_rotation())
u.SystemLibrary.quit_editor()
