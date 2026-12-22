# Captures du décor de l'épilogue avec silhouettes provisoires. Ne sauvegarde rien.
# Joue epi_step1.py en mémoire (EPI_SAVED=1 : lit la carte telle que sauvegardée pour la première vue de contrôle).
import unreal as u, time, os, traceback
OUT = os.path.join(os.environ['LOCK_AUTHOR'], '..', 'lockdown_s4').replace('\\', '/')
exec(open(OUT + '/epi_step1.py', encoding='utf-8').read())
world = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
for q in ('r.AllowOcclusionQueries 0', 'r.HZBOcclusion 0', 'r.TextureStreaming 0'):   # sinon un acteur déplacé entre deux vues reste invisible
    u.SystemLibrary.execute_console_command(world, q)
CH = '/Game/Characters/Mannequins/'
WHO = [('Manny', 'G2'), ('Quinn', 'G2'), ('Manny', 'G2'), ('Manny', 'G1'), ('Quinn', 'G1')]
men = []
for i, (x, y) in enumerate(MARKS):
    a = spawn(u.SkeletalMeshActor, 'Tmp_%d' % i, (x, y, 0))
    yaw = u.MathLibrary.find_look_at_rotation(u.Vector(0, 20, 0), u.Vector(x, y, 0)).yaw
    if i == 4:
        yaw = u.MathLibrary.find_look_at_rotation(u.Vector(x, y, 0), u.Vector(0, 0, 0)).yaw  # dernier regard
    a.set_actor_rotation(u.Rotator(pitch=0, yaw=yaw - 90, roll=0), False)
    c = a.skeletal_mesh_component
    c.set_skeletal_mesh_asset(u.load_asset(CH + 'Meshes/SKM_%s_Simple' % WHO[i][0]))
    for k in range(c.get_num_materials()):
        c.set_material(k, u.load_asset('/Game/LOCKDOWN/Materials/MI_Surv_' + WHO[i][1]))
    c.set_update_animation_in_editor(True)
    c.set_editor_property('visibility_based_anim_tick_option', u.VisibilityBasedAnimTickOption.ALWAYS_TICK_POSE_AND_REFRESH_BONES)
    c.play_animation(u.load_asset(CH + 'Anims/Unarmed/MM_Idle'), True)
    c.set_position(0.5 + 0.3 * i, False)
    men.append(a)
# (fichier, aube, porte ouverte, silhouettes visibles)
SHOTS = [('epi_nuit_5', False, True, (0, 1, 2, 3, 4)), ('epi_nuit_ferme', False, False, ()),
         ('epi_nuit_2', False, True, (3, 4)), ('epi_aube_3', True, True, (0, 1, 2))]
cap = actors.spawn_actor_from_class(u.SceneCapture2D, A['Camera'].get_actor_location(), A['Camera'].get_actor_rotation())
c = cap.get_component_by_class(u.SceneCaptureComponent2D)
rt = u.RenderingLibrary.create_render_target2d(world, 1280, 720, u.TextureRenderTargetFormat.RTF_RGBA8)
for k, v in (('texture_target', rt), ('capture_source', u.SceneCaptureSource.SCS_FINAL_COLOR_LDR), ('fov_angle', float(CAM[3])),
             ('capture_every_frame', True), ('always_persist_rendering_state', True)):
    c.set_editor_property(k, v)
st = {'i': 0, 'n': 0, 't': time.monotonic()}


def pose(s):
    look(s[1], True, s[2])
    for i, a in enumerate(men):   # hors champ plutôt que masquées
        a.set_actor_location(u.Vector(O[0] + MARKS[i][0], O[1] + MARKS[i][1], O[2] + (0 if i in s[3] else -3000)), False, False)


def tick(dt):
    st['n'] += 1
    if st['n'] < 60 or time.monotonic() - st['t'] < (22 if st['i'] == 0 else 4):
        return
    try:
        c.capture_scene()
        u.RenderingLibrary.export_render_target(world, rt, OUT, SHOTS[st['i']][0] + '.png')
        print('LK shot', SHOTS[st['i']][0])
        st.update(i=st['i'] + 1, n=0, t=time.monotonic())
        if st['i'] < len(SHOTS):
            pose(SHOTS[st['i']])
            return
        print('LK PASS shot')
    except Exception:
        print('LK FAIL ' + traceback.format_exc().replace('\n', ' | '))
    u.unregister_slate_post_tick_callback(handle)
    u.EditorPythonScripting.set_keep_python_script_alive(False)
    u.SystemLibrary.quit_editor()


pose(SHOTS[0])
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle = u.register_slate_post_tick_callback(tick)
