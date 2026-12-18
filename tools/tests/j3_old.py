import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/J3Old')
for a in ea.get_all_level_actors():
    if a.get_actor_label()=='Lumiere_B1':
        lc=a.get_component_by_class(u.PointLightComponent)
        for pr in ('intensity','intensity_units','mobility','attenuation_radius','source_radius','soft_source_radius','cast_shadows','use_inverse_squared_falloff','light_falloff_exponent','affects_world','indirect_lighting_intensity','volumetric_scattering_intensity','use_temperature','light_function_scale'):
            try:print('LK',pr,lc.get_editor_property(pr))
            except Exception as ex:print('LK',pr,'ERR')
    if a.get_actor_label()=='Exposition':
        print('LK pp',a.get_editor_property('unbound'),a.get_editor_property('settings').get_editor_property('auto_exposure_method'),a.get_editor_property('settings').get_editor_property('auto_exposure_bias'),a.get_editor_property('settings').get_editor_property('override_auto_exposure_bias'))
u.SystemLibrary.quit_editor()
