import unreal as u,time,traceback,os,json
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
MAP=os.environ.get('SHOTMAP');POSES=json.loads(open(os.environ['POSEFILE']).read())
print('LK map',MAP,level.load_level(MAP));level.editor_request_begin_play();st={'t':0}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    if st['t']>5000:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gs=u.GameplayStatics.get_game_state(world)
    if not gs or not gs.get_editor_property('Ready'):return
    st['t']+=1;t=st['t']
    if t==1:print('LK world',world.get_name(),[a.get_name() for a in u.GameplayStatics.get_all_actors_of_class(world,u.Actor)][:30])
    if t==40 and os.environ.get('LOCKALL'):
        gm=u.GameplayStatics.get_game_mode(world);gm.call_method('BeginShift',(False,))
        for d in os.environ['LOCKALL'].split(','):gm.call_method('RequestDoorToggle',(d,3))
    if t>=100 and (t-100)%25==0:
        i=(t-100)//25
        if i>=len(POSES):end();return
        n,loc,tgt=POSES[i];loc=u.Vector(*loc);tgt=u.Vector(*tgt)
        a=u.GameplayStatics.get_all_actors_of_class(world,u.SceneCapture2D)[0];cap=a.get_component_by_class(u.SceneCaptureComponent2D)
        a.set_actor_location_and_rotation(loc,u.MathLibrary.find_look_at_rotation(loc,tgt),False,False)
        rt=u.RenderingLibrary.create_render_target2d(world,1280,720,u.TextureRenderTargetFormat.RTF_RGBA8)
        cap.set_editor_property('texture_target',rt);cap.set_editor_property('capture_source',u.SceneCaptureSource.SCS_FINAL_COLOR_LDR);cap.set_editor_property('fov_angle',float(os.environ.get('FOV','80')));cap.set_editor_property('capture_every_frame',False)
        cap.capture_scene();u.RenderingLibrary.export_render_target(world,rt,'C:/Users/6336749/AppData/Local/Temp/lockdown_s4',n+'.png')
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
