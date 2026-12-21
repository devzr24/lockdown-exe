import unreal as u,time,traceback
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
u.get_default_object(gmc).set_editor_property('BalanceRow','Night1_Explo')
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow','Night1')
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def cl(n):return u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
def run(world,gm,gs):
    P=gs.get_editor_property
    gm.call_method('BeginShift',(False,));yield 5
    r=gm.call_method('RestoreExit',());print('LK GM.RestoreExit ->',r,'hint',repr(str(P('HintText'))),'powered',P('ExitPowered'))
    panels=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_ExitPanel'))
    print('LK panels',[(p.get_actor_label(),str(p.get_editor_property('Mode')),p.get_actor_location().x,p.get_actor_location().y) for p in panels])
    for p in panels:
        if str(p.get_editor_property('Mode'))=='PAY':
            p.call_method('Interact',());yield 5;print('LK panel.Interact hint',repr(str(P('HintText'))))
            print('LK label',p.get_component_by_class(u.TextRenderComponent).get_editor_property('text'))
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    pawn.set_actor_location(u.Vector(2745,1050,92),False,False)
    cam=pawn.get_component_by_class(u.CameraComponent);cp=cam.get_world_location()
    rot=u.MathLibrary.find_look_at_rotation(cp,u.Vector(2745,1160,140));pc=u.GameplayStatics.get_player_controller(world,0);pc.set_control_rotation(rot);yield 10
    hit=u.SystemLibrary.line_trace_single(world,cp,cp+rot.get_forward_vector()*300,u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[pawn],u.DrawDebugTrace.NONE,True)
    print('LK trace',hit.to_tuple() if hasattr(hit,'to_tuple') else hit)
    pn=[p for p in panels if str(p.get_editor_property('Mode'))=='PAY'][0]
    for bx in pn.get_components_by_class(u.BoxComponent):
        print('LK box',bx.get_name(),bx.get_world_location(),bx.get_scaled_box_extent(),bx.get_collision_enabled(),bx.get_collision_response_to_channel(u.CollisionChannel.ECC_VISIBILITY))
    pk=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_Pickup'))[0]
    for bx in pk.get_components_by_class(u.BoxComponent):
        print('LK pickup box',bx.get_name(),bx.get_world_location(),bx.get_scaled_box_extent(),bx.get_collision_enabled(),bx.get_collision_response_to_channel(u.CollisionChannel.ECC_VISIBILITY))
    print('LK cam',cp,'target',u.Vector(2745,1160,140))
def check():
    if time.monotonic()-start>120:raise RuntimeError('timeout')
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
