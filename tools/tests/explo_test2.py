import unreal as u,time,traceback,os,csv,io
u.get_default_object(u.load_class(None,"/Game/Blueprints/GM_Lockdown.GM_Lockdown_C")).set_editor_property("BalanceRow","Night1")  # FORCE_NIGHT1 : ancienne nuit
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('StartEnergy')]='20'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_e2.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def cl(n):return u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
def pickups(world):return u.GameplayStatics.get_all_actors_of_class(world,cl('BP_Pickup'))
def aim(world,pawn,pos,target):
    pawn.set_actor_location(u.Vector(*pos),False,False)
    cam=pawn.get_component_by_class(u.CameraComponent);cp=cam.get_world_location()
    rot=u.MathLibrary.find_look_at_rotation(cp,u.Vector(*target));pc=u.GameplayStatics.get_player_controller(world,0);pc.set_control_rotation(rot)
def run(world,gm,gs):
    P=gs.get_editor_property
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    def press():
        pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 5
    gm.call_method('BeginShift',(False,));yield 5
    print('LK ExploMode defaut',gm.get_editor_property('ExploMode'),'energy',P('Energy'),'pickups',len(pickups(world)))
    assert gm.get_editor_property('ExploMode')==False and len(pickups(world))==3
    label=pickups(world)[0].get_component_by_class(u.TextRenderComponent).get_editor_property('text');print('LK label',label)
    # 1. ExploMode faux : refus, objet conserve
    e0=P('Energy');assert e0==20.0,e0;aim(world,pawn,(1800,820,92),(1800,1000,25));yield 3
    yield from press()
    print('LK mode faux : energy',e0,'->',P('Energy'),'pickups',len(pickups(world)));assert P('Energy')==e0 and len(pickups(world))==3
    # 2. ExploMode vrai (ligne Night1_Explo), energie 20
    gm.set_editor_property('BalanceRow','Night1_Explo');gm.call_method('InitExplo',());yield 3
    print('LK ExploMode',gm.get_editor_property('ExploMode'),'Max',gm.get_editor_property('MaxEnergy'),'RestoreExitCost',gm.get_editor_property('RestoreExitCost'),'Manual',gm.get_editor_property('ManualExitSeconds'))
    assert gm.get_editor_property('ExploMode')==True and gm.get_editor_property('MaxEnergy')==100.0 and gm.get_editor_property('RestoreExitCost')==30.0
    aim(world,pawn,(1800,820,92),(1800,1000,25));yield 3
    yield from press();yield 5
    print('LK visee : energy',P('Energy'),'hint',P('HintText'),'taken',P('LootTaken'),'pickups',len(pickups(world)))
    assert P('Energy')==45.0 and 'B2_Armoire;' in str(P('LootTaken')) and len(pickups(world))==2
    assert str(P('HintText'))=='Batterie : +25. Réserve 45/100.',P('HintText')
    # 3. doublon, plafond, reserve pleine
    r=gm.call_method('RequestPickup',('B2_Armoire',25.0));print('LK doublon',r,'energy',P('Energy'));assert P('Energy')==45.0
    gm.call_method('RequestPickup',('T1',25.0));print('LK T1 energy',P('Energy'));assert P('Energy')==70.0
    gm.call_method('RequestPickup',('T2',50.0));print('LK T2 plafond energy',P('Energy'),'hint',P('HintText'));assert P('Energy')==100.0 and str(P('HintText'))=='Batterie : +30. Réserve 100/100.',P('HintText')
    gm.call_method('RequestPickup',('T3',15.0));print('LK T3 pleine energy',P('Energy'),'hint',P('HintText'),'taken',P('LootTaken'))
    assert P('Energy')==100.0 and 'T3;' not in str(P('LootTaken')) and 'pleine' in str(P('HintText'))
    t0=u.GameplayStatics.get_time_seconds(world)
    while u.GameplayStatics.get_time_seconds(world)-t0<6:yield 10
    print('LK hint apres 6 s',repr(str(P('HintText'))));assert str(P('HintText'))==''
    ws=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary')).call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_Hud.WBP_Hud_C'),True))
    print('LK HUD widgets',len(ws),[str(w.get_editor_property('HintBanner').get_text()) for w in ws])
    print('LK PASS step2')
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
