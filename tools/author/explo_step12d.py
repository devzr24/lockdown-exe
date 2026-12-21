import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
labs=[a.get_actor_label() for a in ea.get_all_level_actors()]
assert 'Sig_B1_Explo' not in labs
old=[a for a in ea.get_all_level_actors() if a.get_actor_label()=='Sig_B1B2'][0]
old.tags=[u.Name('SigB1B2')]
a=ea.spawn_actor_from_class(u.TextRenderActor,old.get_actor_location(),old.get_actor_rotation());a.set_actor_label('Sig_B1_Explo')
c=a.get_components_by_class(u.TextRenderComponent)[0]
c.set_editor_property('text',u.Text('B2 · COULOIR →'));c.set_editor_property('world_size',30)
c.set_editor_property('horizontal_alignment',u.HorizTextAligment.EHTA_CENTER);c.set_editor_property('vertical_alignment',u.VerticalTextAligment.EVRTA_TEXT_CENTER)
c.set_editor_property('text_render_color',u.Color(120,235,255,255))
a.tags=[u.Name('SigExplo')];a.set_editor_property('hidden',True)
ls.save_current_level();print('LK step12d OK',a.get_actor_location())
u.SystemLibrary.quit_editor()
