import unreal as u,time,traceback
u.get_default_object(u.load_class(None,"/Game/Blueprints/GM_Lockdown.GM_Lockdown_C")).set_editor_property("BalanceRow","Night1")  # FORCE_NIGHT1 : ancienne nuit
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def cl(n):return u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
def aim(world,pawn,pos,target):
    pawn.set_actor_location(u.Vector(*pos),False,False)
    cam=pawn.get_component_by_class(u.CameraComponent);cp=cam.get_world_location()
    rot=u.MathLibrary.find_look_at_rotation(cp,u.Vector(*target));pc=u.GameplayStatics.get_player_controller(world,0);pc.set_control_rotation(rot)
def run(world,gm,gs):
    P=gs.get_editor_property
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    gm.call_method('BeginShift',(False,));yield 5
    u.GameplayStatics.set_global_time_dilation(world,20)
    while P('Remaining')>70:yield 10
    u.GameplayStatics.set_global_time_dilation(world,1.0);yield 5
    e0=P('Energy');aim(world,pawn,(265,870,92),(155,870,120));yield 3
    pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 10
    st=P('Group').get_editor_property('Status').value
    print('LK radio G1 status',st,'energy',e0,'->',P('Energy'));assert st==1 and P('Energy')<e0
    print('LK PASS regression radio')
def check():
    if time.monotonic()-start>250:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=30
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
