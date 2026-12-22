# Cour d'entrée devant B1 dans L_Night1_3D : ouverture dans le mur sud, décor avec collisions,
# joueur placé dehors. Rejouable (acteurs tagués LK_Court). Aucun Blueprint modifié.
import unreal as u, random
EXT = '/Game/LOCKDOWN/Environment/Exterior'
level = u.get_editor_subsystem(u.LevelEditorSubsystem)
actors = u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')

by = {}
for a in actors.get_all_level_actors():
    if 'LK_Court' in [str(t) for t in a.tags]:
        actors.destroy_actor(a)
    else:
        by[a.get_actor_label()] = a


def mat(n):
    return u.load_asset(EXT + '/Materials/' + n)


def tag(a, label):
    a.tags = ['LK_Court']
    a.set_actor_label(label)
    a.set_folder_path('Cour')
    return a


def spawn(cls, label, loc=(0, 0, 0), rot=(0, 0, 0)):
    return tag(actors.spawn_actor_from_class(cls, u.Vector(*loc), u.Rotator(roll=rot[2], pitch=rot[0], yaw=rot[1])), label)


def fit(label, path, center, size=None, m=None, solid=False, shadow=True, yaw=0):
    sm = u.load_asset(path)
    assert sm, path
    b = sm.get_bounds()
    e, o = b.box_extent, b.origin
    s = [1, 1, 1] if size is None else [size[i] / (2.0 * max((e.x, e.y, e.z)[i], 0.01)) for i in range(3)]
    off = u.MathLibrary.greater_greater_vector_rotator(u.Vector(o.x * s[0], o.y * s[1], o.z * s[2]), u.Rotator(roll=0, pitch=0, yaw=yaw))
    a = spawn(u.StaticMeshActor, label, (center[0] - off.x, center[1] - off.y, center[2] - off.z), (0, yaw, 0))
    c = a.static_mesh_component
    c.set_static_mesh(sm)
    a.set_actor_scale3d(u.Vector(*s))
    c.set_collision_profile_name('BlockAll' if solid else 'NoCollision')
    c.set_editor_property('cast_shadow', shadow)
    if m:
        for i in range(c.get_num_materials()):
            c.set_material(i, m)
    return a


CUBE = '/Engine/BasicShapes/Cube'
CONE = '/Engine/BasicShapes/Cone'
concrete = mat('M_ExtConcrete')
DX = 200  # centre de l'entrée
W = 180   # largeur du passage
H = 260

# Mur sud : MurS ne couvre plus que x = 400..3600, le premier tronçon est refait avec l'ouverture.
mur = by['MurS']
mur.set_actor_location(u.Vector(2000, 0, 250), False, False)
mur.set_actor_scale3d(u.Vector(32, 1.2, 5))
for n in ('K_S0_WallAstra_Straight',):
    by[n].set_actor_hidden_in_game(True)
    by[n].set_is_temporarily_hidden_in_editor(False)
    by[n].static_mesh_component.set_visibility(False)
    by[n].static_mesh_component.set_collision_profile_name('NoCollision')
g, d = DX - W / 2, DX + W / 2
fit('Mur_Entree_G', CUBE, (g / 2, 0, 250), (g, 120, 500), concrete, True)
fit('Mur_Entree_D', CUBE, ((d + 400) / 2, 0, 250), (400 - d, 120, 500), concrete, True)
fit('Mur_Linteau', CUBE, (DX, 0, (H + 500) / 2), (W, 120, 500 - H), concrete, True)
fit('Jambage_G', CUBE, (g - 8, -68, H / 2), (16, 16, H), concrete, True)
fit('Jambage_D', CUBE, (d + 8, -68, H / 2), (16, 16, H), concrete, True)
fit('Seuil', CUBE, (DX, -30, -10), (W, 60, 20), mat('M_ExtAsphalt'), True)

# MurS est invisible en jeu (les panneaux intérieurs n'ont qu'une face) : parement côté cour.
fit('Parement_G', CUBE, (650, -56, 250), (500, 12, 500), concrete)
fit('Parement_D', CUBE, (-90, -56, 250), (180, 12, 500), concrete)
fit('Parement_Haut', CUBE, (200, -62, 455), (400, 4, 90), concrete)

# Sol et façade.
fit('Sol_Cour', CUBE, (500, -910, -10), (2200, 1700, 20), mat('M_ExtAsphalt'), True)
fit('Auvent', CUBE, (DX, -100, H + 46), (260, 80, 14), concrete)
fit('Projecteur_Corps', CUBE, (DX, -112, H + 36), (44, 20, 6), mat('M_ExtLamp'), shadow=False)
fit('Plaque_Fond', CUBE, (DX, -63, H + 14), (130, 2, 24), mat('M_ExtPine'))
t = spawn(u.TextRenderActor, 'Plaque_Entree', (DX, -66, H + 14), (0, -90, 0))
tc = t.text_render
tc.set_text(u.Text('ENTRÉE B1'))
tc.set_editor_property('horizontal_alignment', u.HorizTextAligment.EHTA_CENTER)
tc.set_editor_property('vertical_alignment', u.VerticalTextAligment.EVRTA_TEXT_CENTER)
tc.set_world_size(18)
tc.set_text_material(u.load_asset('/Engine/EngineMaterials/UnlitText'))
tc.set_text_render_color(u.Color(r=215, g=220, b=225, a=255))
fit('Voyant', CUBE, (DX + 122, -63, 182), (5, 3, 5), mat('M_ExtLedGreen'))
ic = u.load_asset(EXT + '/Intercom/eltis_intercom_-_processed_scan/StaticMeshes/eltis_intercom_-_processed_scan')
e = ic.get_bounds().box_extent
k = 29.0 / (2 * e.z)
fit('Interphone', ic.get_path_name(), (DX + 122, -66, 140), (2 * e.x * k, 2 * e.y * k, 2 * e.z * k))

# Clôture des deux côtés et au fond ; des volumes invisibles arrêtent le joueur.
F = EXT + '/Fence/modular_chainlink_fence'
slots = [str(s.material_slot_name) for s in u.load_asset(F + '_double').static_materials]


def panel(label, center, yaw):
    a = fit(label, F + '_double', center, yaw=yaw)
    for i, s in enumerate(slots):
        a.static_mesh_component.set_material(i, mat('M_ExtFence_wire' if 'wire' in s else 'M_ExtFence_posts'))


X0, X1, Y0 = -150, 850, -860
for n, y in enumerate((-160, -355, -550, -745)):
    for side, x in (('D', X0), ('G', X1)):
        panel('Grille_%s%d' % (side, n), (x, y, 125), 90)
        fit('Poteau_%s%d' % (side, n), F + '_post', (x, y - 97, 126), m=mat('M_ExtFence_posts'))
for n, x in enumerate((-50, 145, 340, 535, 730)):
    panel('Grille_F%d' % n, (x, Y0, 125), 0)
for label, c, s in (('Bloc_D', (X0 - 10, -460, 200), (20, 820, 400)), ('Bloc_G', (X1 + 10, -460, 200), (20, 820, 400)),
                    ('Bloc_F', (350, Y0 - 10, 200), (1040, 20, 400))):
    b = fit(label, CUBE, c, s, solid=True, shadow=False)
    b.static_mesh_component.set_visibility(False)

# Lisière et ciel.
random.seed(4)
pine = mat('M_ExtPine')
zones = ((-900, -260, -1500, 500, 34), (960, 1600, -1500, -200, 24), (-260, 960, -1600, -1000, 20))
i = 0
for x0, x1, y0, y1, count in zones:
    for _ in range(count):
        x, y, h = random.uniform(x0, x1), random.uniform(y0, y1), random.uniform(330, 620)
        w = h * random.uniform(0.28, 0.4)
        for j, (zf, wf) in enumerate(((0.36, 1.0), (0.57, 0.76), (0.78, 0.52))):
            fit('Pin_%02d_%d' % (i, j), CONE, (x, y, h * zf), (w * wf, w * wf, h * 0.42), pine, shadow=False)
        i += 1
MEL = u.MaterialEditingLibrary
path = EXT + '/Materials/M_ExtSkyCour'
if not u.EditorAssetLibrary.does_asset_exist(path):
    m = u.AssetToolsHelpers.get_asset_tools().create_asset('M_ExtSkyCour', EXT + '/Materials', u.Material, u.MaterialFactoryNew())
    m.set_editor_property('shading_model', u.MaterialShadingModel.MSM_UNLIT)
    col = MEL.create_material_expression(m, u.MaterialExpressionConstant3Vector, -300, 0)
    col.set_editor_property('constant', u.LinearColor(0.1, 0.2, 0.38, 1))
    MEL.connect_material_property(col, '', u.MaterialProperty.MP_EMISSIVE_COLOR)
    MEL.recompile_material(m)
    u.EditorAssetLibrary.save_loaded_asset(m)
sky = mat('M_ExtSkyCour')
fit('Ciel_D', CUBE, (-1400, -700, 700), (10, 3000, 1500), sky, shadow=False)
fit('Ciel_G', CUBE, (2100, -1150, 700), (10, 2100, 1500), sky, shadow=False)
fit('Ciel_F', CUBE, (350, -2200, 700), (3500, 10, 1500), sky, shadow=False)


def light(cls, label, loc, rot, lumens, color, radius, shadow=True):
    a = spawn(cls, label, loc, rot)
    c = a.get_component_by_class(u.LightComponent)
    c.set_mobility(u.ComponentMobility.MOVABLE)
    c.set_editor_property('intensity_units', u.LightUnits.LUMENS)
    c.set_attenuation_radius(radius)
    c.set_intensity(lumens)
    c.set_light_color(u.LinearColor(*color))
    c.set_cast_shadows(shadow)
    return c


spot = light(u.SpotLight, 'Projecteur', (DX, -160, H + 30), (-68, 90, 0), 2600, (1.0, 0.84, 0.62, 1), 900)
spot.set_inner_cone_angle(28)
spot.set_outer_cone_angle(58)
light(u.PointLight, 'Lueur_Voyant', (DX + 122, -80, 182), (0, 0, 0), 4, (0.1, 1.0, 0.35, 1), 120, False)
for n, loc in enumerate(((-60, -500, 320), (760, -500, 320), (350, -800, 340))):
    light(u.PointLight, 'Froid_%d' % n, loc, (0, 0, 0), 2200, (0.4, 0.55, 1.0, 1), 800, False)

# Le joueur démarre dehors, face à l'entrée.
p = by['Joueur']
p.set_actor_location(u.Vector(DX + 80, -640, 92), False, False)
p.set_actor_rotation(u.Rotator(roll=0, pitch=0, yaw=97), False)
assert level.save_current_level()
print('LK PASS')
if not globals().get('LIVE'):
    u.SystemLibrary.quit_editor()
