# Décor du prologue dans L_Night1_3D : forêt, sentier, cour B1 reculée, façade, porte, couloir d'hôpital, repères et zones (acteurs LK_Prologue).
# Rejouable : ne recrée que LK_Prologue ; la cour (LK_Court) n'est déplacée qu'une fois (tag LK_CourReculee). Sauvegarde seulement avec PRO_SAVE=1.
import unreal as u, os, sys, math, random
L4 = next(d for d in (os.path.join(os.environ['LOCK_AUTHOR'], '..', x) for x in ('lockdown_s4', 'tests')) if os.path.exists(d + '/exit_step2.py'))
if L4 not in sys.path: sys.path.insert(0, L4)
import pathgeo as pg
exec(open(L4 + '/exit_step2.py', encoding='utf-8').read().split('# 1. Ouverture')[0].replace("if 'LK_Sortie' in", "if 'LK_Prologue' in"))
_base = spawn
exec(open(L4 + '/exit_step3.py', encoding='utf-8').read().split('# Plaques. yaw')[0].split("if 'spawn' not in globals():")[0])
_src = open(L4 + '/exit_step3.py', encoding='utf-8').read()
exec(_src[_src.index('SG, BS ='):_src.index('# Plaques. yaw')])
FO, HO = EXT + '/Forest/', '/Game/HospitalCorridor/Meshes/Objects/SM_'


def spawn(cls, label, loc, rot=(0, 0, 0), tag=None):
    a = _base(cls, label, loc, rot, 'LK_Prologue')
    a.set_actor_label('Pro_' + label)
    a.set_folder_path('Prologue')
    return a


def canal(a):      # dehors : la lune n'éclaire que le canal 1, l'intérieur du bâtiment n'est pas touché
    for c in a.get_components_by_class(u.PrimitiveComponent):
        c.set_editor_property('lighting_channels', u.LightingChannels(channel0=True, channel1=True, channel2=False))
    return a


def bp(n, label, loc, yaw=0, ext=None, **k):
    a = spawn(u.load_class(None, '/Game/Blueprints/%s.%s_C' % (n, n)), label, loc, (0, yaw, 0))
    for p, v in k.items():
        a.set_editor_property(p, v)
    if ext:
        a.get_component_by_class(u.BoxComponent).set_editor_property('box_extent', u.Vector(*ext))
    return a


# 1. La cour recule pour laisser la place au couloir.
DX, DY = 80, -1262
FIXES = ('Mur_Entree_G', 'Mur_Entree_D', 'Mur_Linteau', 'Seuil', 'Parement_G', 'Parement_D', 'Parement_Haut')
CACHES = ('Jambage_G', 'Jambage_D', 'Auvent', 'Plaque_Fond', 'Plaque_Entree', 'Ciel_D', 'Ciel_G', 'Ciel_F', 'Grille_F2', 'Projecteur_Corps')
for n, a in by.items():
    tags = [str(t) for t in a.tags]
    if ('LK_Court' in tags or n == 'Joueur') and 'LK_CourReculee' not in tags and n not in FIXES:
        p = a.get_actor_location()
        a.set_actor_location(u.Vector(p.x + DX, p.y + DY, p.z), False, False)
        a.tags = tags + ['LK_CourReculee']
    if 'LK_Court' in tags and (n in CACHES or n.startswith('Pin_')):
        for c in a.get_components_by_class(u.PrimitiveComponent):
            c.set_visibility(False)
            c.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
YF = -1322                         # face extérieure de la façade
CX0, CX1, CY0 = -70, 930, YF - 800   # clôture
s = by['Sol_Cour']
s.set_actor_location(u.Vector((CX0 + CX1) / 2, (YF + CY0) / 2, -8.5), False, False)
s.set_actor_scale3d(u.Vector((CX1 - CX0 + 40) / 100, (YF - CY0) / 100, .2))
b = by['Bloc_F']                   # portail ouvert au milieu
GX0, GX1 = 322, 518
b.set_actor_location(u.Vector((CX0 - 20 + GX0) / 2, CY0 - 10, 200), False, False)
b.set_actor_scale3d(u.Vector((GX0 - CX0 + 20) / 100, .2, 4))
box('Bloc_Portail_E', (GX1, CX1 + 20), (CY0 - 20, CY0), (0, 400), visible=False, shadow=False)
FE = EXT + '/Fence/modular_chainlink_fence'
for x in (GX0, GX1):
    canal(fit('Portail_Poteau_%d' % x, FE + '_post', (x, CY0, 126), m=mat('M_ExtFence_posts')))
q = canal(fit('Portail_Vantail', FE + '_double', (GX1 - 6, CY0 - 97, 125), yaw=96))
for i, sl in enumerate(q.static_mesh_component.static_mesh.static_materials):
    q.static_mesh_component.set_material(i, mat('M_ExtFence_wire' if 'wire' in str(sl.material_slot_name) else 'M_ExtFence_posts'))

# 2. Façade : 60 cm, ouverture de 118 cm au droit de la porte.
PX, OW = 280, 59
for n, x, z in (('G', (-3600, PX - OW), (0, 520)), ('D', (PX + OW, 8400), (0, 520)), ('Linteau', (PX - OW, PX + OW), (220, 520))):
    canal(box('Facade_' + n, x, (YF, YF + 60), z, concrete))
canal(box('Facade_Socle_G', (-3600, PX - OW - 20), (YF - 5, YF), (0, 38), mat('M_ExtSoubassement'), False))
canal(box('Facade_Socle_D', (PX + OW + 20, 8400), (YF - 5, YF), (0, 38), mat('M_ExtSoubassement'), False))
canal(box('Facade_Couronnement', (-3600, 8400), (YF - 8, YF + 60), (520, 532), steel, False))
box('Seuil', (PX - OW, PX + OW), (YF, YF + 62), (-20, 1), concrete)

# 3. Couloir d'hôpital : module du pack, ouvert aux deux bouts. module (mx, my) -> monde (300 + mx, -1042 + my).
OX, OY = 300, -1042
w = lambda x, y, z: (OX + x, OY + y, z)


def pose(label, path, loc, yaw=0, solid=False, k=1, **kw):
    a = spawn(u.StaticMeshActor, label, loc, (0, yaw, 0))
    c = a.static_mesh_component
    c.set_static_mesh(u.load_asset(path))
    c.set_collision_profile_name('BlockAll' if solid else 'NoCollision')
    a.set_actor_scale3d(u.Vector(k, k, k))
    return a


HE = '/Game/HospitalCorridor/Meshes/Environment/SM_'
pose('Couloir', '/Game/LOCKDOWN/Environment/Hospital/SM_Couloir_B1', w(0, 0, 0), solid=True)
pose('Couloir_Moulures', HE + 'HospitalConers', w(0, 0, 0))
pose('Couloir_Lino', HE + 'linoleumPatches', w(0, 0, 0))
box('Couloir_Sol', (-60, 820), (YF + 60, -60), (-22, -2), concrete)
pose('Porte_Cadre', HO + 'HospitalDoor_02_Frame', (PX, YF + 70, 0))
bp('BP_PrologueDoor', 'Porte', (PX - 48, YF + 70, 0))
for i, (mx, my, yaw, d) in enumerate(((-268, -100, 90, '01'), (-268, 320, 90, '02'), (-268, 460, 90, '01'), (120, -211, 0, '01'))):   # portes condamnées
    x, y, _ = w(mx, my, 0)
    r = math.radians(yaw)
    pose('Niche_Cadre_%d' % i, HO + 'HospitalDoor_%s_Frame' % d, (x, y, 0), yaw)
    pose('Niche_Porte_%d' % i, HO + 'HospitalDoor_' + d, (x - 48 * math.cos(r), y - 48 * math.sin(r), 0), yaw, solid=True)
wall = mat('/Game/LOCKDOWN/Environment/Hospital/MI_Hopital_Mur')
x, y, _ = w(420, 420, 0)            # aile latérale : double porte fermée
pose('Aile_Cadre', HO + 'HospitalDoor_04_Frame', (x, y, 0), 90)
pose('Aile_Vitre', HO + 'HospitalDoor_04_Frame_Glass', (x, y, 0), 90)
for n, s_ in (('A', -88), ('B', 88)):
    pose('Aile_Porte_' + n, HO + 'HospitalDoor_04_' + n, (x, y + s_, 0), 90)
box('Aile_Bloc', (x - 8, x + 8), (y - 140, y + 140), (0, 340), visible=False, shadow=False)
box('Aile_Haut', (x - 6, x + 6), (y - 140, y + 140), (219, 360), wall, False)
box('Aile_Fond', (x + 60, x + 70), (y - 200, y + 200), (0, 360), wall, False)
x, y, _ = w(212, 100, 0)            # baie intérieure : pavés de verre
for i in range(3):
    pose('Paves_%d' % i, '/Game/HospitalCorridor/Meshes/Trims/SM_GlassWalll_01', (x, y - 80 + i * 80, 100), 90)
box('Baie_Fond', (x + 12, x + 20), (y - 130, y + 130), (0, 360), wall)
box('Imposte', (OX - 260, OX + 220), (YF + 60, YF + 66), (222, 360), concrete, False)
fit('Radiateur', HO + 'Radiator_03', w(-231, 130, 140), yaw=-90)
fit('Banc', HO + 'HospitalBench_01', w(-205, 760, 61), solid=True, yaw=-90)
pose('Extincteur', HO + 'FireExtinguisher_01', w(26, 720, 70), 90)
plate('Plaque_Poste', (OX + 112, OY + 558, 188), -90, 'POSTE', 128, 44, 32, 'droite', lumens=500, texte='M_ExtPlaqueTexteNet')
light(u.PointLight, 'Embrasure', (PX, YF + 14, 170), None, 90, (1, .9, .75), 160, False)
light(u.PointLight, 'Aile_Lum', w(330, 420, 300), None, 260, (.86, 1, .92), 500, False)
for i, (mx, my, lu) in enumerate(((-20, 0, 900), (-20, 380, 700), (-100, 780, 1000))):
    a = pose('Plafonnier_%d' % i, HO + 'HospitalLamps_01_D01', w(mx, my, 356))
    a.set_actor_rotation(u.Rotator(pitch=0, yaw=0, roll=180), False)
    fit('Plafonnier_Verre_%d' % i, CUBE, w(mx, my, 347), (62, 62, 1.5), mat('M_ExtLampNuit'), shadow=False)
    light(u.PointLight, 'Plafonnier_Lum_%d' % i, w(mx, my, 320), None, lu, (.86, 1, .92), 750, i == 1)

# 4. Entrée B1 : auvent en tôle, plaque, projecteur, interphone.
sh = u.load_asset(EXT + '/Shelter/corrugated_metal_shelter/StaticMeshes/corrugated_metal_shelter')
e = sh.get_bounds().box_extent
K = .31
canal(fit('Auvent_Tole', sh.get_path_name(), (PX, YF - e.y * K - 2, e.z * K - 2), (2 * e.x * .42, 2 * e.y * K, 2 * e.z * K), yaw=180))
plate('Plaque_Entree', (PX, YF - 2, 246), -90, 'ENTRÉE B1', 176, 40, 32, lumens=4200, texte='M_ExtPlaqueTexteNet')
v = bp('BP_Intercom', 'Interphone', (380, YF - 6, 140)).get_component_by_class(u.PointLightComponent)
v.set_intensity(1500.0)      # halo visible malgré le projecteur
for n in ('Interphone', 'Voyant', 'Lueur_Voyant'):
    p = by[n].get_actor_location()
    if 'LK_CourReculee2' not in [str(t) for t in by[n].tags]:
        by[n].set_actor_location(u.Vector(p.x - 22, p.y, p.z), False, False)
        by[n].tags = list(by[n].tags) + ['LK_CourReculee2']
by['Voyant'].static_mesh_component.set_material(0, mat('/Game/LOCKDOWN/Materials/M_Gray'))     # la couleur vient de BP_Intercom : orange, puis vert
by['Lueur_Voyant'].get_component_by_class(u.LightComponent).set_visibility(False)
for i, (x, y) in enumerate(((481, YF - 28), (40, YF - 41), (481, YF - 519), (40, YF - 519))):     # pieds de l'auvent
    box('Pied_%d' % i, (x - 8, x + 8), (y - 8, y + 8), (0, 235), visible=False, shadow=False)
by['Projecteur'].set_actor_location(u.Vector(PX, YF - 150, 262), False, False)

# 5. Sol, mur d'enceinte et limites du sentier.
canal(box('Sol_Foret', (-3600, 8400), (-23400, pg.Y1_), (-20, 0), mat(FO + 'Materials/M_Foret_Sol')))
canal(box('Enceinte', (1120, 8400), (-2760, -2736), (0, 330), concrete))
canal(box('Enceinte_Chaperon', (1112, 8400), (-2768, -2728), (330, 340), steel, False))
S = pg.S


def norm(i):
    a, b_ = S[max(0, i - 1)], S[min(len(S) - 1, i + 1)]
    d = math.dist(a, b_)
    return (a[1] - b_[1]) / d, (b_[0] - a[0]) / d


st = 5
for sd in (-1, 1):
    P = [(S[i][0] + sd * 360 * norm(i)[0], S[i][1] + sd * 360 * norm(i)[1]) for i in list(range(0, len(S), st)) + [len(S) - 1]]
    for i, (a, b_) in enumerate(zip(P, P[1:])):
        d = math.dist(a, b_)
        if d > 1:
            c = fit('Limite_%s%d' % ('GD'[sd > 0], i), CUBE, ((a[0] + b_[0]) / 2, (a[1] + b_[1]) / 2, 200), (d + 24, 20, 400), solid=True, yaw=math.degrees(math.atan2(b_[1] - a[1], b_[0] - a[0])), shadow=False, visible=False)
box('Limite_Depart', (S[0][0] - 380, S[0][0] + 380), (S[0][1] - 320, S[0][1] - 300), (0, 400), visible=False, shadow=False)

# 6. Végétation en instances.
SDS = u.get_engine_subsystem(u.SubobjectDataSubsystem)
rng = random.Random(11)


def nuage(label, path, X, cull=0, shadow=True):
    a = spawn(u.Actor, label, (0, 0, 0))
    root = SDS.k2_gather_subobject_data_for_instance(a)[0]
    h, _ = SDS.add_new_subobject(u.AddNewSubobjectParams(parent_handle=root, new_class=u.HierarchicalInstancedStaticMeshComponent, blueprint_context=None))
    c = a.get_component_by_class(u.HierarchicalInstancedStaticMeshComponent)
    assert c, label
    c.set_static_mesh(u.load_asset(path))
    c.set_collision_profile_name('NoCollision')
    c.set_editor_property('cast_shadow', shadow)
    if cull:
        c.set_cull_distances(int(cull * .7), cull)
    c.add_instances([u.Transform(location=u.Vector(x_, y_, z_), rotation=u.Rotator(pitch=0, yaw=r_, roll=0), scale=u.Vector(k_, k_, k_ * v_)) for x_, y_, z_, r_, k_, v_ in X], False, True)
    canal(a)
    print('LK nuage', label, c.get_instance_count())


grid = {}
for x, y in S:
    grid.setdefault((int(x // 400), int(y // 400)), []).append((x, y))


def dist(x, y, m=2):
    gx, gy = int(x // 400), int(y // 400)
    return min((math.dist((x, y), p) for i in range(-m, m + 1) for j in range(-m, m + 1) for p in grid.get((gx + i, gy + j), ())), default=9999)


def libre(x, y, r):     # hors de la cour, de la façade et de l'enceinte
    if abs(x - 4180) < 420 and -19700 < y < -17850:
        return False
    return not (y > CY0 - 120 - r and -200 - r < x < 1080 + r) and y < YF - 60 - r and not (1080 - r < x < 8440 and -2790 - r < y < -2700 + r)


T_, seen = {n: [] for n in 'ABCD'}, {}
for _ in range(26000):
    i = rng.randrange(len(S))
    off = 420 + 2100 * rng.random() ** 1.5
    n = norm(i)
    sd = rng.choice((-1, 1))
    x, y = S[i][0] + sd * off * n[0] + rng.uniform(-200, 200), S[i][1] + sd * off * n[1] + rng.uniform(-200, 200)
    if i < 12:
        y -= rng.uniform(0, 2200)
    if not (pg.X0 + 100 < x < pg.X1 - 100 and pg.Y0_ + 100 < y) or dist(x, y, 1) < 410 or not libre(x, y, 90):
        continue
    d = min(dist(x, y), 2500)
    r = 250 if d < 900 else 330
    k = (int(x // 350), int(y // 350))
    if any(math.dist((x, y), p) < r for a in range(-1, 2) for b_ in range(-1, 2) for p in seen.get((k[0] + a, k[1] + b_), ())):
        continue
    seen.setdefault(k, []).append((x, y))
    t = rng.choices('ABCD', (3, 4, 3, 3) if d < 800 else (4, 3, 1, 4))[0]
    T_[t].append((x, y, -6, rng.uniform(0, 360), rng.uniform(.8, 1.25), rng.uniform(.95, 1.2)))
T_['A'] += [(4690 + 70 * i, -17400 + 340 * i, -6, 120 * i, 1.25, 1.1) for i in range(4)]     # masquent la façade vue du départ
for t, X in T_.items():
    nuage('Pins_' + t, FO + 'Pin_%s/StaticMeshes/Pin_%s' % (t, t), X)
G_ = {'Fine': [], 'Haute': []}
for _ in range(9000):
    i = rng.randrange(len(S))
    n = norm(i)
    off = 130 + 900 * rng.random() ** 1.7
    sd = rng.choice((-1, 1))
    x, y = S[i][0] + sd * off * n[0] + rng.uniform(-40, 40), S[i][1] + sd * off * n[1] + rng.uniform(-40, 40)
    if dist(x, y, 1) > 125 + rng.uniform(0, 60) and not (y > CY0 - 10 and CX0 - 20 < x < CX1 + 20) and y < YF - 12:
        G_[rng.choice(('Fine', 'Fine', 'Haute'))].append((x, y, -2, rng.uniform(0, 360), rng.uniform(.6, 1.3), rng.uniform(.8, 1.2)))
for t, X in G_.items():
    nuage('Herbes_' + t, FO + 'Herbe_%s/StaticMeshes/Herbe_%s' % (t, t), X, 4200, False)
R_ = {'A': [], 'B': []}
for _ in range(150):
    i = rng.randrange(len(S))
    n = norm(i)
    off = rng.choice((-1, 1)) * rng.uniform(230, 900)
    x, y = S[i][0] + off * n[0], S[i][1] + off * n[1]
    if dist(x, y, 1) > 225 and libre(x, y, 60):
        R_[rng.choice('AB')].append((x, y, -8, rng.uniform(0, 360), rng.uniform(.5, 1.6), 1))
for t, X in R_.items():
    nuage('Rochers_' + t, FO + 'Rocher_%s/StaticMeshes/Rocher_%s' % (t, t), X)

# 7. Ciel et lune.
sky = mat('M_ExtSkyCour')
ZH = 3600
for n, c, d in (('S', (2400, -23400, ZH / 2), (13000, 10, ZH)), ('O', (-3600, -11500, ZH / 2), (10, 24000, ZH)), ('E', (8400, -11500, ZH / 2), (10, 24000, ZH)),
                ('N', (2400, -700, ZH / 2 + 510), (13000, 10, ZH)), ('Haut', (2400, -11500, ZH), (13000, 24000, 10))):
    fit('Ciel_' + n, CUBE, c, d, sky, shadow=False)
a = spawn(u.DirectionalLight, 'Lune', (4200, -19000, 1500), (-38, 62, 0))
c = a.get_component_by_class(u.DirectionalLightComponent)
c.set_mobility(u.ComponentMobility.MOVABLE)
c.set_intensity(float(os.environ.get('LUNE', '13')))
c.set_light_color(u.LinearColor(.55, .7, 1, 1))
c.set_editor_property('lighting_channels', u.LightingChannels(channel0=False, channel1=True, channel2=False))
c.set_editor_property('dynamic_shadow_distance_movable_light', 8000.0)
c.set_editor_property('atmosphere_sun_light', False)
c.set_editor_property('shadow_amount', .62)     # ombres de lune adoucies : le sous-bois reste lisible

# 8. Balises du chemin et plaque de départ.
bois = mat(FO + 'Materials/M_Foret_Ecorce')
L_ = [0]
for a, b_ in zip(S, S[1:]):
    L_.append(L_[-1] + math.dist(a, b_))
for k, m in enumerate(range(1900, 21000, 1900)):
    i = next(j for j, v in enumerate(L_) if v >= m)
    n = norm(i)
    sd = -1 if k % 2 else 1
    x, y = S[i][0] + sd * 215 * n[0], S[i][1] + sd * 215 * n[1]
    canal(fit('Balise_%d' % k, '/Engine/BasicShapes/Cylinder', (x, y, 85), (14, 14, 170), bois))
    canal(fit('Balise_Capot_%d' % k, CUBE, (x, y, 176), (26, 26, 4), steel))
    fit('Balise_Verre_%d' % k, CUBE, (x, y, 166), (16, 16, 14), mat('M_ExtLampNuit'), shadow=False)
    light(u.PointLight, 'Balise_Lum_%d' % k, (x - sd * 30 * n[0], y - sd * 30 * n[1], 172), None, 2400, (1, .74, .42), 1100, False)
QX, QY = 4180, -18160
for s_ in (-1, 1):
    canal(fit('Plaque_Pied_%d' % s_, '/Engine/BasicShapes/Cylinder', (QX + s_ * 95, QY + 9, 90), (9, 9, 180), steel))
plate('Plaque_Sentier', (QX, QY, 158), -90, 'ENTRÉE B1', 250, 46, 32, 'droite', lumens=6000, texte='M_ExtPlaqueTexteNet')

# 9. Repères de jeu. Départ d'origine ; `marche_step1.py`, à relancer ensuite, l'avance à 30 s de l'interphone.
bp('BP_PrologueStart', 'Depart', (S[0][0], S[0][1], 92), 90)
bp('BP_SeqZone', 'Zone_Radio', (820, -3040, 150), ext=(200, 420, 150), EventName='RadioForet')
bp('BP_SeqZone', 'Zone_Poste', (210, 420, 150), ext=(170, 200, 150), EventName='Poste')
print('LK sentier', round(L_[-1]), 'cm')
if os.environ.get('PRO_SAVE') == '1':
    assert level.save_current_level()
    print('LK PASS pro_step2')
    u.SystemLibrary.quit_editor()
