# Épilogue jouable dans L_Night1_3D : coin d'hôpital en B4, repère de départ, zone d'arrivée, cinq civils (acteurs LK_Epi_Jeu).
# Rejouable. Sauvegarde seulement avec EXIT_SAVE=1.
import unreal as u, os
if 'spawn' not in globals():
    L4 = next(d for d in (os.path.join(os.environ['LOCK_AUTHOR'], '..', x) for x in ('lockdown_s4', 'tests')) if os.path.exists(d + '/exit_step2.py'))
    exec(open(L4 + '/exit_step2.py', encoding='utf-8').read().split('# 1. Ouverture')[0].replace("if 'LK_Sortie' in", "if 'LK_Epi_Jeu' in"))
_sp4 = spawn


def spawn(cls, label, loc, rot=(0, 0, 0), tag=None):
    a = _sp4(cls, 'Epi_' + label, loc, rot, 'LK_Epi_Jeu')
    a.set_actor_label('Epi_' + label)
    a.set_folder_path('Epilogue_jouable')
    return a


H = '/Game/HospitalCorridor/Meshes/Objects/SM_'
wall = mat('/Game/LOCKDOWN/Environment/Hospital/MI_Hopital_Mur')
# 1. Coin d'hôpital, au nord-est de B4 : deux pans de mur peint, plinthe, radiateur, banc, néon ; le chariot est contre le mur est.
NY, EX = 2318, 3534          # faces visibles
box('Mur_N', (3078, EX + 12), (NY, NY + 12), (0, 300), wall, False)
box('Mur_E', (EX, EX + 12), (1890, NY), (0, 300), wall, False)
box('Corniche_N', (3076, EX), (NY - 5, NY), (294, 304), steel, False)
box('Corniche_E', (EX - 5, EX), (1888, NY), (294, 304), steel, False)
fit('Radiateur', H + 'Radiator_03', (3200, NY - 9, 140), yaw=180)
fit('Banc', H + 'HospitalBench_01', (3385, NY - 40, 61), solid=True)
fit('Neon', H + 'HospitalLamps_01_C01', (3300, NY - 7, 262), (18, 110, 10), mat('M_ExtLampNuit'), yaw=90, shadow=False)
a = spawn(u.PointLight, 'Lueur_Neon', (3300, NY - 60, 250))
c = a.point_light_component
c.set_mobility(u.ComponentMobility.MOVABLE)
c.set_editor_property('intensity_units', u.LightUnits.LUMENS)
c.set_intensity(420)
c.set_light_color(u.LinearColor(.8, 1, .9, 1))
c.set_attenuation_radius(520)
c.set_cast_shadows(False)
# 2. Départ de l'épilogue si le joueur finit loin de B3 : face à la plaque « SAS B4 → ».
spawn(u.TargetPoint, 'Depart', (2560, 600, 92))
# 3. Zone d'arrivée : l'entrée de la cour.
z = spawn(u.load_class(None, '/Game/Blueprints/BP_SeqZone.BP_SeqZone_C'), 'Zone_Cour', ((CX0 + CX1) / 2, 3565, 150))
z.get_component_by_class(u.BoxComponent).set_editor_property('box_extent', u.Vector(600, 335, 150))
z.set_editor_property('EventName', 'CourB4')
# 4. Civils : les mêmes personnes que dans l'aile (civ_step3). G1 = 005 et 006, G2 = 010, 013, 012. Squelette, animation d'attente décalée.
CIV = '/Game/LOCKDOWN/Characters/Civils/Civil_%s/SKM_Civil_%s'
idle = u.load_asset('/Game/Characters/Mannequins/Anims/Unarmed/MM_Idle')
for i, (n, g_, h, x, y, yaw) in enumerate((('005', 'G1', .92, 2862, 3640, 6), ('006', 'G1', .985, 2952, 3652, -8), ('010', 'G2', .97, 2768, 3690, 16), ('013', 'G2', .91, 3044, 3688, -16), ('012', 'G2', 1.0, 2908, 3728, 0))):
    a = spawn(u.load_class(None, '/Game/Blueprints/BP_Rescued.BP_Rescued_C'), 'Civil_%d' % (i + 1), (x, y, 0), (0, yaw + 180, 0))
    a.set_editor_property('GroupId', g_)
    a.set_actor_scale3d(u.Vector(h, h, h))
    m = u.load_asset(CIV % (n, n))
    assert m, n
    c = a.get_component_by_class(u.SkeletalMeshComponent)
    c.set_skeletal_mesh_asset(m)
    c.set_editor_property('animation_mode', u.AnimationMode.ANIMATION_SINGLE_NODE)
    d = u.SingleAnimationPlayData()
    for k, v in (('anim_to_play', idle), ('saved_looping', True), ('saved_playing', True), ('saved_position', i * .9), ('saved_play_rate', .9 + .05 * i)):
        d.set_editor_property(k, v)
    c.set_editor_property('animation_data', d)
# Projecteur sur le portique : il éclaire les visages, le projecteur d'arrivée reste en contre-jour.
box('Projecteur_Corps', (XC + 60, XC + 100), (Y1 - 12, Y1 + 14), (314, 338), steel, False)
box('Projecteur_Verre', (XC + 63, XC + 97), (Y1 + 14, Y1 + 16), (317, 335), mat('M_ExtLampNuit'), False, shadow=False)
p0, p1 = u.Vector(XC + 80, Y1 + 20, 326), u.Vector(XC, 3690, 100)
a = spawn(u.SpotLight, 'Projecteur_Civils', p0.to_tuple())
a.set_actor_rotation(u.MathLibrary.find_look_at_rotation(p0, p1), False)
c = a.spot_light_component
c.set_mobility(u.ComponentMobility.MOVABLE)
for k, v in (('intensity_units', u.LightUnits.LUMENS), ('inner_cone_angle', 12.0), ('outer_cone_angle', 26.0)):
    c.set_editor_property(k, v)
c.set_intensity(1300)
c.set_light_color(u.LinearColor(1, .88, .7, 1))
c.set_attenuation_radius(1100)
c.set_cast_shadows(False)
if os.environ.get('EXIT_SAVE') == '1':
    assert level.save_current_level()
    print('LK PASS exit_step4')
    u.SystemLibrary.quit_editor()
