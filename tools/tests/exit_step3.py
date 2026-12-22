# Trajet B4 -> cour : plaques et éclairage (acteurs LK_Sortie_Sig). Rejouable. Sauvegarde seulement avec EXIT_SAVE=1.
import unreal as u, os
if 'spawn' not in globals():
    L4 = next(d for d in (os.path.join(os.environ['LOCK_AUTHOR'], '..', x) for x in ('lockdown_s4', 'tests')) if os.path.exists(d + '/exit_step2.py'))
    exec(open(L4 + '/exit_step2.py', encoding='utf-8').read().split('# 1. Ouverture')[0].replace("if 'LK_Sortie' in", "if 'LK_Sortie_Sig' in"))
_sp = spawn


def spawn(cls, label, loc, rot=(0, 0, 0)):
    return _sp(cls, label, loc, rot, 'LK_Sortie_Sig')


SG, BS = EXT + '/Signs/', '/Engine/BasicShapes/'
lamp_m, tole_m, encre_m = mat('M_ExtLampNuit'), mat(SG + 'M_ExtPlaque'), mat(SG + 'M_ExtPlaqueEncre')


def plate(label, pos, yaw, text, w, h, size, arrow=None, lumens=900, applique=True, texte='M_ExtPlaqueTexte'):
    """Plaque en tôle usée, lisible depuis la direction `yaw` : rebord, pattes, vis, lettres effacées, applique.
    Flèche faite de barres : la police n'a pas ces glyphes."""
    R = u.Rotator(pitch=0, yaw=yaw, roll=0)
    n, r = u.MathLibrary.get_forward_vector(R), u.MathLibrary.get_right_vector(R)
    P = lambda side, up, o: (pos[0] - r.x * side + n.x * o, pos[1] - r.y * side + n.y * o, pos[2] + up)   # side > 0 : droite du lecteur

    def part(nm, mesh, c, dims, m, roll=0, shadow=True):
        a = spawn(u.StaticMeshActor, label + '_' + nm, c, (0, yaw, roll))
        k = a.static_mesh_component
        k.set_static_mesh(u.load_asset(BS + mesh))
        a.set_actor_scale3d(u.Vector(*[s / 100.0 for s in dims]))
        k.set_collision_profile_name('NoCollision')
        k.set_material(0, m)
        k.set_editor_property('cast_shadow', shadow)

    part('Tole', 'Cube', P(0, 0, 3), (1.2, w, h), tole_m)
    for s in (-1, 1):
        part('Patte%d' % s, 'Cube', P(s * w * .3, 0, 0), (5, 5, h * .7), steel)
    for nm, sd, up, sw, sh in (('H', 0, h / 2, w + 2, 1.8), ('B', 0, -h / 2, w + 2, 1.8), ('G', -w / 2, 0, 1.8, h), ('D', w / 2, 0, 1.8, h)):
        part('Bord' + nm, 'Cube', P(sd, up, 3.4), (2.8, sw, sh), tole_m)
    v = min(3, h * .09)
    for i, (sx, sy) in enumerate(((-1, 1), (1, 1), (-1, -1), (1, -1))):
        part('Vis%d' % i, 'Sphere', P(sx * (w / 2 - w * .037), sy * (h / 2 - h * .148), 3.6), (1.6, v, v), steel)
    t = spawn(u.TextRenderActor, label + '_Texte', P(-h * .5 if arrow else 0, 0, 3.8), (0, yaw, 0)).text_render
    t.set_text(u.Text(text))
    t.set_editor_property('horizontal_alignment', u.HorizTextAligment.EHTA_CENTER)
    t.set_editor_property('vertical_alignment', u.VerticalTextAligment.EVRTA_TEXT_CENTER)
    t.set_font(u.load_asset('/Engine/EngineFonts/RobotoDistanceField'))
    t.set_text_material(u.load_asset(SG + texte))
    t.set_world_size(size)
    t.set_x_scale(.86)
    if arrow:
        s, L, th = w / 2 - h * .72, h * .74, size * .13
        bars = {'droite': ((0, 0, L, 0), (L * .32, L * .16, L * .5, -45), (L * .32, -L * .16, L * .5, 45)),
                'haut': ((0, 0, L, 90), (-L * .16, L * .32, L * .5, 45), (L * .16, L * .32, L * .5, -45))}[arrow]
        for i, (dx, dy, ln, rl) in enumerate(bars):
            part('Fleche%d' % i, 'Cube', P(s + dx, dy, 3.75), (.3, ln, th), encre_m, rl, False)
    if applique:
        part('Applique_Bras', 'Cube', P(0, h / 2 + 13, 8), (18, 3, 3), steel)
        part('Applique_Capot', 'Cube', P(0, h / 2 + 14, 19), (12, 46, 4), steel)
        part('Applique_Tube', 'Cube', P(0, h / 2 + 11.4, 19), (6, 40, 1.6), lamp_m, shadow=False)
    if lumens:
        q = P(0, h / 2 + 10, 20)
        c = light(u.RectLight, label + '_Lum', q, None, lumens, (1, .82, .58), 260, False, look=P(0, -h * .1, 3))
        c.set_editor_property('source_width', w * .7)
        c.set_editor_property('source_height', 6)


def light(cls, label, loc, rot, lumens, color, radius, shadow=True, cone=None, look=None):
    if look is not None:
        r = u.MathLibrary.find_look_at_rotation(u.Vector(*loc), u.Vector(*look))
        rot = (r.pitch, r.yaw, 0)
    a = spawn(cls, label, loc, rot or (0, 0, 0))
    c = a.get_component_by_class(u.LightComponent)
    c.set_mobility(u.ComponentMobility.MOVABLE)
    c.set_editor_property('intensity_units', u.LightUnits.LUMENS)
    c.set_attenuation_radius(radius)
    c.set_intensity(lumens)
    c.set_light_color(u.LinearColor(*color, 1))
    c.set_cast_shadows(shadow)
    if cone:
        c.set_inner_cone_angle(cone[0])
        c.set_outer_cone_angle(cone[1])
    return c


# Plaques. yaw = direction vers laquelle la plaque est tournée.
plate('Plaque_B3', (3532, 600, 235), 180, 'SAS B4', 176, 50, 40, 'droite')           # avant le virage à droite
plate('Plaque_Sas', (3000, 1146, 312), -90, 'SAS B4 · SORTIE', 210, 44, 27, applique=False, texte='M_ExtPlaqueTexteNet')   # seule enseigne du sas, suspendue au cadre
plate('Plaque_B2', (1146, 600, 312), 180, 'B2 · COULOIR', 210, 44, 27, applique=False, texte='M_ExtPlaqueTexteNet')   # meme enseigne en B1
for s_ in (-1, 1):
    box('Suspente_B2_%d' % s_, (1143, 1145), (600 + s_ * 80 - 1, 600 + s_ * 80 + 1), (333, 420), steel, False)
    box('Suspente_Sas_%d' % s_, (3000 + s_ * 80 - 1, 3000 + s_ * 80 + 1), (1143, 1145), (333, 420), steel, False)
# Pupitre du sas en B3 : deux tôles usées sur un fond d'acier, bouton rouge (alimenter) et levier jaune (commande manuelle).
PX = 2712
gris, rouge, jaune = mat('/Game/LOCKDOWN/Materials/M_Gray'), mat('/Game/LOCKDOWN/Materials/M_LampRed'), mat('/Game/LOCKDOWN/Materials/M_LeverYellow')
box('Pupitre_Fond', (PX - 65, PX + 65), (1129, 1139), (92, 228), gris, False)
box('Pupitre_Gaine', (PX + 40, PX + 45), (1131, 1136), (228, 480), gris, False)


def piece(label, mesh, c, dims, m, rot=(0, 0, 0)):
    a = spawn(u.StaticMeshActor, label, c, (rot[0], rot[1], 0))
    if rot[2]:
        a.set_actor_rotation(u.Rotator(pitch=rot[0], yaw=rot[1], roll=rot[2]), False)
    k = a.static_mesh_component
    k.set_static_mesh(u.load_asset(BS + mesh))
    a.set_actor_scale3d(u.Vector(*[d / 100.0 for d in dims]))
    k.set_collision_profile_name('NoCollision')
    k.set_material(0, m)


for n_, z_ in (('Payer', 192), ('Manuel', 128)):
    plate('Pupitre_' + n_, (PX, 1129, z_), -90, ' ', 120, 56, 10, lumens=0, applique=False)
    piece('Pupitre_%s_Voyant' % n_, 'Sphere', (PX - 38, 1124, z_ + 19), (5, 4, 5), lamp_m)
piece('Pupitre_Bouton_Bague', 'Cylinder', (PX - 38, 1123, 186), (22, 22, 4), steel, (0, 0, 90))
piece('Pupitre_Bouton', 'Cylinder', (PX - 38, 1119, 186), (16, 16, 6), rouge, (0, 0, 90))
piece('Pupitre_Levier_Socle', 'Cylinder', (PX - 38, 1123, 114), (14, 14, 5), steel, (0, 0, 90))
piece('Pupitre_Levier_Tige', 'Cylinder', (PX - 38, 1114, 122), (3, 3, 26), steel, (0, 0, 40))
piece('Pupitre_Levier_Boule', 'Sphere', (PX - 38, 1106, 132), (8, 8, 8), jaune)
light(u.RectLight, 'Pupitre_Lum', (PX, 1060, 262), None, 260, (1, .85, .64), 260, False, look=(PX, 1129, 155))
for a_ in actors.get_all_level_actors():      # l'ancien texte vert faisait doublon : masque, non supprime
    if a_.get_actor_label() in ('Sig_B4', 'Sig_B1B2', 'Sig_B1_Explo'):
        print('LK masque', a_.get_actor_label(), str(a_.get_component_by_class(u.TextRenderComponent).text))
        a_.get_component_by_class(u.TextRenderComponent).set_visibility(False)
    if a_.get_actor_label() == 'SigLum_B4':
        a_.get_component_by_class(u.LightComponent).set_intensity(260)
    if a_.get_actor_label() in ('Panneau_Sas_Payer', 'Panneau_Sas_Manuel'):
        a_.set_actor_location(u.Vector(PX, 1130, 192 if 'Payer' in a_.get_actor_label() else 128), False, False)
plate('Plaque_Seuil', (XC, 2326, 291), -90, 'COUR DE SERVICE', 270, 42, 30, 'haut')  # seuil, côté B4
plate('Plaque_Retour_Seuil', (XC, Y0 + 14, 283), 90, 'SAS B4', 150, 40, 32, applique=False)   # façade, côté cour ; Lampe_Facade est au-dessus
box('Portique', (FX, WX), (Y1 - 8, Y1), (300, 312), steel, False)
box('Portique_Poteau', (FX - 5, FX + 5), (Y1 - 9, Y1 + 1), (0, 312), steel, False)
plate('Plaque_Retour_Cour', (XC, Y1 + 3, 284), 90, 'SAS B4', 176, 46, 36, 'haut')    # entrée du passage, vue de la cour
plate('Plaque_Arrivee', (XC, Y2 - 63, 222), -90, 'COUR DE SERVICE', 250, 46, 32, applique=False)   # sous Projecteur_Arrivee

warm, cold = (1.0, 0.84, 0.62), (0.5, 0.65, 1.0)
# Appliques visibles et leur lumière.
box('Applique_Arrivee', (XC - 24, XC + 24), (Y2 - 74, Y2 - 60), (272, 294), lamp_m, False, shadow=False)
light(u.SpotLight, 'Projecteur_Arrivee', (XC, Y2 - 80, 290), (-52, -90, 0), 4200, warm, 1100, True, (34, 66))
box('Applique_Facade', (XC - 24, XC + 24), (Y0 + 12, Y0 + 28), (372, 396), lamp_m, False, shadow=False)
light(u.PointLight, 'Lampe_Facade', (XC, Y0 + 60, 384), None, 700, (1.0, 0.72, 0.4), 700, False)
XT = 2985   # tube et lampe décalés : ils cachaient la plaque de façade depuis la cour
box('Tube_Auvent', (XT - 5, XT + 5), (2560, 2680), (246, 252), lamp_m, False, shadow=False)
light(u.PointLight, 'Lampe_Auvent', (XT, 2620, 235), None, 900, warm, 700, True)
light(u.PointLight, 'Lampe_Seuil', (XC, 2290, 330), None, 500, (1.0, 0.93, 0.82), 500, False)
for i, l in enumerate(((2450, 3400, 330), (3350, 3400, 330))):
    light(u.PointLight, 'Froid_%d' % i, l, None, 4500, cold, 950, False)
# Interphone et voyant, au seuil côté cour.
fit('Voyant', CUBE, (3036, Y0 + 14, 182), (5, 3, 5), mat('M_ExtLedGreen'))
light(u.PointLight, 'Lueur_Voyant', (3036, Y0 + 26, 182), None, 4, (0.1, 1.0, 0.35), 120, False)
ic = EXT + '/Intercom/eltis_intercom_-_processed_scan/StaticMeshes/eltis_intercom_-_processed_scan'
e = u.load_asset(ic).get_bounds().box_extent
k = 29.0 / (2 * e.z)
fit('Interphone', ic, (3036, Y0 + 16, 140), (2 * e.x * k, 2 * e.y * k, 2 * e.z * k), yaw=180)
if os.environ.get('EXIT_SAVE') == '1':
    assert level.save_current_level()
    print('LK PASS exit_step3')
    u.SystemLibrary.quit_editor()
