# Trajet B4 -> cour de service dans L_Night1_3D (spec 22) : ouverture, sols, murs, auvent, clôture, collisions.
# Rejouable : ne recrée que les acteurs tagués LK_Sortie. Aucun Blueprint. Sauvegarde seulement avec EXIT_SAVE=1.
import unreal as u, random, os
EXT = '/Game/LOCKDOWN/Environment/Exterior'
MK = '/Game/LOCKDOWN/Environment/Megakit/'
level = u.get_editor_subsystem(u.LevelEditorSubsystem)
actors = u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
by = {}
for a in actors.get_all_level_actors():
    if 'LK_Sortie' in [str(t) for t in a.tags]:
        actors.destroy_actor(a)
    else:
        by[a.get_actor_label()] = a


def mat(n):
    m = u.load_asset(n if n.startswith('/') else EXT + '/Materials/' + n)
    assert m, n
    return m


def spawn(cls, label, loc, rot=(0, 0, 0), tag='LK_Sortie'):
    a = actors.spawn_actor_from_class(cls, u.Vector(*loc), u.Rotator(pitch=rot[0], yaw=rot[1], roll=rot[2]))
    a.tags = [tag]
    a.set_actor_label('Sortie_' + label)
    a.set_folder_path('Sortie_B4')
    return a


def fit(label, path, center, size=None, m=None, solid=False, yaw=0, shadow=True, visible=True):
    """Pose un maillage, centre de sa boîte en `center`, taille `size` avant rotation."""
    sm = u.load_asset(path)
    assert sm, path
    b = sm.get_bounds()
    e, o = b.box_extent, b.origin
    s = [1, 1, 1] if size is None else [size[i] / (2.0 * max((e.x, e.y, e.z)[i], 0.01)) for i in range(3)]
    off = u.MathLibrary.greater_greater_vector_rotator(u.Vector(o.x * s[0], o.y * s[1], o.z * s[2]), u.Rotator(pitch=0, yaw=yaw, roll=0))
    a = spawn(u.StaticMeshActor, label, (center[0] - off.x, center[1] - off.y, center[2] - off.z), (0, yaw, 0))
    c = a.static_mesh_component
    c.set_static_mesh(sm)
    a.set_actor_scale3d(u.Vector(*s))
    c.set_collision_profile_name('BlockAll' if solid else 'NoCollision')
    c.set_editor_property('cast_shadow', shadow)
    c.set_visibility(visible)
    for i in range(c.get_num_materials() if m else 0):
        c.set_material(i, m)
    return a


def box(label, x, y, z, m=None, solid=True, **k):
    """Cube donné par ses bornes (x0,x1), (y0,y1), (z0,z1)."""
    return fit(label, CUBE, [(p[0] + p[1]) / 2 for p in (x, y, z)], [p[1] - p[0] for p in (x, y, z)], m, solid, **k)


CUBE, CONE = '/Engine/BasicShapes/Cube', '/Engine/BasicShapes/Cone'
concrete, asphalt, steel = mat('M_ExtConcrete'), mat('M_ExtAsphalt'), mat('M_ExtFence_posts')
XL, XR = 2811, 2991            # bords de l'ouverture (180 cm)
XC = (XL + XR) / 2.0
Y0, Y1, Y2 = 2460, 3060, 3900  # façade, entrée de la cour, fond de la cour
WX, FX = 3071, 2731            # mur béton (à gauche en sortant), grillage (à droite)
CX0, CX1 = 2300, 3500          # largeur de la cour

# 1. Ouverture dans le mur nord : MurN (collision, invisible) est raccourci, le reste est refait autour du passage.
n = by['MurN']
n.set_actor_location(u.Vector(XL / 2.0, 2400, 250), False, False)
n.set_actor_scale3d(u.Vector(XL / 100.0, 1.2, 5))
box('Bloc_MurN_Est', (XR, 3600), (2340, 2460), (0, 500), visible=False, shadow=False)
box('Bloc_Linteau', (XL, XR), (2340, 2460), (262, 500), visible=False, shadow=False)
p = by['K_N7_WallAstra_Straight']      # panneau 2800..3200, remplacé par sa partie est
p.static_mesh_component.set_visibility(False)
p.set_actor_hidden_in_game(True)
q = spawn(u.StaticMeshActor, 'Panneau_Est', ((XR + 3200) / 2.0, 2184, 0), (0, -90, 0))
q.static_mesh_component.set_static_mesh(p.static_mesh_component.static_mesh)
q.static_mesh_component.set_collision_profile_name('NoCollision')
q.set_actor_scale3d(u.Vector(1, (3200 - XR) / 400.0, 1))
box('Cadre_O', (XL - 12, XL), (2330, 2472), (0, 262), concrete, False)
box('Cadre_E', (XR, XR + 12), (2330, 2472), (0, 262), concrete, False)
box('Cadre_H', (XL - 12, XR + 12), (2330, 2472), (262, 304), concrete, False)
box('Seuil', (XL - 12, XR + 12), (2399, 2462), (-20, 0), asphalt)
for l, px in (('Deco_B4_Panneau_Danger', 2700), ('Deco_B4_Panneau_Acces', 3080)):   # dégagés du cadre
    a = by[l]
    a.set_actor_location(u.Vector(px, a.get_actor_location().y, 175), False, False)

# 2. Façade côté cour.
box('Facade_O', (1700, XL - 12), (Y0, Y0 + 12), (0, 500), concrete)
box('Facade_E', (XR + 12, 3700), (Y0, Y0 + 12), (0, 500), concrete)
box('Facade_H', (XL - 12, XR + 12), (Y0, Y0 + 12), (304, 500), concrete, False)

# 3. Sol continu, sans marche.
box('Sol', (1700, 4100), (Y0 + 2, 4300), (-20, 0), asphalt)

# 4. Passage : béton d'un côté, grillage de l'autre.
box('Mur_Passage', (WX, WX + 20), (Y0 + 12, Y1), (0, 300), concrete)
box('Mur_Cour_S', (WX, CX1), (Y1 - 20, Y1), (0, 300), concrete)
F = EXT + '/Fence/modular_chainlink_fence'
slots = [str(s.material_slot_name) for s in u.load_asset(F + '_double').static_materials]


def fence(label, x, y, yaw):
    a = fit('Grille_' + label, F + '_double', (x, y, 125), yaw=yaw)
    for i, s in enumerate(slots):
        a.static_mesh_component.set_material(i, mat('M_ExtFence_wire' if 'wire' in s else 'M_ExtFence_posts'))


def post(label, x, y):
    fit('Poteau_' + label, F + '_post', (x, y, 126), m=steel)


for i in range(3):
    fence('P%d' % i, FX, Y0 + 12 + 97.5 + 195 * i, 90)
    post('P%d' % i, FX, Y0 + 12 + 195 * (i + 1))
for i in range(2):
    fence('S%d' % i, FX - 97.5 - 195 * i, Y1, 0)
    post('S%d' % i, FX - 195 * (i + 1), Y1)
for i in range(4):
    for s, x in (('O', CX0), ('E', CX1)):
        fence('%s%d' % (s, i), x, Y1 + 97.5 + 195 * i, 90)
        post('%s%d' % (s, i), x, Y1 + 195 * (i + 1))
for i in range(6):
    fence('N%d' % i, CX0 + 97.5 + 195 * i, Y2, 0)
# Arrivée : mur bas en béton dans l'axe du passage.
box('Mur_Arrivee', (XC - 260, XC + 260), (Y2 - 60, Y2 - 40), (0, 330), concrete)

# 5. Limites invisibles : le joueur ne sort ni du passage ni de la cour.
for l, x, y in (('Passage', (FX - 24, FX - 4), (Y0, Y1)), ('Sud', (CX0, FX - 4), (Y1 + 4, Y1 + 24)), ('Ouest', (CX0 - 24, CX0 - 4), (Y1, Y2)),
                ('Est', (CX1 + 4, CX1 + 24), (Y1 - 20, Y2)), ('Nord', (CX0 - 24, CX1 + 24), (Y2 + 4, Y2 + 24))):
    box('Limite_' + l, x, y, (0, 450), visible=False, shadow=False)

# 6. Auvent importé, sans collision ; ses supports sont hors du passage.
K = float(os.environ.get('SHELTER_K', '0.24'))
sh = u.load_asset(EXT + '/Shelter/corrugated_metal_shelter/StaticMeshes/corrugated_metal_shelter')
e = sh.get_bounds().box_extent
SY = float(os.environ.get('SHELTER_YAW', '0'))
fit('Auvent', sh.get_path_name(), (XC, Y0 + 14 + e.y * K, e.z * K - 2), (2 * e.x * K, 2 * e.y * K, 2 * e.z * K), yaw=SY)

# Pieds de l'auvent : seuls obstacles pleins, 242 cm libres entre eux (positions lues dans le GLB, K = 0,24).
for i, (x, y) in enumerate(((2786, 2482), (3038, 2492), (2786, 2862), (3038, 2862))):
    box('Pied_%d' % i, (x - 6, x + 6), (y - 6, y + 6), (0, 235), visible=False, shadow=False)

# 7. Lisière et ciel.
random.seed(7)
pine = mat('M_ExtPine')
i = 0
for x0, x1, y0, y1, count in ((1500, 2230, 2650, 4300, 26), (3600, 4300, 2650, 4300, 22), (2200, 3700, 4020, 4500, 22)):
    for _ in range(count):
        x, y, h = random.uniform(x0, x1), random.uniform(y0, y1), random.uniform(330, 620)
        w = h * random.uniform(0.28, 0.4)
        for j, (zf, wf) in enumerate(((0.36, 1.0), (0.57, 0.76), (0.78, 0.52))):
            fit('Pin_%02d_%d' % (i, j), CONE, (x, y, h * zf), (w * wf, w * wf, h * 0.42), pine, shadow=False)
        i += 1
sky = mat('M_ExtSkyCour')
box('Ciel_N', (900, 5000), (5000, 5010), (-50, 1450), sky, False, shadow=False)
box('Ciel_O', (1000, 1010), (2300, 5000), (-50, 1450), sky, False, shadow=False)
box('Ciel_E', (4900, 4910), (2300, 5000), (-50, 1450), sky, False, shadow=False)

# Ciel au-dessus du toit : plan simple face, invisible depuis l'entrée B1.
if not sky.get_editor_property('two_sided'):
    r = u.MathLibrary.make_rot_from_z(u.Vector(0, 1, 0))
    a = spawn(u.StaticMeshActor, 'Ciel_S', (2950, 2300, 985), (r.pitch, r.yaw, r.roll))
    c = a.static_mesh_component
    c.set_static_mesh(u.load_asset('/Engine/BasicShapes/Plane'))
    b = u.MathLibrary.get_forward_vector(r)
    a.set_actor_scale3d(u.Vector(39, 9.6, 1) if abs(b.x) > .5 else u.Vector(9.6, 39, 1))
    c.set_collision_profile_name('NoCollision')
    c.set_editor_property('cast_shadow', False)
    c.set_material(0, sky)
print('LK ciel deux faces', sky.get_editor_property('two_sided'))

# 8. Chariot de B4 et sa batterie, ensemble, contre le mur est.
tr, ba = by['Deco_Chariot_B4'], by['Batterie_B4']
d = 3500 - tr.get_actor_location().x
if abs(d) > 1:
    for a in (tr, ba):
        l = a.get_actor_location()
        a.set_actor_location(u.Vector(l.x + d, l.y, l.z), False, False)
print('LK chariot decale de', round(d))
if os.environ.get('EXIT_SAVE') == '1':
    assert level.save_current_level()
    print('LK PASS exit_step2')
    u.SystemLibrary.quit_editor()
