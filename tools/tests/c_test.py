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
    lv=[x for x in levers if str(x.get_editor_property('DoorId'))=='b1 b2'][0];aim(lv);yield 12;look(lv);yield 5
    pawn.call_method('PointerPress',());yield 2;pawn.call_method('PointerRelease',());yield 40
    assert P('LockedB12') is True and abs(P('Energy')-(e0-10))<1e-6,(P('Energy'));print('LK verrou paye',P('Energy'))
    for i in range(3):
        pawn.call_method('PointerPress',());yield 2;pawn.call_method('PointerRelease',());yield 20
        assert P('LockedB12') is True and abs(P('Energy')-(e0-10))<1e-6,(i,P('LockedB12'),P('Energy'))
    print('LK levier verrouille sans effet OK',P('Energy'),txt(lv))
    # radio : refus gratuit. B4 s'ouvre a 45 s
    u.GameplayStatics.set_global_time_dilation(world,12)
    while P('Remaining')>120-46:yield 5
    u.GameplayStatics.set_global_time_dilation(world,1.0);yield 5
    seen_ref=False;seen_acc=False
    for k in range(40):
        e1=P('Energy');gm.call_method('RequestMove',('G2','B4'));yield 3
        msg=str(P('RadioMessage'));d=e1-P('Energy')
        sg=P('SecondGroup');print('LK G2 essai',k,'delta',d,msg[:30],'moral',sg.get_editor_property('Morale'),'status',sg.get_editor_property('Status'),'rem',round(P('Remaining')))
        if 'refuse' in msg:
            assert abs(d)<1e-6,('refus facture',d);seen_ref=True
        elif abs(d-3)<1e-6:seen_acc=True;break
        yield 2
    print('LK ref',seen_ref,'acc',seen_acc);assert seen_acc
    print('LK PASS C1')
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
