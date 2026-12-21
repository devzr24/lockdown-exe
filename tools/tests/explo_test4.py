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
def run(world,gm,gs):
    P=gs.get_editor_property
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    def press():
        pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 6
    def show(tag):print('LK',tag,'energy',P('Energy'),'powered',P('ExitPowered'),'arrived',P('ArrivedCount'),'g1w',P('G1Waiting'),'g2w',P('G2Waiting'),'finished',P('Finished'),'choice',P('ChoiceOpen'),'phase',P('Phase'),'hint',repr(str(P('HintText'))),'radio',repr(str(P('RadioMessage'))))
    gm.call_method('BeginShift',(False,));yield 5
    G1=((3140,560,92),(3140,680,115));G2=((1830,1860,92),(1830,1980,115))
    aim(world,pawn,G1[0],G1[1]);yield 10
    yield from press();show('G1 sas ferme');assert P('ArrivedCount')==0 and not P('G1Waiting') and 'Redonnez' in str(P('HintText')),'refus attendu'
    gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 3
    gm.call_method('RestoreExit',());yield 5
    assert P('ExitPowered') and P('Energy')==15.0
    yield from press();show('G1 envoye');assert P('ArrivedCount')==2,'G1 devrait etre sauve'
    assert not P('Finished')
    aim(world,pawn,G2[0],G2[1]);yield 10
    yield from press();show('G2 envoye');assert P('ArrivedCount')==5,'G2 devrait etre sauve'
    yield 40;show('apres 2 groupes');print('LK outcome',repr(str(P('Outcome'))),'epilogue',repr(str(P('Epilogue'))));assert P('Finished') and 'Aube' in str(P('Outcome'))
    print('LK PASS step4');return
    print('LK groups',P('Group').to_tuple(),P('SecondGroup').to_tuple());gm.call_method('CheckEarlyEnd',());yield 20;show('apres CheckEarlyEnd');print('LK epilogue',repr(str(P('Epilogue'))),'finaldec',P('FinalDecision'),'rem',P('ChoiceRemaining'))
    cs=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_ExitCounter'))[0]
    print('LK compteur',cs.get_components_by_class(u.TextRenderComponent)[0].get_editor_property('text'))
    # RequestMove (porte logique) depuis le test
    gm.call_method('Dawn',());yield 30;show('apres Dawn');print('LK epilogue2',repr(str(P('Epilogue'))),'finaldec',P('FinalDecision'),'rem',P('ChoiceRemaining'),'outcome',repr(str(P('Outcome'))))
    print('LK PASS step4')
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
