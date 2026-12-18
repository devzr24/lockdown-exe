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
        pc=u.GameplayStatics.get_player_controller(world,0);pass
    if st['t']==100:
        if os.environ.get('SHOTSTART'):
            cs=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_WallScreen.BP_WallScreen_C'))
            w=cs[0].get_component_by_class(u.WidgetComponent).get_user_widget_object();w.get_editor_property('FreeStart').get_editor_property('on_clicked').broadcast()
    if st['t']==160:
        pc=u.GameplayStatics.get_player_controller(world,0);cm=pc.player_camera_manager
        loc=cm.get_camera_location();rot=cm.get_camera_rotation()
        rt=u.RenderingLibrary.create_render_target2d(world,1600,900,u.TextureRenderTargetFormat.RTF_RGBA8)
        a=u.GameplayStatics.get_all_actors_of_class(world,u.SceneCapture2D)[0];a.set_actor_location_and_rotation(loc,rot,False,False);cap=a.get_component_by_class(u.SceneCaptureComponent2D)
        cap.set_editor_property('texture_target',rt);cap.set_editor_property('capture_source',u.SceneCaptureSource.SCS_FINAL_COLOR_LDR);cap.set_editor_property('fov_angle',90.0);cap.set_editor_property('capture_every_frame',False)
        cap.capture_scene();u.RenderingLibrary.export_render_target(world,rt,'C:/Users/6336749/AppData/Local/Temp/lockdown_s4',NAME+'.png');print('LK exported',loc,rot)
    if st['t']>260:print('LK shot done');end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
