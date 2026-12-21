import unreal as u
V=u.Vector
# B2 : une fumee discrete (NS_Chimney_Smoke) pres de la fuite, hors des axes de la batterie et des panneaux
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
sysx=u.load_asset('/Game/NiagaraExamples/FX_Smoke/NS_Chimney_Smoke');assert sysx
assert not [a for a in ea.get_all_level_actors() if a.get_actor_label()=='Deco_B2_Fumee']
a=ea.spawn_actor_from_class(u.NiagaraActor,V(2100,940,0))
a.set_actor_label('Deco_B2_Fumee');a.set_folder_path('Decor')
a.set_actor_scale3d(V(.4,.4,.4))
c=a.niagara_component;c.set_asset(sysx);c.set_auto_activate(True)
assert ls.save_current_level();print('LK step24a OK',a.get_actor_location())
u.SystemLibrary.quit_editor()
