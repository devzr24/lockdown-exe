# Captures de L_Night1_3D en éditeur (rendu, sans PIE). Ne sauvegarde rien.
# VIEWS : nom,x,y,z,yaw,tangage;...  BUILD : script de montage joué en mémoire avant (sans sauvegarde).  OPEN=1 : sas B3-B4 ouvert.
import unreal as u, time, os, traceback
OUT = os.path.join(os.environ['LOCK_AUTHOR'], '..', 'lockdown_s4').replace('\\', '/')
b_ = os.environ.get('BUILD')
if b_:
    for f_ in b_.split(','):
        exec(open(OUT + '/' + f_, encoding='utf-8').read())
else:
    assert u.get_editor_subsystem(u.LevelEditorSubsystem).load_level('/Game/Maps/L_Night1_3D')
_ea = u.get_editor_subsystem(u.EditorActorSubsystem)
world = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
for q in ('r.AllowOcclusionQueries 0', 'r.HZBOcclusion 0', 'r.TextureStreaming 0'):
    u.SystemLibrary.execute_console_command(world, q)
V = [(p.split(',')[0], [float(k) for k in p.split(',')[1:]]) for p in os.environ['VIEWS'].split(';')]
W, H = [int(k) for k in os.environ.get('SIZE', '1280x720').split('x')]
if os.environ.get('OPEN') == '1':
    for a in _ea.get_all_level_actors():
        if a.get_actor_label() == 'Porte_b3-b4':
            _ea.destroy_actor(a)
cap = _ea.spawn_actor_from_class(u.SceneCapture2D, u.Vector(0, 0, 150))
c = cap.get_component_by_class(u.SceneCaptureComponent2D)
rt = u.RenderingLibrary.create_render_target2d(world, W, H, u.TextureRenderTargetFormat.RTF_RGBA8)
for k, v in (('texture_target', rt), ('capture_source', u.SceneCaptureSource.SCS_FINAL_COLOR_LDR), ('fov_angle', 90.0), ('capture_every_frame', True), ('always_persist_rendering_state', True)):
    c.set_editor_property(k, v)
st = {'i': 0, 'n': 0, 't': time.monotonic()}


def place():
    p = V[st['i']][1]
    cap.set_actor_location_and_rotation(u.Vector(*p[:3]), u.Rotator(pitch=p[4], yaw=p[3], roll=0), False, False)


def tick(dt):
    st['n'] += 1
    if st['n'] < 50 or time.monotonic() - st['t'] < (18 if st['i'] == 0 else 3):
        return
    try:
        c.capture_scene()
        u.RenderingLibrary.export_render_target(world, rt, OUT, V[st['i']][0] + '.png')
        print('LK shot', V[st['i']][0])
        st.update(i=st['i'] + 1, n=0, t=time.monotonic())
        if st['i'] < len(V):
            place()
            return
        print('LK PASS shot')
    except Exception:
        print('LK FAIL ' + traceback.format_exc().replace('\n', ' | '))
    u.unregister_slate_post_tick_callback(handle)
    u.EditorPythonScripting.set_keep_python_script_alive(False)
    u.SystemLibrary.quit_editor()


place()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle = u.register_slate_post_tick_callback(tick)
