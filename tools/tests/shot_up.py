import unreal as u,time,traceback,os
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
MAP=os.environ.get('SHOTMAP','/Game/Maps/L_Night1_3D');NAME=os.environ.get('SHOTNAME','s4_room')
level.load_level(MAP);level.editor_request_begin_play();start=time.monotonic();st={'t':0,'shot':False}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    if time.monotonic()-start>120:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gs=u.GameplayStatics.get_game_state(world)
    if not gs or not gs.get_editor_property('Ready'):return
    st['t']+=1
    if st['t']==60:
        pc=u.GameplayStatics.get_player_controller(world,0);pc.get_controlled_pawn().set_actor_location(u.Vector(1800,350,92),False,False);pc.set_control_rotation(u.Rotator(roll=0.0,pitch=60.0,yaw=90.0))
    if st['t']==120:
        u.SystemLibrary.execute_console_command(world,'HighResShot 1280x720')
        print('LK shot requested')
    if st['t']>260:print('LK shot done');end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
