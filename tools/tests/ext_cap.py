# Commande pour ext_live.py : capture la caméra du menu après quelques images.
import unreal as u, os, time

_ed = u.get_editor_subsystem(u.UnrealEditorSubsystem)
_actors = u.get_editor_subsystem(u.EditorActorSubsystem)
if not _ed.get_editor_world().get_name().startswith('L_MainMenu'):
    assert u.get_editor_subsystem(u.LevelEditorSubsystem).load_level('/Game/Maps/L_MainMenu')


def _start():
    world = _ed.get_editor_world()
    cam = [a for a in _actors.get_all_level_actors() if a.get_actor_label() == 'Camera_Menu'][0]
    cap = _actors.spawn_actor_from_class(u.SceneCapture2D, cam.get_actor_location(), cam.get_actor_rotation())
    c = cap.get_component_by_class(u.SceneCaptureComponent2D)
    rt = u.RenderingLibrary.create_render_target2d(world, 1280, 720, u.TextureRenderTargetFormat.RTF_RGBA8)
    c.set_editor_property('texture_target', rt)
    c.set_editor_property('capture_source', u.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
    c.set_editor_property('fov_angle', 60.0)
    c.set_editor_property('capture_every_frame', True)
    c.set_editor_property('always_persist_rendering_state', True)
    n = [0, time.monotonic()]

    def tick(dt):
        n[0] += 1
        if n[0] < 60 or time.monotonic() - n[1] < 8:
            return
        u.unregister_slate_post_tick_callback(h)
        c.capture_scene()
        u.RenderingLibrary.export_render_target(world, rt, os.path.join(os.environ['TEMP'], 'lockdown_s4').replace('\\', '/'), 'ext_menu.png')
        _actors.destroy_actor(cap)
        print('LK SHOT ok')

    h = u.register_slate_post_tick_callback(tick)


_start()
