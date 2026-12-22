# Monte le décor extérieur dans L_MainMenu. Ne touche qu'aux acteurs tagués LK_Ext.
# Repère : la caméra regarde +Y, la droite de l'écran est vers -X. Façade à Y=0.
import unreal as u, random
DEST = '/Game/LOCKDOWN/Environment/Exterior'
MK = '/Game/LOCKDOWN/Environment/Megakit/'
level = u.get_editor_subsystem(u.LevelEditorSubsystem)
actors = u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_MainMenu')

for a in actors.get_all_level_actors():
    if 'LK_Ext' in [str(t) for t in a.tags] or a.get_class().get_name() == 'SceneCapture2D':  # restes de captures
        actors.destroy_actor(a)
    else:
        print('LK keep', a.get_actor_label(), a.get_class().get_name())


def mat(n):
    return u.load_asset(DEST + '/Materials/' + n)


def tag(a, label):
    a.tags = ['LK_Ext']
    a.set_actor_label(label)
    a.set_folder_path('Exterieur')
    return a


def spawn(cls, label, loc=(0, 0, 0), rot=(0, 0, 0)):
    return tag(actors.spawn_actor_from_class(cls, u.Vector(*loc), u.Rotator(roll=rot[2], pitch=rot[0], yaw=rot[1])), label)


def mesh(label, sm, loc, scale=(1, 1, 1), yaw=0, m=None, shadow=True):
    if isinstance(sm, str):
        sm = u.load_asset(sm)
    assert sm, label
    a = spawn(u.StaticMeshActor, label, loc, (0, yaw, 0))
    c = a.static_mesh_component
    c.set_static_mesh(sm)
    a.set_actor_scale3d(u.Vector(*scale))
    c.set_collision_profile_name('NoCollision')
    c.set_editor_property('cast_shadow', shadow)
    if m:
        for i in range(c.get_num_materials()):
            c.set_material(i, m)
    return a


def fit(label, path, center, size=None, yaw=0, m=None):
    """Pose un mesh pour que le centre de sa boîte soit en `center`, avec la taille voulue (avant rotation)."""
    sm = u.load_asset(path)
    assert sm, path
    b = sm.get_bounds()
    e, o = b.box_extent, b.origin
    print('LK bounds', sm.get_name(), round(e.x, 1), round(e.y, 1), round(e.z, 1))
    s = [1, 1, 1] if size is None else [size[i] / (2.0 * max((e.x, e.y, e.z)[i], 0.01)) for i in range(3)]
    off = u.MathLibrary.greater_greater_vector_rotator(u.Vector(o.x * s[0], o.y * s[1], o.z * s[2]), u.Rotator(roll=0, pitch=0, yaw=yaw))
    return mesh(label, sm, (center[0] - off.x, center[1] - off.y, center[2] - off.z), tuple(s), yaw, m)


CUBE = '/Engine/BasicShapes/Cube'
CONE = '/Engine/BasicShapes/Cone'
concrete = mat('M_ExtConcrete')

fit('Sol', CUBE, (0, 0, -10), (3000, 3000, 20), m=mat('M_ExtAsphalt'))
fit('Facade', CUBE, (-390, 20, 240), (740, 40, 480), m=concrete)
fit('Auvent', CUBE, (-180, -30, 292), (210, 80, 16), m=concrete)
fit('Jambage_G', CUBE, (-99, -8, 130), (18, 26, 260), m=concrete)
fit('Jambage_D', CUBE, (-261, -8, 130), (18, 26, 260), m=concrete)

# Porte métallique du Megakit, plaque et voyant.
fit('Porte_B4', MK + 'Platforms/Door_DarkMetal', (-180, -6, 122), (144, 12, 244))
fit('Plaque_Fond', CUBE, (-180, -9, 260), (100, 2, 24), m=mat('M_ExtPine'))
t = spawn(u.TextRenderActor, 'Plaque_SAS_B4', (-180, -11, 260), (0, -90, 0))
unlit = u.load_asset('/Engine/EngineMaterials/UnlitText')
print('LK unlit', bool(unlit))
tc = t.text_render
tc.set_text('SAS B4')
tc.set_editor_property('horizontal_alignment', u.HorizTextAligment.EHTA_CENTER)
tc.set_editor_property('vertical_alignment', u.VerticalTextAligment.EVRTA_TEXT_CENTER)
tc.set_world_size(19)
if unlit:
    tc.set_text_material(unlit)
tc.set_text_render_color(u.Color(r=215, g=220, b=225, a=255))
fit('Voyant', CUBE, (-62, -3, 182), (5, 3, 5), m=mat('M_ExtLedGreen'))

# Interphone : le scan est très grand, on le ramène à 34 cm de haut en gardant ses proportions.
ic = u.load_asset(DEST + '/Intercom/eltis_intercom_-_processed_scan/StaticMeshes/eltis_intercom_-_processed_scan')
e = ic.get_bounds().box_extent
k = 29.0 / (2 * e.z)
fit('Interphone', ic.get_path_name(), (-62, -6, 140), (2 * e.x * k, 2 * e.y * k, 2 * e.z * k))

# Grillage : panneaux doubles et poteaux, à gauche de l'écran.
F = DEST + '/Fence/modular_chainlink_fence'
panel = u.load_asset(F + '_double')
for i, sl in enumerate(panel.static_materials):
    print('LK slot', i, sl.material_slot_name)
wire = [str(sl.material_slot_name) for sl in panel.static_materials]
for n, x in enumerate((115, 310, 505)):
    a = fit('Grille_%d' % n, F + '_double', (x, -90, 125))
    c = a.static_mesh_component
    for i, s in enumerate(wire):
        c.set_material(i, mat('M_ExtFence_wire' if 'wire' in s else 'M_ExtFence_posts'))
for n, x in enumerate((18, 212, 407, 602)):
    fit('Poteau_%d' % n, F + '_post', (x, -90, 126), m=mat('M_ExtFence_posts'))

# Lisière : silhouettes en cônes, dans le brouillard.
random.seed(4)
pine = mat('M_ExtPine')
for n in range(46):
    x = random.uniform(-20, 1100)
    y = random.uniform(350, 900)
    h = random.uniform(300, 520)
    w = h * random.uniform(0.28, 0.4)
    for j, (zf, wf) in enumerate(((0.36, 1.0), (0.57, 0.76), (0.78, 0.52))):
        fit('Pin_%02d_%d' % (n, j), CONE, (x, y, h * zf), (w * wf, w * wf, h * 0.42), m=pine)

fit('Ciel', CUBE, (0, 1450, 500), (4200, 10, 1400), m=mat('M_ExtSky'))

fit('Pluie', CUBE, (0, -550, 172), (250, 0.2, 142), m=mat('M_ExtRain'))
bpy = actors.get_all_level_actors()
for a in bpy:
    if a.get_actor_label() == 'Pluie':
        a.static_mesh_component.set_editor_property('cast_shadow', False)

# Lumières.
fit('Projecteur_Corps', CUBE, (-180, -46, 281), (44, 20, 6), m=mat('M_ExtLamp'))


def light(cls, label, loc, rot, intensity, color, radius=None, shadow=True):
    a = spawn(cls, label, loc, rot)
    c = a.get_component_by_class(u.LightComponent)
    c.set_mobility(u.ComponentMobility.MOVABLE)
    if isinstance(c, u.LocalLightComponent):
        c.set_editor_property('intensity_units', u.LightUnits.LUMENS)
        c.set_attenuation_radius(radius)
    c.set_intensity(intensity)
    c.set_light_color(u.LinearColor(*color))
    c.set_cast_shadows(shadow)
    return c


spot = light(u.SpotLight, 'Projecteur', (-180, -95, 280), (-68, 90, 0), 5200, (1.0, 0.84, 0.62, 1), 900)
spot.set_intensity(1900)
spot.set_inner_cone_angle(24)
spot.set_outer_cone_angle(50)
spot.set_editor_property('volumetric_scattering_intensity', 3.0)
light(u.PointLight, 'Lueur_Voyant', (-62, -18, 182), (0, 0, 0), 4, (0.1, 1.0, 0.35, 1), 120, False)
light(u.DirectionalLight, 'Lune', (0, 0, 600), (-32, 62, 0), 0.35, (0.45, 0.6, 1.0, 1), shadow=False)
light(u.PointLight, 'Contre_Jour', (320, 260, 330), (0, 0, 0), 900, (0.35, 0.5, 1.0, 1), 900, False)

light(u.PointLight, 'Lisere_Grille', (260, -220, 260), (0, 0, 0), 260, (0.45, 0.62, 1.0, 1), 700, False)

fog = spawn(u.ExponentialHeightFog, 'Brouillard', (0, 0, 0))
fc = fog.component
fc.set_fog_density(0.035)
fc.set_fog_height_falloff(0.08)
fc.set_volumetric_fog(True)
fc.set_editor_property('fog_inscattering_luminance', u.LinearColor(0.012, 0.022, 0.035, 1))

pp = spawn(u.PostProcessVolume, 'Exposition', (0, 0, 0))
pp.set_editor_property('unbound', True)
s = pp.get_editor_property('settings')
for n, v in (('auto_exposure_method', u.AutoExposureMethod.AEM_MANUAL), ('auto_exposure_bias', 0.0),
             ('auto_exposure_apply_physical_camera_exposure', False), ('vignette_intensity', 0.6)):
    s.set_editor_property('override_' + n, True)
    s.set_editor_property(n, v)
pp.set_editor_property('settings', s)

cam = spawn(u.CameraActor, 'Camera_Menu', (0, -750, 170), (1.0, 90, 0))
cam.set_editor_property('auto_activate_for_player', u.AutoReceiveInput.PLAYER0)
cc = cam.camera_component
cc.set_field_of_view(60)
cc.set_editor_property('constrain_aspect_ratio', True)
cc.set_editor_property('aspect_ratio', 16.0 / 9.0)

snd = spawn(u.AmbientSound, 'Ambiance_Vent', (-180, -200, 200))
ac = snd.audio_component
ac.set_sound(u.load_asset('/Game/LOCKDOWN/Audio/Ambience/SW_Amb_Joth_Depths'))
ac.set_volume_multiplier(0.5)

assert level.save_current_level()
print('LK PASS')
if not globals().get('LIVE'):
    u.SystemLibrary.quit_editor()
