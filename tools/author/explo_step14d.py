import unreal as u
V=u.Vector
# B6 : baie de serveurs, tableau electrique, plaque de seuil et eclairage d'accent (Repere_B6_*)
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
acts=list(ea.get_all_level_actors())
assert not any(a.get_actor_label().startswith('Repere_B6') for a in acts),'deja pose'
# --- baie : copie des 12 pieces Rack_* de l'ancien poste, face avant tournee vers -Y (avant du maillage = +Y a yaw 0)
src=sorted([a for a in acts if a.get_actor_label().startswith('Rack_')],key=lambda a:int(a.get_actor_label().split('_')[1]))
assert len(src)==12,len(src)
print('LK rack source',src[0].get_actor_location(),src[0].get_actor_rotation())
for a in src:
    mc=a.get_components_by_class(u.StaticMeshComponent)[0]
    n=ea.spawn_actor_from_class(u.StaticMeshActor,V(430,2160,0),u.Rotator(0,0,180));n.set_actor_label('Repere_B6_Baie_'+a.get_actor_label().split('_')[1])
    nc=n.get_components_by_class(u.StaticMeshComponent)[0];nc.set_static_mesh(mc.static_mesh);nc.set_editor_property('mobility',u.ComponentMobility.STATIC)
    for i,mat in enumerate(mc.get_materials()):nc.set_material(i,mat)
    n.set_folder_path('Decor')
# --- tableau electrique : pieces du maillage Switchboard, echelle 0,6, face avant vers -Y
sw=u.EditorAssetLibrary.list_assets('/Game/LOCKDOWN/Environment/Props/Switchboard',True,False)
k=0
for p in sorted(sw):
    m=u.load_asset(p)
    if isinstance(m,u.StaticMesh):
        n=ea.spawn_actor_from_class(u.StaticMeshActor,V(700,2170,135));n.set_actor_label('Repere_B6_Tableau_%d'%k);k+=1
        nc=n.get_components_by_class(u.StaticMeshComponent)[0];nc.set_static_mesh(m);nc.set_editor_property('mobility',u.ComponentMobility.STATIC)
        n.set_actor_scale3d(V(0.6,0.6,0.6));n.set_folder_path('Decor')
assert k>=4,k
# --- plaque de seuil cote archives, face +X (yaw 0)
pl=ea.spawn_actor_from_class(u.TextRenderActor,V(1285,2040,175),u.Rotator(0,0,0));pl.set_actor_label('Repere_B6_Plaque')
t=pl.get_components_by_class(u.TextRenderComponent)[0]
t.set_editor_property('text',u.Text('SALLE SERVEURS · B6'));t.set_editor_property('world_size',30)
t.set_editor_property('horizontal_alignment',u.HorizTextAligment.EHTA_CENTER);t.set_editor_property('vertical_alignment',u.VerticalTextAligment.EVRTA_TEXT_CENTER)
t.set_editor_property('text_render_color',u.Color(120,235,255,255));pl.set_folder_path('Decor')
# --- eclairage d'accent sur la baie et le tableau
mesh=u.load_asset('/Game/LOCKDOWN/Environment/Megakit/Props/Prop_Light_Wide');assert mesh
lm=ea.spawn_actor_from_class(u.StaticMeshActor,V(560,1950,325),u.Rotator(0,0,90));lm.set_actor_label('Repere_B6_Accent_Mesh')
c=lm.get_components_by_class(u.StaticMeshComponent)[0];c.set_static_mesh(mesh);c.set_editor_property('mobility',u.ComponentMobility.STATIC);c.set_collision_enabled(u.CollisionEnabled.NO_COLLISION);lm.set_folder_path('Decor')
pos=V(560,1950,325);tgt=V(560,2130,125)
sp=ea.spawn_actor_from_class(u.SpotLight,pos,u.MathLibrary.find_look_at_rotation(pos,tgt));sp.set_actor_label('Repere_B6_Accent')
sc=sp.get_components_by_class(u.SpotLightComponent)[0];sc.set_mobility(u.ComponentMobility.MOVABLE)
sc.set_editor_property('intensity',2500.0);sc.set_editor_property('light_color',u.Color(150,200,255,255));sc.set_editor_property('attenuation_radius',700.0)
sc.set_editor_property('inner_cone_angle',20.0);sc.set_editor_property('outer_cone_angle',45.0);sc.set_editor_property('cast_shadows',False);sp.set_folder_path('Decor')
ls.save_current_level();print('LK step14d OK',k)
u.SystemLibrary.quit_editor()
