import unreal as u,os
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
for a in list(ea.get_all_level_actors()):
    if a.get_actor_label()=='CapTmp':ea.destroy_actor(a)
if os.environ.get('ADD')=='1':
    a=ea.spawn_actor_from_class(u.SceneCapture2D,u.Vector(0,0,300));a.set_actor_label('CapTmp')
ls.save_current_level();print('LK cap',os.environ.get('ADD'))
u.SystemLibrary.quit_editor()
