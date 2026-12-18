import unreal as u,time,traceback,math,csv,io,os
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]='0'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_j2s.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)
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
    cs=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_ChoiceSwitch.BP_ChoiceSwitch_C'))
    print('LK switches',len(cs));assert len(cs)==2
    byc={int(x.get_editor_property('Choice')):x for x in cs}
    def tx(x):return str(x.get_component_by_class(u.TextRenderComponent).get_editor_property('text')).replace('\n',' / ')
    def face(x,dist=130):
        loc=x.get_actor_location();pawn.set_actor_location(u.Vector(loc.x-dist,loc.y,92),False,False)
        yield 10
        pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(cam.get_world_location(),u.Vector(loc.x,loc.y,90)));yield 5
    print('LK avant',tx(byc[1]),'|',tx(byc[2]));assert 'verrouill' in tx(byc[1])
    for x in (byc[1],):
        yield from face(x);pawn.call_method('PointerPress',());yield 2;pawn.call_method('PointerRelease',());yield 10
    assert not P('Finished') and P('FinalChoice')==0,('choix hors aube accepte',P('FinalChoice'))
    for i in range(3):gm.call_method('RelaySignal',())
    u.GameplayStatics.set_global_time_dilation(world,12)
    while not P('ChoiceOpen'):yield 5
    u.GameplayStatics.set_global_time_dilation(world,1.0);yield 20
    print('LK ouvert',tx(byc[1]),'|',tx(byc[2]));assert 'PR' in tx(byc[1]) and 'SACRIFIER' in tx(byc[2])
    yield from face(byc[2]);pawn.call_method('PointerPress',());yield 2;pawn.call_method('PointerRelease',());yield 20
    print('LK fin',P('FinalChoice'),P('Phase'),str(P('Epilogue'))[:60]);assert P('FinalChoice')==2 and P('Phase')==4
    print('LK PASS CHOICE')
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
