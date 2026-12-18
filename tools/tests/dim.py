import unreal as u,os
I=float(os.environ.get('LI','150'));B=float(os.environ.get('EB','-1.0'))
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
ppv=None
for a in ea.get_all_level_actors():
    n=a.get_actor_label()
    if n.startswith('Lumiere_B'):a.get_component_by_class(u.LightComponent).set_editor_property('intensity',I)
    if n=='Exposition':ppv=a
if not ppv:ppv=ea.spawn_actor_from_class(u.PostProcessVolume,u.Vector(1800,1200,150));ppv.set_actor_label('Exposition')
ppv.set_editor_property('unbound',True)
s=ppv.get_editor_property('settings')
s.set_editor_property('override_auto_exposure_bias',True);s.set_editor_property('auto_exposure_bias',B)
s.set_editor_property('override_auto_exposure_min_brightness',True);s.set_editor_property('auto_exposure_min_brightness',1.0)
s.set_editor_property('override_auto_exposure_max_brightness',True);s.set_editor_property('auto_exposure_max_brightness',1.0)
ppv.set_editor_property('settings',s)
print('LK saved',I,B,ls.save_current_level());u.SystemLibrary.quit_editor()
