import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label().startswith('Nom_'):ea.destroy_actor(a)
names={1:'B1 · ACCUEIL',2:'B2 · COULOIR',3:'B3 · ESCALIER',4:'B4 · SORTIE',5:'B5 · ARCHIVES',6:'B6 · SERVEURS'}
cells={1:(0,0),2:(1,0),3:(2,0),4:(2,1),5:(1,1),6:(0,1)}
for z,(i,j) in cells.items():
    cx,cy=1200*i+600,1200*j+600
    a=ea.spawn_actor_from_class(u.TextRenderActor,u.Vector(cx,cy,388));a.set_actor_label('Nom_B%d'%z)
    a.set_actor_rotation(u.Rotator(roll=0.0,pitch=-90.0,yaw=0.0),False)
    c=a.get_component_by_class(u.TextRenderComponent);c.set_text(names[z])
    c.set_editor_property('world_size',60.0);c.set_editor_property('horizontal_alignment',u.HorizTextAligment.EHTA_CENTER);c.set_editor_property('vertical_alignment',u.VerticalTextAligment.EVRTA_TEXT_CENTER)
    c.set_editor_property('text_render_color',u.Color(15,15,15,255))
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
