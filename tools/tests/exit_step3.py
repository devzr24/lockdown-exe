# Trajet B4 -> cour : plaques et éclairage (acteurs LK_Sortie_Sig). Rejouable. Sauvegarde seulement avec EXIT_SAVE=1.
import unreal as u, os
if 'spawn' not in globals():
    exec(open(os.path.join(os.environ['LOCK_AUTHOR'], '..', 'lockdown_s4', 'exit_step2.py'), encoding='utf-8').read().split('# 1. Ouverture')[0].replace("if 'LK_Sortie' in", "if 'LK_Sortie_Sig' in"))
_sp = spawn


def spawn(cls, label, loc, rot=(0, 0, 0)):
    return _sp(cls, label, loc, rot, 'LK_Sortie_Sig')


plate_m, lamp_m = mat(MK + 'M_Mega_Light'), mat('M_ExtLampNuit')
INK = u.Color(r=12, g=14, b=16, a=255)


def bar(label, center, size, pitch, yaw):
    a = spawn(u.StaticMeshActor, label, center, (pitch, yaw, 0))
    c = a.static_mesh_component
    c.set_static_mesh(u.load_asset(CUBE))
    a.set_actor_scale3d(u.Vector(*[s / 100.0 for s in size]))
    c.set_collision_profile_name('NoCollision')
    c.set_material(0, mat('M_ExtPine'))
    c.set_editor_property('cast_shadow', False)


def plate(label, pos, yaw, text, w, h=36, size=22, arrow=None, lumens=160):
    """Plaque métallique lisible depuis la direction `yaw`. Flèche faite de barres : la police n'a pas ces glyphes."""
    n = u.MathLibrary.get_forward_vector(u.Rotator(pitch=0, yaw=yaw, roll=0))   # normale, vers le lecteur
    r = u.MathLibrary.get_right_vector(u.Rotator(pitch=0, yaw=yaw, roll=0))     # = gauche du lecteur
    P = lambda side, up, out: (pos[0] - r.x * side + n.x * out, pos[1] - r.y * side + n.y * out, pos[2] + up)
    for nm, dw, out, m in (('Bord', 6, -1.5, mat('M_ExtPine')), ('Fond', 0, 0, plate_m)):
        a = spawn(u.StaticMeshActor, label + '_' + nm, P(0, 0, out), (0, yaw, 0))
        c = a.static_mesh_component
        c.set_static_mesh(u.load_asset(CUBE))
        a.set_actor_scale3d(u.Vector(0.03, (w + dw) / 100.0, (h + dw) / 100.0))
        c.set_collision_profile_name('NoCollision')
        c.set_material(0, m)
    shift = -h * 0.55 if arrow else 0
    t = spawn(u.TextRenderActor, label + '_Texte', P(shift, 0, 2.2), (0, yaw, 0)).text_render
    t.set_text(u.Text(text))
    t.set_editor_property('horizontal_alignment', u.HorizTextAligment.EHTA_CENTER)
    t.set_editor_property('vertical_alignment', u.VerticalTextAligment.EVRTA_TEXT_CENTER)
    t.set_world_size(size)
    t.set_text_material(u.load_asset('/Engine/EngineMaterials/UnlitText'))
    t.set_text_render_color(INK)
    if arrow:
        s = w / 2.0 - h * 0.62
        L = h * 0.62
        # barres dans le plan de la plaque : axe local Y = droite de la normale (gauche du lecteur)
        if arrow == 'haut':
            bar(label + '_F0', P(s, 0, 2.2), (1, 4, L), 0, yaw)
            tips = ((s - L * .17, L * .3, 45), (s + L * .17, L * .3, -45))
        else:
            bar(label + '_F0', P(s, 0, 2.2), (1, L, 4), 0, yaw)
            tips = ((s + L * .3, L * .17, -45), (s + L * .3, -L * .17, 45))
        for k, (sx, up, roll) in enumerate(tips):
            a = spawn(u.StaticMeshActor, '%s_F%d' % (label, k + 1), P(sx, up, 2.2), (0, yaw, roll))
            c = a.static_mesh_component
            c.set_static_mesh(u.load_asset(CUBE))
            a.set_actor_scale3d(u.Vector(0.01, L * 0.0055, 0.04))
            c.set_collision_profile_name('NoCollision')
            c.set_material(0, mat('M_ExtPine'))
    if lumens:
        light(u.SpotLight, label + '_Lum', P(0, 70, 95), None, lumens, (1.0, 0.93, 0.82), 260, False, (30, 60), look=pos)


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


# Plaques. yaw = direction vers laquelle la plaque est tournée.
plate('Plaque_B3', (3532, 600, 242), 180, 'SAS B4', 170, 44, 30, 'droite')          # avant le virage à droite
plate('Plaque_Sas', (3000, 1148, 244), -90, 'SAS B4', 130, 30, 22)                   # au-dessus du sas B3-B4
plate('Plaque_Seuil', (XC, 2326, 283), -90, 'COUR DE SERVICE', 250, 38, 23, 'haut')  # seuil, côté B4
plate('Plaque_Retour_Seuil', (XC, Y0 + 16, 283), 90, 'SAS B4', 130, 34, 24)          # façade, côté cour
box('Portique', (FX, WX), (Y1 - 8, Y1), (300, 312), mat('M_ExtPine'), False)
box('Portique_Poteau', (FX - 5, FX + 5), (Y1 - 9, Y1 + 1), (0, 312), mat('M_ExtPine'), False)
plate('Plaque_Retour_Cour', (XC, Y1 + 3, 282), 90, 'SAS B4', 170, 40, 26, 'haut')    # entrée du passage, vue de la cour
plate('Plaque_Arrivee', (XC, Y2 - 63, 225), -90, 'COUR DE SERVICE', 230, 40, 24)     # fond de la cour

warm, cold = (1.0, 0.84, 0.62), (0.5, 0.65, 1.0)
# Appliques visibles et leur lumière.
box('Applique_Arrivee', (XC - 24, XC + 24), (Y2 - 74, Y2 - 60), (272, 294), lamp_m, False, shadow=False)
light(u.SpotLight, 'Projecteur_Arrivee', (XC, Y2 - 80, 290), (-52, -90, 0), 4200, warm, 1100, True, (34, 66))
box('Applique_Facade', (XC - 24, XC + 24), (Y0 + 12, Y0 + 28), (372, 396), lamp_m, False, shadow=False)
light(u.PointLight, 'Lampe_Facade', (XC, Y0 + 60, 384), None, 700, (1.0, 0.72, 0.4), 700, False)
box('Tube_Auvent', (XC - 5, XC + 5), (2560, 2680), (246, 252), lamp_m, False, shadow=False)
light(u.PointLight, 'Lampe_Auvent', (XC, 2620, 235), None, 900, warm, 700, True)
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
