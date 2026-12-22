# Décor de l'épilogue « La relève à B4 » dans L_Night1_3D (spec 21, étape 1). Aucun Blueprint.
# Rejouable : ne touche qu'aux acteurs tagués LK_Epilogue. Lumières éteintes dans la carte sauvegardée.
# Repère local : porte en (0,0,0), façade à Y=0, cour vers -Y, droite de l'écran vers -X.
import unreal as u, random, os
O = (12000, 1200, 0)
EXT = '/Game/LOCKDOWN/Environment/Exterior'
MK = '/Game/LOCKDOWN/Environment/Megakit/'
MARKS = [(310, -330), (235, -300), (160, -340), (65, -290), (-10, -320)]  # G2 x3 puis G1 x2
CAM = ((120, -900, 170), -3, 90, 60)
level = u.get_editor_subsystem(u.LevelEditorSubsystem)
actors = u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
for a in actors.get_all_level_actors():
    if 'LK_Epilogue' in [str(t) for t in a.tags]:
        actors.destroy_actor(a)
A = {}      # acteurs posés, par nom
LIGHT = {}  # nom -> (nuit, aube) en lumens


def mat(n):
    m = u.load_asset(EXT + '/Materials/' + n)
    assert m, n
    return m


def dawn_sky():
    """Ciel d'aube : dégradé froid non éclairé (clair en bas, sombre en haut)."""
    path = EXT + '/Materials/M_ExtSkyAube'
    if u.EditorAssetLibrary.does_asset_exist(path):
        return u.load_asset(path)
    L = u.MaterialEditingLibrary
    m = u.AssetToolsHelpers.get_asset_tools().create_asset('M_ExtSkyAube', EXT + '/Materials', u.Material, u.MaterialFactoryNew())
    m.set_editor_property('shading_model', u.MaterialShadingModel.MSM_UNLIT)
    tc = L.create_material_expression(m, u.MaterialExpressionTextureCoordinate, -900, 0)
    v = L.create_material_expression(m, u.MaterialExpressionComponentMask, -700, 0)
    for k, on in (('r', False), ('g', True), ('b', False), ('a', False)):
        v.set_editor_property(k, on)
    L.connect_material_expressions(tc, '', v, '')
    c = []
    for y, rgb in ((150, (0.35, 0.6, 1.0)), (300, (1.7, 2.0, 2.3))):
        e = L.create_material_expression(m, u.MaterialExpressionConstant3Vector, -700, y)
        e.set_editor_property('constant', u.LinearColor(*rgb, 1))
        c.append(e)
    lerp = L.create_material_expression(m, u.MaterialExpressionLinearInterpolate, -400, 100)
    L.connect_material_expressions(c[0], '', lerp, 'A')
    L.connect_material_expressions(c[1], '', lerp, 'B')
    L.connect_material_expressions(v, '', lerp, 'Alpha')
    L.connect_material_property(lerp, '', u.MaterialProperty.MP_EMISSIVE_COLOR)
    L.recompile_material(m)
    if os.environ.get('EPI_SAVE') == '1':
        u.EditorAssetLibrary.save_loaded_asset(m)
    return m


def green_paint():
    path = EXT + '/Materials/M_ExtSoubassement'
    if u.EditorAssetLibrary.does_asset_exist(path):
        return u.load_asset(path)
    L = u.MaterialEditingLibrary
    m = u.AssetToolsHelpers.get_asset_tools().create_asset('M_ExtSoubassement', EXT + '/Materials', u.Material, u.MaterialFactoryNew())
    c = L.create_material_expression(m, u.MaterialExpressionConstant3Vector, -300, 0)
    c.set_editor_property('constant', u.LinearColor(0.10, 0.19, 0.12, 1))
    L.connect_material_property(c, '', u.MaterialProperty.MP_BASE_COLOR)
    q = L.create_material_expression(m, u.MaterialExpressionConstant, -300, 200)
    q.set_editor_property('r', 0.45)
    L.connect_material_property(q, '', u.MaterialProperty.MP_ROUGHNESS)
    L.recompile_material(m)
    if os.environ.get('EPI_SAVE') == '1':
        u.EditorAssetLibrary.save_loaded_asset(m)
    return m


def lamp_mat():
    path = EXT + '/Materials/M_ExtLampNuit'
    if u.EditorAssetLibrary.does_asset_exist(path):
        return u.load_asset(path)
    L = u.MaterialEditingLibrary
    m = u.AssetToolsHelpers.get_asset_tools().create_asset('M_ExtLampNuit', EXT + '/Materials', u.Material, u.MaterialFactoryNew())
    m.set_editor_property('shading_model', u.MaterialShadingModel.MSM_UNLIT)
    c = L.create_material_expression(m, u.MaterialExpressionConstant3Vector, -300, 0)
    c.set_editor_property('constant', u.LinearColor(9, 6.8, 4.2, 1))
    L.connect_material_property(c, '', u.MaterialProperty.MP_EMISSIVE_COLOR)
    L.recompile_material(m)
    if os.environ.get('EPI_SAVE') == '1':
        u.EditorAssetLibrary.save_loaded_asset(m)
    return m


def spawn(cls, label, loc, rot=(0, 0, 0)):
    a = actors.spawn_actor_from_class(cls, u.Vector(*[O[i] + loc[i] for i in range(3)]), u.Rotator(pitch=rot[0], yaw=rot[1], roll=rot[2]))
    a.tags = ['LK_Epilogue']
    a.set_actor_label('Epi_' + label)
    a.set_folder_path('Epilogue')
    A[label] = a
    return a


def fit(label, path, center, size=None, m=None, yaw=0, shadow=True):
    sm = u.load_asset(path)
    assert sm, path
    b = sm.get_bounds()
    e, o = b.box_extent, b.origin
    s = [1, 1, 1] if size is None else [size[i] / (2.0 * (e.x, e.y, e.z)[i]) if (e.x, e.y, e.z)[i] > 0.5 else 1 for i in range(3)]
    off = u.MathLibrary.greater_greater_vector_rotator(u.Vector(o.x * s[0], o.y * s[1], o.z * s[2]), u.Rotator(pitch=0, yaw=yaw, roll=0))
    a = spawn(u.StaticMeshActor, label, (center[0] - off.x, center[1] - off.y, center[2] - off.z), (0, yaw, 0))
    c = a.static_mesh_component
    c.set_mobility(u.ComponentMobility.MOVABLE)
    c.set_static_mesh(sm)
    a.set_actor_scale3d(u.Vector(*s))
    c.set_collision_profile_name('NoCollision')
    c.set_editor_property('cast_shadow', shadow)
    for i in range(c.get_num_materials() if m else 0):
        c.set_material(i, m)
    return a


def light(cls, label, loc, rot, night, dawn, color, radius, shadow=True, cone=None):
    a = spawn(cls, label, loc, rot)
    c = a.get_component_by_class(u.LightComponent)
    c.set_mobility(u.ComponentMobility.MOVABLE)
    c.set_editor_property('intensity_units', u.LightUnits.LUMENS)
    c.set_attenuation_radius(radius)
    c.set_intensity(night)
    c.set_light_color(u.LinearColor(*color, 1))
    c.set_cast_shadows(shadow)
    if cone:
        c.set_inner_cone_angle(cone[0])
        c.set_outer_cone_angle(cone[1])
    LIGHT[label] = (night, dawn)


WIRE = mat('M_ExtFence_wire')
CUBE, CONE = '/Engine/BasicShapes/Cube', '/Engine/BasicShapes/Cone'
concrete, asphalt, lamp = mat('M_ExtConcrete'), mat('M_ExtAsphalt'), lamp_mat()
FX0, FX1, H = -450, 300, 500

# Façade percée d'une ouverture de 180 x 260.
fit('Facade_D', CUBE, ((FX0 - 90) / 2, 20, H / 2), (-90 - FX0, 40, H), concrete)
fit('Facade_G', CUBE, ((90 + FX1) / 2, 20, H / 2), (FX1 - 90, 40, H), concrete)
fit('Linteau', CUBE, (0, 20, (260 + H) / 2), (180, 40, H - 260), concrete)
fit('Jambage_G', CUBE, (98, -8, 130), (16, 16, 260), concrete)
fit('Jambage_D', CUBE, (-98, -8, 130), (16, 16, 260), concrete)
# Auvent en tôle ondulée sur poteaux (formes simples, aucun import).
steel = mat('M_ExtFence_posts')
for x in (-190, 190):
    fit('Auvent_Poteau_%d' % x, CUBE, (x, -225, 146), (9, 9, 292), steel)
    fit('Auvent_Longeron_%d' % x, CUBE, (x, -115, 296), (8, 230, 10), steel)
for n, y in enumerate((-225, -120, -8)):
    fit('Auvent_Traverse_%d' % n, CUBE, (0, y, 296), (390, 8, 10), steel)
for n in range(27):
    a = spawn(u.StaticMeshActor, 'Auvent_Tole_%02d' % n, (-201 + 15.5 * n, -118, 306), (0, 0, 90))
    c = a.static_mesh_component
    c.set_mobility(u.ComponentMobility.MOVABLE)
    c.set_static_mesh(u.load_asset('/Engine/BasicShapes/Cylinder'))
    a.set_actor_scale3d(u.Vector(0.16, 0.08, 2.44))
    c.set_collision_profile_name('NoCollision')
    c.set_material(0, steel)
fit('Tube_Auvent', CUBE, (0, -120, 286), (110, 12, 6), lamp, shadow=False)
fit('Lampe_Facade', CUBE, (0, -12, 384), (46, 18, 26), lamp, shadow=False)
fit('Porte', MK + 'Platforms/Door_DarkMetal', (0, 52, 130), (190, 10, 262), u.load_asset(EXT + '/Materials/M_ExtSoubassement'))
fit('Plaque_Fond', CUBE, (0, -3, 281), (130, 4, 26), u.load_asset(MK + 'M_Mega_Light'))
t = spawn(u.TextRenderActor, 'Plaque_SAS_B4', (0, -6, 281), (0, -90, 0)).text_render
t.set_text(u.Text('SAS B4'))
t.set_editor_property('horizontal_alignment', u.HorizTextAligment.EHTA_CENTER)
t.set_editor_property('vertical_alignment', u.VerticalTextAligment.EVRTA_TEXT_CENTER)
t.set_world_size(22)
t.set_text_material(u.load_asset('/Engine/EngineMaterials/UnlitText'))
t.set_text_render_color(u.Color(r=12, g=14, b=16, a=255))
fit('Voyant', CUBE, (-130, -3, 182), (5, 3, 5), mat('M_ExtLedGreen'))
ic = u.load_asset(EXT + '/Intercom/eltis_intercom_-_processed_scan/StaticMeshes/eltis_intercom_-_processed_scan')
e = ic.get_bounds().box_extent
k = 29.0 / (2 * e.z)
fit('Interphone', ic.get_path_name(), (-130, -6, 140), (2 * e.x * k, 2 * e.y * k, 2 * e.z * k))

# Intérieur visible par la porte.
pad = u.load_asset(MK + 'M_Mega_Light')
fit('Int_Sol', CUBE, (0, 190, -4), (500, 300, 10), concrete)
fit('Int_Fond', CUBE, (0, 345, 150), (520, 10, 300), pad)
fit('Int_Cote_G', CUBE, (255, 190, 150), (10, 300, 300), pad)
fit('Int_Cote_D', CUBE, (-255, 190, 150), (10, 300, 300), pad)
fit('Int_Plafond', CUBE, (0, 190, 305), (520, 300, 10), pad)
for n, c_, z_ in (('Fond', (0, 339, 62), (500, 3, 124)), ('G', (249, 190, 62), (3, 300, 124)), ('D', (-249, 190, 62), (3, 300, 124))):
    fit('Int_Soubassement_' + n, CUBE, c_, z_, green_paint())
fit('Int_Bandeau', CUBE, (0, 262, 292), (220, 14, 8), lamp, shadow=False)

# Cour, clôture, lisière, ciels.
fit('Sol', CUBE, (300, 100, -10), (3400, 2900, 20), asphalt)
F = EXT + '/Fence/modular_chainlink_fence'
slots = [str(s.material_slot_name) for s in u.load_asset(F + '_double').static_materials]
for n in range(4):
    a = fit('Grille_%d' % n, F + '_double', (400 + 195 * n, 60, 125))
    for i, s in enumerate(slots):
        a.static_mesh_component.set_material(i, WIRE if 'wire' in s else mat('M_ExtFence_posts'))
    fit('Poteau_%d' % n, F + '_post', (303 + 195 * n, 60, 126), m=mat('M_ExtFence_posts'))
random.seed(4)
pine = mat('M_ExtPine')
for n in range(34):
    x, y, h = random.uniform(330, 1500), random.uniform(380, 950), random.uniform(300, 520)
    w = h * random.uniform(0.28, 0.4)
    for j, (zf, wf) in enumerate(((0.36, 1.0), (0.57, 0.76), (0.78, 0.52))):
        fit('Pin_%02d_%d' % (n, j), CONE, (x, y, h * zf), (w * wf, w * wf, h * 0.42), pine, shadow=False)
fit('Ciel_Nuit', CUBE, (900, 1500, 500), (3600, 10, 1400), mat('M_ExtSkyCour'), shadow=False)
fit('Ciel_Aube', CUBE, (900, 1490, 500), (3600, 10, 1400), dawn_sky(), shadow=False)
fit('Pluie', CUBE, (120, -700, 160), (270, 0.2, 160), mat('M_ExtRain'), shadow=False)
A['Pluie'].set_actor_scale3d(u.Vector(2.7, 0.002, 1.6))

warm, cold = (1.0, 0.84, 0.62), (0.5, 0.65, 1.0)
light(u.SpotLight, 'Projecteur', (0, -120, 278), (-80, -90, 0), 1700, 850, warm, 900, cone=(40, 78))
light(u.PointLight, 'Lampe_Mur', (0, -60, 378), (0, 0, 0), 700, 350, (1.0, 0.72, 0.4), 700, False)
light(u.SpotLight, 'Nappe_Porte', (0, 230, 230), (-24, -90, 0), 2200, 1400, (1.0, 0.9, 0.75), 1100, cone=(22, 40))
light(u.SpotLight, 'Projecteur_Groupe', (130, -560, 430), (-62, 90, 0), 1500, 800, warm, 900, cone=(24, 50))
light(u.PointLight, 'Interieur', (-60, 200, 270), (0, 0, 0), 1100, 1100, (1.0, 0.92, 0.8), 700)
light(u.PointLight, 'Lueur_Voyant', (-130, -18, 182), (0, 0, 0), 4, 4, (0.1, 1.0, 0.35), 120, False)
light(u.PointLight, 'Froid_Cour', (520, -380, 330), (0, 0, 0), 1100, 2600, cold, 900, False)
light(u.PointLight, 'Froid_Facade', (-330, -330, 380), (0, 0, 0), 700, 1500, cold, 800, False)
light(u.PointLight, 'Contre_Jour', (620, 250, 330), (0, 0, 0), 1200, 6000, (0.55, 0.72, 1.0), 1100, False)

cam = spawn(u.CameraActor, 'Camera', CAM[0], (CAM[1], CAM[2], 0))
cam.camera_component.set_field_of_view(CAM[3])
cam.camera_component.set_editor_property('constrain_aspect_ratio', True)
cam.camera_component.set_editor_property('aspect_ratio', 16.0 / 9.0)


def look(dawn, lit=True, door_open=True):
    for n, v in LIGHT.items():
        c = A[n].get_component_by_class(u.LightComponent)
        c.set_intensity(v[1 if dawn else 0])
        c.set_visibility(lit)
    A['Ciel_Nuit'].static_mesh_component.set_visibility(not dawn)
    A['Ciel_Aube'].static_mesh_component.set_visibility(dawn)
    p = A['Porte'].get_actor_location()
    A['Porte'].set_actor_location(u.Vector(DOOR_X + (190 if door_open else 0), p.y, p.z), False, False)


DOOR_X = A['Porte'].get_actor_location().x
look(False, lit=False, door_open=False)   # état au repos : éteint, sas fermé
print('LK acteurs', len(A))
if os.environ.get('EPI_SAVE') == '1':
    assert level.save_current_level()
    print('LK PASS decor sauvegarde')
    u.SystemLibrary.quit_editor()
