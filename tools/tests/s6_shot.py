import unreal as u,time,traceback,os,csv,io
SC=os.environ.get('SC','intro')
if SC in('surv_wait','surv_walk','intro','end','wall0','wall1','wall3'):
    P='0'
else:P='1'
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]=P
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_j2s.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
OUT='C:/Users/6336749/AppData/Local/Temp/lockdown_s4'
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def cap(world,name,loc,tgt,fov=80):
    loc=u.Vector(*loc);tgt=u.Vector(*tgt)
    a=u.GameplayStatics.get_all_actors_of_class(world,u.SceneCapture2D)[0];c=a.get_component_by_class(u.SceneCaptureComponent2D)
    a.set_actor_location_and_rotation(loc,u.MathLibrary.find_look_at_rotation(loc,tgt),False,False)
    rt=u.RenderingLibrary.create_render_target2d(world,1280,720,u.TextureRenderTargetFormat.RTF_RGBA8)
    c.set_editor_property('texture_target',rt);c.set_editor_property('capture_source',u.SceneCaptureSource.SCS_FINAL_COLOR_LDR);c.set_editor_property('fov_angle',float(fov));c.set_editor_property('capture_every_frame',False)
    c.capture_scene();u.RenderingLibrary.export_render_target(world,rt,OUT,name+'.png');print('LK shot',name)
def wall(world,wname):
    if wname=='WBP_Main3D':
        sc=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_WallScreen.BP_WallScreen_C'))[0];return sc.get_component_by_class(u.WidgetComponent).get_user_widget_object()
    ws=WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/%s.%s_C'%(wname,wname)),True))
    scr=[a for a in u.GameplayStatics.get_all_actors_of_class(world,u.Actor) if a.get_actor_label()=='EcranMural'][0]
    wc=scr.get_component_by_class(u.WidgetComponent);wc.set_widget(ws[0]);return ws[0]
def run(world,gm,gs):
    p=gs.get_editor_property
    SURV=((2600,420,200),(2980,620,90))
    if SC=='intro':
        w=wall(world,'WBP_Intro');yield 20;cap(world,'j2_intro',(600,600,195),(600,78,195),90)
    elif SC=='end':
        gm.call_method('BeginShift',(False,));u.GameplayStatics.set_global_time_dilation(world,18)
        while not p('Finished'):
            if p('Remaining')<=106:
                for g in ('G1','G2'):gm.call_method('RequestMove',(g,'B4'))
            yield 10
        yield 30;w=wall(world,'WBP_End');yield 20;cap(world,'j2_end',(600,600,195),(600,78,195),90)
    elif SC=='wall0':
        w=wall(world,'WBP_Main3D');yield 20;cap(world,'s6_wall0',(600,600,195),(600,78,195),90)
    elif SC=='wall3':
        w=wall(world,'WBP_Main3D');gm.call_method('BeginShift',(False,));u.GameplayStatics.set_global_time_dilation(world,6)
        while p('Remaining')>150:yield 10
        u.GameplayStatics.set_global_time_dilation(world,1.0);yield 40;cap(world,'s7_early',(600,600,195),(600,78,195),90)
    elif SC=='wall1':
        w=wall(world,'WBP_Main3D');gm.call_method('BeginShift',(False,));u.GameplayStatics.set_global_time_dilation(world,6)
        while p('Remaining')>108:yield 10
        u.GameplayStatics.set_global_time_dilation(world,1.0);yield 40;cap(world,'s6_wall1',(600,600,195),(600,78,195),90)
        for g in ('G1',):gm.call_method('RequestMove',(g,'B4'))
        yield 40;cap(world,'s6_wall2',(600,600,195),(600,78,195),90)
    elif SC=='surv_wait':
        cap(world,'j2_surv_wait',*SURV);cap(world,'j2_surv_wait2',(1500,1500,200),(1800,1800,90),70)
    elif SC=='surv_walk':
        gm.call_method('BeginShift',(False,));u.GameplayStatics.set_global_time_dilation(world,6)
        while p('Remaining')>108:yield 10
        for g in ('G1','G2'):gm.call_method('RequestMove',(g,'B4'))
        yield 6;cap(world,'j2_walk1',(2700,300,200),(3000,900,90),90)
        yield 6;cap(world,'j2_walk2',(2700,300,200),(3000,1000,90),90)
    else:
        gm.call_method('BeginShift',(False,));u.GameplayStatics.set_global_time_dilation(world,18)
        while not p('Finished'):yield 10
        yield 60;cap(world,'j2_dead',*SURV)
def check():
    if time.monotonic()-start>200:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=60
    if st['wait']>0:st['wait']-=1;return
    try:st['wait']=next(st['gen'])
    except StopIteration:end()
st={}
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
