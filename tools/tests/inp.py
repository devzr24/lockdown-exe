import unreal as u,traceback
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();st={'t':0}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    world=ed.get_game_world()
    if not world:return
    gs=u.GameplayStatics.get_game_state(world)
    if not gs or not gs.get_editor_property('Ready'):return
    st['t']+=1
    if st['t']<30:return
    pc=u.GameplayStatics.get_player_controller(world,0);pawn=pc.get_controlled_pawn()
    ic=pawn.get_editor_property('input_component');print('LK ic',ic,'auto',pawn.get_editor_property('auto_possess_player'),'recv',pawn.get_editor_property('auto_receive_input'))
    pi=pc.get_editor_property('player_input');print('LK pi',pi.get_class().get_name() if pi else None)
    if ic:
        print('LK ic class',ic.get_class().get_name(),[x for x in dir(ic) if 'bind' in x.lower() or 'axis' in x.lower()][:12])
    end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
