import unreal as u,time,traceback
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();st={'t':0}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def f(v):
    return tuple(round(getattr(v,k),0) for k in (('x','y','z') if hasattr(v,'x') else ('pitch','yaw','roll')))
def check():
    world=ed.get_game_world()
    if not world:return
    st['t']+=1
    if st['t']<40:return
    pc=u.GameplayStatics.get_player_controller(world,0);pawn=pc.get_controlled_pawn()
    cam=pawn.get_component_by_class(u.CameraComponent)
    print('LK pawn',f(pawn.get_actor_location()),'ctrl',f(pc.get_control_rotation()),'cam',f(cam.get_world_location()),f(cam.get_world_rotation()))
    pcm=u.GameplayStatics.get_player_camera_manager(world,0);print('LK view',f(pcm.get_camera_location()),f(pcm.get_camera_rotation()))
    sc=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_WallScreen.BP_WallScreen_C'))[0]
    w=sc.get_component_by_class(u.WidgetComponent);print('LK screen',f(w.get_world_location()),f(w.get_world_rotation()),f(w.get_world_scale()))
    for k in ('tick_mode','blend_mode','two_sided','receives_hardware_input','manually_redraw','redraw_time','draw_at_desired_size','window_focusable','is_two_sided','geometry_mode','visibility','hidden_in_game','visible'):
        try:print('LK p',k,w.get_editor_property(k))
        except Exception as e:print('LK p',k,'ERR')
    print('LK tick',w.is_component_tick_enabled(),'space',w.get_widget_space(),'ownerhidden',sc.is_hidden_ed() if hasattr(sc,'is_hidden_ed') else '-')
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
