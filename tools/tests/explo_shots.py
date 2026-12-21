import unreal as u,time,traceback
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
u.get_default_object(gmc).set_editor_property('BalanceRow','Night1_Explo')
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow','Night1')
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def cl(n):return u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
def aim(world,pawn,pos,target):
    pawn.set_actor_location(u.Vector(*pos),False,False)
    cam=pawn.get_component_by_class(u.CameraComponent);cp=cam.get_world_location()
    rot=u.MathLibrary.find_look_at_rotation(cp,u.Vector(*target));u.GameplayStatics.get_player_controller(world,0).set_control_rotation(rot)
SH=[('panneaux',(2770,980,92),(2770,1130,150)),('compteur_B4',(3250,1700,92),(3490,1700,170))]
def run(world,gm,gs):
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    gm.call_method('BeginShift',(False,));yield 30
    for name,pos,tgt in SH:
        aim(world,pawn,pos,tgt);yield 30
        u.AutomationLibrary.take_high_res_screenshot(1280,720,'explo_%s.png'%name);print('LK shot',name);yield 45
def check():
    if time.monotonic()-start>300:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=60
    if st['wait']>0:st['wait']-=1;return
    if st.get('busy'):return
    st['busy']=True
    try:st['wait']=next(st['gen'])
    except StopIteration:end()
    finally:st['busy']=False
st={}
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
