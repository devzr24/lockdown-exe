import unreal as u,time,traceback,os
S=os.environ.get('S','manual')
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
u.get_default_object(gmc).set_editor_property('BalanceRow','Night1' if os.environ.get('OLD')=='1' else 'Night1_Explo')
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow','Night1')
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def cl(n):return u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
def aim(world,pawn,pos,target):
    pawn.set_actor_location(u.Vector(*pos),False,False)
    cam=pawn.get_component_by_class(u.CameraComponent);cp=cam.get_world_location()
    rot=u.MathLibrary.find_look_at_rotation(cp,u.Vector(*target));pc=u.GameplayStatics.get_player_controller(world,0);pc.set_control_rotation(rot)
def run(world,gm,gs):
    P=gs.get_editor_property
OLD=os.environ.get('OLD')=='1'
def run(world,gm,gs):
    P=gs.get_editor_property
    gm.call_method('BeginShift',(True,));yield 10
    print('LK guide energy',P('Energy'),'doorLocked',P('DoorLocked'),'msg',repr(str(P('RadioMessage'))),'explo',gm.get_editor_property('ExploMode'))
    if OLD:
        assert P('Energy')==90.0 and P('DoorLocked');print('LK PASS guide ancien');return
    assert P('Energy')==20.0 and not P('DoorLocked') and 'Fouillez' in str(P('RadioMessage'))
    u.GameplayStatics.set_global_time_dilation(world,15);t0=u.GameplayStatics.get_time_seconds(world)
    while u.GameplayStatics.get_time_seconds(world)-t0<120 and not P('CallPending'):yield 10
    u.GameplayStatics.set_global_time_dilation(world,1.0);yield 3
    print('LK callpending',P('CallPending'),'remaining',P('Remaining'));assert not P('CallPending')
    print('LK PASS guide explo')
def check():
    if time.monotonic()-start>200:raise RuntimeError('timeout')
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
