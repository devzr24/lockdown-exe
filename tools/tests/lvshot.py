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
    pc=u.GameplayStatics.get_player_controller(world,0);pawn=pc.get_controlled_pawn();cam=pawn.get_component_by_class(u.CameraComponent)
    if st['t']==60:
        gm=u.GameplayStatics.get_game_mode(world);gm.call_method('BeginShift',(False,))
        L=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_DoorLever.BP_DoorLever_C'));print('LK nlev',len(L),[str(a.get_editor_property('DoorId')) for a in L],world.get_name())
        lv=[a for a in u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_DoorLever.BP_DoorLever_C')) if str(a.get_editor_property('DoorId'))=='b2 b3'][0];st['lv']=lv
        loc=lv.get_actor_location();fw=lv.get_actor_forward_vector();pawn.set_actor_location(u.Vector(loc.x+fw.x*130,loc.y+fw.y*130,92),False,False)
    if st['t'] in (80,120,148,200):
        loc=st['lv'].get_actor_location();pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(cam.get_world_location(),u.Vector(loc.x,loc.y,85)))
    def shot(n):
        cm=pc.player_camera_manager;rt=u.RenderingLibrary.create_render_target2d(world,1280,720,u.TextureRenderTargetFormat.RTF_RGBA8)
        a=u.GameplayStatics.get_all_actors_of_class(world,u.SceneCapture2D)[0];a.set_actor_location_and_rotation(cm.get_camera_location(),cm.get_camera_rotation(),False,False);cap=a.get_component_by_class(u.SceneCaptureComponent2D)
        cap.set_editor_property('texture_target',rt);cap.set_editor_property('capture_source',u.SceneCaptureSource.SCS_FINAL_COLOR_LDR);cap.set_editor_property('fov_angle',70.0);cap.set_editor_property('capture_every_frame',False)
        cap.capture_scene();u.RenderingLibrary.export_render_target(world,rt,'C:/Users/6336749/AppData/Local/Temp/lockdown_s4',n+'.png')
    if st['t']==140:shot('lv_open')
    if st['t']==150:pawn.call_method('PointerPress',())
    if st['t']==152:pawn.call_method('PointerRelease',())
    if st['t']==230:shot('lv_locked')
    if st['t']>260:print('LK shot done');end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
