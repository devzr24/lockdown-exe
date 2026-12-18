import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label().startswith('LumZone_B1') or a.get_actor_label()=='Disjoncteur':
        for lc in a.get_components_by_class(u.PointLightComponent):
            print('LK',a.get_actor_label(),lc.get_name(),lc.get_editor_property('intensity'),lc.get_editor_property('intensity_units'),lc.get_editor_property('mobility'),lc.get_editor_property('attenuation_radius'),lc.get_editor_property('visible'),lc.get_editor_property('light_color'))
import subprocess
u.SystemLibrary.quit_editor()
