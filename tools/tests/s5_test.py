import unreal as u,time,traceback,math
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
DV={'23':'DoorLocked','34':'ExitDoorLocked'}
def var(did):
    x=did.replace('b','').replace(' ','');return DV.get(x,'LockedB'+x)
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def run(world,gm,gs):
    P=lambda n:gs.get_editor_property(n)
    pc=u.GameplayStatics.get_player_controller(world,0);pawn=pc.get_controlled_pawn();cam=pawn.get_component_by_class(u.CameraComponent)
    cls=u.load_class(None,'/Game/Blueprints/BP_DoorLever.BP_DoorLever_C')
    levers=u.GameplayStatics.get_all_actors_of_class(world,cls);print('LK levers',len(levers));assert len(levers)==7
    gm.call_method('BeginShift',(False,));yield 5
    e0=P('Energy');print('LK energy',e0)
    def aim(lv):
        loc=lv.get_actor_location();fw=lv.get_actor_forward_vector()
        pawn.set_actor_location(u.Vector(loc.x+fw.x*150,loc.y+fw.y*150,92),False,False)
    def txt(lv):return str(lv.get_component_by_class(u.TextRenderComponent).get_editor_property('text'))
    def look(lv):
        loc=lv.get_actor_location();pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(cam.get_world_location(),u.Vector(loc.x,loc.y,60)))
    energy=e0
    for lv in sorted(levers,key=lambda a:a.get_actor_label()):
        did=str(lv.get_editor_property('DoorId'));nm=str(lv.get_editor_property('DoorName'));v=var(did)
        aim(lv);yield 12;look(lv);yield 5
        assert not P(v),(nm,'deja verrouillee');print('LK',nm,'zone',P('PlayerZoneId'),'lbl',txt(lv))
        assert 'OUVERTE' in txt(lv),txt(lv)
        for c in lv.get_components_by_class(u.StaticMeshComponent):print('LK comp',c.get_name(),c.get_collision_profile_name(),round(c.get_world_location().x),round(c.get_world_location().y),round(c.get_world_location().z),c.get_world_scale().x)
        a=cam.get_world_location();fwd=cam.get_forward_vector();print('LK cam',a,'rules',lv.get_editor_property('Rules'),'state',lv.get_editor_property('State'))
        r=u.SystemLibrary.line_trace_single(world,a,a+fwd*250,u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],u.DrawDebugTrace.NONE,True)
        t=r.to_tuple();print('LK trace',t[3],[x.get_name() for x in t if isinstance(x,u.Actor)],'fwd',fwd)
        pawn.call_method('PointerPress',());yield 2;pawn.call_method('PointerRelease',());yield 90
        print('LK after',P('Energy'),P('PlayerZoneId'),lv.get_editor_property('TargetAngle'),pawn.get_editor_property('LeverHandled'));assert P(v) is True,(nm,'non verrouillee');energy-=10;assert abs(P('Energy')-energy)<1e-6,(nm,P('Energy'),energy)
        assert 'VERROUILL' in txt(lv),txt(lv);ca=lv.get_editor_property('CurAngle');assert abs(ca-40)<0.5,(nm,'angle',ca)
        print('LK',nm,'verrouillee energie',P('Energy'),'lbl',txt(lv),'angle',round(ca,1))
        pawn.call_method('PointerPress',());yield 2;pawn.call_method('PointerRelease',());yield 90
        assert P(v) is False and abs(P('Energy')-energy)<1e-6,(nm,'rebascule');assert 'OUVERTE' in txt(lv) and abs(lv.get_editor_property('CurAngle')+40)<0.5
        print('LK',nm,'rebascule OK')
    lv=[a for a in levers if str(a.get_editor_property('DoorId'))=='b1 b2'][0];aim(lv);yield 12;look(lv);yield 5
    # hors de portee : le joueur est declare dans une autre zone
    gm.call_method('SetPlayerZone',(4,False));yield 3;e1=P('Energy')
    pawn.call_method('PointerPress',());yield 2;pawn.call_method('PointerRelease',());yield 10
    assert not P('LockedB12') and P('Energy')==e1 and 'port' in str(P('RadioMessage')),(P('RadioMessage'));print('LK hors portee OK',str(P('RadioMessage')))
    gm.call_method('SetPlayerZone',(1,True));yield 3
    # refus : energie a zero (terminal : 15 chacune)
    for d in ('b1 b5','b3 b6'):gm.call_method('RequestDoorToggle',(d,2))
    yield 3;print('LK energie',P('Energy'));assert P('Energy')==0.0 or P('Energy')<10
    pawn.call_method('PointerPress',());yield 2;pawn.call_method('PointerRelease',());yield 20
    assert not P('LockedB12') and 'insuffisante' in str(P('RadioMessage')),(P('LockedB12'),P('RadioMessage'));assert 'REFUS' in txt(lv),txt(lv)
    print('LK refus energie basse OK',txt(lv));yield 120;assert 'OUVERTE' in txt(lv),txt(lv)
    print('LK PASS S5')
def check():
    if time.monotonic()-start>240:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if 'gen' not in st:
        st['gen']=run(world,gm,gs);st['wait']=20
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
