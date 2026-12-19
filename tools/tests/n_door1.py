import unreal as u
level=u.get_editor_subsystem(u.LevelEditorSubsystem);eas=u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
for a in eas.get_all_level_actors():
    if a.get_actor_label().startswith(('Sig_','SigLum_')):eas.destroy_actor(a)
mesh=u.load_asset('/Game/LOCKDOWN/Environment/Megakit/Props/Prop_Light_Wide')
def plate(label,loc,yaw,text,col,size=30):
    a=eas.spawn_actor_from_class(u.TextRenderActor,u.Vector(*loc),u.Rotator(roll=0,pitch=0,yaw=yaw));a.set_actor_label(label)
    c=a.get_components_by_class(u.TextRenderComponent)[0]
    c.set_editor_property('text',u.Text(text));c.set_editor_property('world_size',size)
    c.set_editor_property('horizontal_alignment',u.HorizTextAligment.EHTA_CENTER);c.set_editor_property('vertical_alignment',u.VerticalTextAligment.EVRTA_TEXT_CENTER)
    c.set_editor_property('text_render_color',u.Color(*col))
def lamp(label,loc,yaw,col,inten=900):
    a=eas.spawn_actor_from_class(u.PointLight,u.Vector(*loc));a.set_actor_label(label)
    c=a.get_components_by_class(u.PointLightComponent)[0]
    c.set_mobility(u.ComponentMobility.MOVABLE);c.set_editor_property('intensity',inten);c.set_editor_property('light_color',u.Color(*col));c.set_editor_property('attenuation_radius',420)
    m=eas.spawn_actor_from_class(u.StaticMeshActor,u.Vector(loc[0],loc[1],loc[2]),u.Rotator(roll=0,pitch=0,yaw=yaw));m.set_actor_label(label+'_Mesh')
    mc=m.get_components_by_class(u.StaticMeshComponent)[0];mc.set_static_mesh(mesh);mc.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
# B1-B2 : vue depuis B1 (joueur a l'ouest, regarde vers +X) ; face de la plaque vers -X
plate('Sig_B1B2',(1188,600,318),180,'SORTIE · B2',(120,235,255))
lamp('SigLum_B1B2',(1170,600,372),180,(120,235,255))
# B3-B4 : vue depuis B3 (joueur au nord, y<1200, regarde vers +Y) ; face vers -Y
plate('Sig_B4',(3000,1188,318),-90,'B4 · SORTIE\nÉVACUATION',(110,255,150),34)
lamp('SigLum_B4',(3000,1170,372),-90,(110,255,150))
assert level.save_current_level();print('LK n_door1 done')
u.SystemLibrary.quit_editor()
