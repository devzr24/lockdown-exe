# Captures à hauteur de joueur de la cour d'entrée (éditeur avec rendu, sans PIE). Ne sauvegarde rien.
import unreal as u, time, os, traceback
OUT = os.path.join(os.environ['TEMP'], 'lockdown_s4').replace('\\', '/')
level = u.get_editor_subsystem(u.LevelEditorSubsystem)
ed = u.get_editor_subsystem(u.UnrealEditorSubsystem)
actors = u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
world = ed.get_editor_world()
# (nom, oeil, yaw, tangage)
VIEWS = [('court_depart', (280, -640, 156), 97, 0), ('court_cote', (600, -760, 160), 128, 0), ('court_seuil', (200, -200, 156), 90, 0),
         ('court_dedans', (280, 480, 160), -100, 0)]
cap = actors.spawn_actor_from_class(u.SceneCapture2D, u.Vector(0, 0, 150))
c = cap.get_component_by_class(u.SceneCaptureComponent2D)
rt = u.RenderingLibrary.create_render_target2d(world, 1280, 720, u.TextureRenderTargetFormat.RTF_RGBA8)
c.set_editor_property('texture_target', rt)
c.set_editor_property('capture_source', u.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
c.set_editor_property('fov_angle', 90.0)
c.set_editor_property('capture_every_frame', True)
c.set_editor_property('always_persist_rendering_state', True)


def place(v):
    cap.set_actor_location_and_rotation(u.Vector(*v[1]), u.Rotator(roll=0, pitch=v[3], yaw=v[2]), False, False)


place(VIEWS[0])
start = time.monotonic()
n = [0]


i = [0]


def tick(dt):
    n[0] += 1
    if n[0] < 90 or time.monotonic() - start < (30 if i[0] == 0 else 6):
        return
    try:
        c.capture_scene()
        u.RenderingLibrary.export_render_target(world, rt, OUT, VIEWS[i[0]][0] + '.png')
        print('LK shot', VIEWS[i[0]][0])
        i[0] += 1
        if i[0] < len(VIEWS):
            place(VIEWS[i[0]])
            n[0] = 0
            globals()['start'] = time.monotonic()
            return
        print('LK PASS shot')
    except Exception:
        print('LK FAIL ' + traceback.format_exc().replace('\n', ' | '))
    u.unregister_slate_post_tick_callback(handle)
    u.EditorPythonScripting.set_keep_python_script_alive(False)
    u.SystemLibrary.quit_editor()


u.EditorPythonScripting.set_keep_python_script_alive(True)
handle = u.register_slate_post_tick_callback(tick)
