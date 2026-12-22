# En PIE sur L_MainMenu : la caméra du menu doit être la vue active et le menu affiché. Ne sauvegarde rien.
import unreal as u, time, traceback
level = u.get_editor_subsystem(u.LevelEditorSubsystem)
ed = u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_MainMenu')
level.editor_request_begin_play()
start = time.monotonic()
n = [0]
WL = u.get_default_object(u.load_class(None, '/Script/UMG.WidgetBlueprintLibrary'))


def end():
    level.editor_request_end_play()
    u.unregister_slate_post_tick_callback(handle)
    u.EditorPythonScripting.set_keep_python_script_alive(False)
    u.SystemLibrary.quit_editor()


def tick(dt):
    try:
        world = ed.get_game_world()
        if time.monotonic() - start > 150:
            raise RuntimeError('timeout')
        if not world:
            return
        n[0] += 1
        if n[0] < 60:
            return
        pc = u.GameplayStatics.get_player_controller(world, 0)
        target = pc.get_view_target()
        tags = [str(t) for t in target.tags]
        menus = WL.call_method('GetAllWidgetsOfClass', (world, u.load_class(None, '/Game/UI/WBP_MainMenu.WBP_MainMenu_C'), False))
        print('LK vue', target.get_class().get_name(), tags, 'menus', len(menus))
        assert target.get_class().get_name() == 'CameraActor' and 'LK_Ext' in tags
        assert len(menus) == 1
        print('LK PASS')
        end()
    except Exception:
        print('LK FAIL ' + traceback.format_exc().replace('\n', ' | '))
        end()


u.EditorPythonScripting.set_keep_python_script_alive(True)
handle = u.register_slate_post_tick_callback(tick)
