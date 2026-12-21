import unreal as u,time,traceback,os
S=os.environ.get('S','manual')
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
    rot=u.MathLibrary.find_look_at_rotation(cp,u.Vector(*target));pc=u.GameplayStatics.get_player_controller(world,0);pc.set_control_rotation(rot)
def run(world,gm,gs):
    P=gs.get_editor_property
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    def press():
        pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 6
    def show(tag):print('LK',tag,'energy',P('Energy'),'powered',P('ExitPowered'),'doorLocked',P('ExitDoorLocked'),'manual',P('ManualExitRemaining'),'zone',P('PlayerZoneId'),'phase',P('Phase'),'hint',repr(str(P('HintText'))))
    gm.call_method('BeginShift',(False,));yield 5
    print('LK mode',gm.get_editor_property('ExploMode'),'night',gm.get_editor_property('NightLengthSeconds'),'spread',gm.get_editor_property('SpreadProbability'),'row',gm.get_editor_property('BalanceRow'))
    assert gm.get_editor_property('ExploMode')==True and gm.get_editor_property('NightLengthSeconds')==300.0 and abs(gm.get_editor_property('SpreadProbability')-0.04)<1e-6
    show('depart');assert P('Energy')==20.0 and not P('ExitPowered') and P('ExitDoorLocked')
    if S=='lever':
        aim(world,pawn,(2600,310,92),(2476,310,60));yield 12;assert P('PlayerZoneId')==3,P('PlayerZoneId')
        e0=P('Energy');yield from press();show('levier B3');assert P('DoorLocked') and P('Energy')==e0-10.0
        print('LK PASS lever');return
    aim(world,pawn,(2770,1000,92),(2770,1130,205));yield 10;assert P('PlayerZoneId')==3,P('PlayerZoneId')
    # paiement refuse : 20 < 30
    yield from press();show('paiement refuse');assert not P('ExitPowered') and P('Energy')==20.0 and 'Pas assez' in str(P('HintText'))
    if S=='pay':
        gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 3
        assert P('Energy')==45.0
        yield from press();show('apres paiement')
        assert P('ExitPowered') and not P('ExitDoorLocked') and P('Energy')==15.0 and P('Phase')==2 and str(P('HintText'))=='Sas en service.'
        print('LK PASS pay')
        return
    # commande manuelle
    aim(world,pawn,(2770,1000,92),(2770,1130,100));yield 3
    pawn.call_method('PointerPress',());yield 6;show('manuel lance');assert P('ManualExitRemaining')>0 and not P('ExitPowered')
    if S=='cancel':
        yield 12
        aim(world,pawn,(600,520,92),(600,700,92));t1=u.GameplayStatics.get_time_seconds(world)   # B1 : le joueur s'eloigne
        while u.GameplayStatics.get_time_seconds(world)-t1<1.6:yield 10
        show('apres depart de B3');assert P('ManualExitRemaining')==0 and not P('ExitPowered') and 'interrompue' in str(P('HintText'))
        aim(world,pawn,(2770,1000,92),(2770,1130,100));yield 10
        pawn.call_method('PointerPress',());yield 6;assert P('ManualExitRemaining')>0
        pawn.call_method('PointerRelease',());yield 6;show('annule au relachement');assert P('ManualExitRemaining')==0 and not P('ExitPowered')
        print('LK PASS cancel');return
    u.GameplayStatics.set_global_time_dilation(world,10)
    t0=u.GameplayStatics.get_time_seconds(world)
    while not P('ExitPowered') and u.GameplayStatics.get_time_seconds(world)-t0<40:yield 10
    u.GameplayStatics.set_global_time_dilation(world,1.0);yield 5
    show('manuel termine');assert P('ExitPowered') and not P('ExitDoorLocked') and P('Energy')==20.0 and P('Phase')==2
    print('LK PASS manual')
def check():
    if time.monotonic()-start>240:raise RuntimeError('timeout')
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
