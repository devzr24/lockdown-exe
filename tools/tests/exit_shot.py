# Captures 920 x 518 en PIE, à la place et au champ de la caméra du joueur (sans HUD), sas ouvert par RestoreExit. Lecture seule.
import unreal as u, time, os, traceback
OUT = os.path.join(os.environ['LOCK_AUTHOR'], '..', 'lockdown_s4').replace('\\', '/')
gmc = u.load_class(None, '/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
u.get_default_object(gmc).set_editor_property('BalanceRow', 'Night1_Explo')
level = u.get_editor_subsystem(u.LevelEditorSubsystem)
ed = u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
u.get_editor_subsystem(u.EditorActorSubsystem).spawn_actor_from_class(u.SceneCapture2D, u.Vector(0, 0, 150))
level.editor_request_begin_play()
start, st = time.monotonic(), {}
# nom, position au sol, regard (yaw, tangage)
VIEWS = (('trajet_920_01_B3_plaque', (2480, 600), 0, 0), ('trajet_920_02_sas_ouvert', (3000, 800), 90, 0),
         ('trajet_920_03_B4_cour_de_service', (3000, 1450), 97, 0), ('trajet_920_04_seuil_sous_auvent', (2901, 2500), 90, 0),
         ('trajet_920_05_cour_vers_B4', (2901, 3560), -90, 0))


def end():
    level.editor_request_end_play()
    u.unregister_slate_post_tick_callback(handle)
    u.EditorPythonScripting.set_keep_python_script_alive(False)
    u.SystemLibrary.quit_editor()


def wait(s):
    t = time.monotonic()
    while time.monotonic() - t < s:
        yield 0


def run(world, gm, gs):
    for q in ('r.AllowOcclusionQueries 0', 'r.HZBOcclusion 0', 'r.TextureStreaming 0'):
        u.SystemLibrary.execute_console_command(world, q)
    gm.call_method('BeginShift', (False,))
    yield 8
    pc = u.GameplayStatics.get_player_controller(world, 0)
    pawn = pc.get_controlled_pawn()
    cam = pawn.get_component_by_class(u.CameraComponent)
    gm.call_method('RequestPickup', ('B2_Armoire', 25.0))
    yield 3
    gm.call_method('RestoreExit', ())
    cap = u.GameplayStatics.get_all_actors_of_class(world, u.SceneCapture2D)[0]
    c = cap.get_component_by_class(u.SceneCaptureComponent2D)
    rt = u.RenderingLibrary.create_render_target2d(world, 920, 518, u.TextureRenderTargetFormat.RTF_RGBA8)
    for k, v in (('texture_target', rt), ('capture_source', u.SceneCaptureSource.SCS_FINAL_COLOR_LDR), ('fov_angle', cam.field_of_view), ('capture_every_frame', True), ('always_persist_rendering_state', True)):
        c.set_editor_property(k, v)
    print('LK champ', cam.field_of_view)
    for i, (n, p, yaw, pitch) in enumerate(VIEWS):
        pawn.set_actor_location(u.Vector(p[0], p[1], 92), False, False)
        pc.set_control_rotation(u.Rotator(pitch=pitch, yaw=yaw, roll=0))
        yield 5
        l = cam.get_world_location()
        cap.set_actor_location_and_rotation(l, u.Rotator(pitch=pitch, yaw=yaw, roll=0), False, False)
        yield from wait(16 if i == 0 else 3)
        c.capture_scene()
        u.RenderingLibrary.export_render_target(world, rt, OUT, n + '.png')
        print('LK shot', n, round(l.z))
    print('LK PASS exit_shot')


def tick(dt):
    try:
        if time.monotonic() - start > 170:
            raise RuntimeError('timeout')
        world = ed.get_game_world()
        if not world:
            return
        gm, gs = u.GameplayStatics.get_game_mode(world), u.GameplayStatics.get_game_state(world)
        if not gm or not gs or not gs.get_editor_property('Ready'):
            return
        if 'gen' not in st:
            st.update(gen=run(world, gm, gs), wait=30)
        if st['wait'] > 0:
            st['wait'] -= 1
            return
        st['wait'] = next(st['gen'])
    except StopIteration:
        end()
    except Exception:
        print('LK FAIL ' + traceback.format_exc().replace('\n', ' | '))
        end()


u.EditorPythonScripting.set_keep_python_script_alive(True)
handle = u.register_slate_post_tick_callback(tick)
