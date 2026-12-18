import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    c=a.get_class().get_name()
    if any(k in c for k in ('Light','PostProcess','Sky','Fog','Exposure')):
        d={}
        for k in ('intensity','light_color','mobility','attenuation_radius','source_radius'):
            try:d[k]=str(a.get_component_by_class(u.LightComponent).get_editor_property(k))
            except Exception:pass
        if 'PostProcess' in c:
            s=a.get_editor_property('settings');d={k:str(s.get_editor_property(k)) for k in ('override_auto_exposure_method','auto_exposure_method','override_auto_exposure_bias','auto_exposure_bias','override_auto_exposure_min_brightness','auto_exposure_min_brightness','auto_exposure_max_brightness')};d['unbound']=str(a.get_editor_property('unbound'))
        print('LK',c,a.get_actor_label(),d)
u.SystemLibrary.quit_editor()
