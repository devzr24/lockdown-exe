import unreal as u,time,traceback,os
SC=os.environ.get('SC','desk')
import csv,io
if SC=='red':
    dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
    rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]='1'
    o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_j3s.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue());assert dt.fill_from_csv_file(tmp,s_)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
OUT='C:/Users/6336749/AppData/Local/Temp/lockdown_s4'
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def cap(world,name,loc,tgt,fov=80):
    loc=u.Vector(*loc);tgt=u.Vector(*tgt)
    a=u.GameplayStatics.get_all_actors_of_class(world,u.SceneCapture2D)
    if a:a=a[0]
    else:
        tf=u.Transform(loc);a=u.GameplayStatics.begin_deferred_actor_spawn_from_class(world,u.SceneCapture2D,tf,u.SpawnActorCollisionHandlingMethod.ALWAYS_SPAWN);a=u.GameplayStatics.finish_spawning_actor(a,tf)
    c=a.get_component_by_class(u.SceneCaptureComponent2D)
    a.set_actor_location_and_rotation(loc,u.MathLibrary.find_look_at_rotation(loc,tgt),False,False)
    rt=u.RenderingLibrary.create_render_target2d(world,1280,720,u.TextureRenderTargetFormat.RTF_RGBA8)
    c.set_editor_property('texture_target',rt);c.set_editor_property('capture_source',u.SceneCaptureSource.SCS_FINAL_COLOR_LDR);c.set_editor_property('fov_angle',float(fov));c.set_editor_property('capture_every_frame',False)
    c.capture_scene();u.RenderingLibrary.export_render_target(world,rt,OUT,name+'.png');print('LK shot',name)
def run(world,gm,gs):
    p=gs.get_editor_property
    if SC=='lp':
        for a in u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_ZoneLight.BP_ZoneLight_C')):
            lc=a.get_component_by_class(u.PointLightComponent);c=lc.get_editor_property('light_color');print('LK zl',a.get_actor_label(),c.r,c.g,c.b,lc.get_editor_property('intensity'),'inf',a.call_method('GetInfection',()) if False else '')
        print('LK corr',p('CorruptionLevel'),p('Corruption'))
    if SC=='desk':
        cap(world,'j3_desk',(520,560,170),(115,800,90),80);yield 5
        cap(world,'j3_breaker',(330,330,150),(62,330,150),75)
    elif SC=='red':
        gm.call_method('BeginShift',(False,));u.GameplayStatics.set_global_time_dilation(world,18)
        while max(p('B%dInfection'%i) for i in range(1,7))<3:yield 10
        u.GameplayStatics.set_global_time_dilation(world,1.0);yield 40
        cap(world,'j3_red1',(1800,1200,300),(3000,1500,200),90);yield 5;cap(world,'j3_red2',(600,600,250),(1200,1200,300),90)
def check():
    if time.monotonic()-start>220:raise RuntimeError('timeout')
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
