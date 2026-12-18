import unreal as u,time,traceback
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={}
DV={'23':'DoorLocked','34':'ExitDoorLocked'}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def run(world,gm,gs):
    P=lambda n:gs.get_editor_property(n)
    doors=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_Door.BP_Door_C'));print('LK doors',len(doors));assert len(doors)==9
    def by(did):return [d for d in doors if str(d.get_editor_property('DoorId'))==did]
    def blk(d):return d.get_component_by_class(u.BoxComponent).get_collision_enabled()
    gm.call_method('BeginShift',(False,));yield 5
    pc=u.GameplayStatics.get_player_controller(world,0);pawn=pc.get_controlled_pawn()
    def sweep(x0,y0,x1,y1):
        pawn.set_actor_location(u.Vector(x0,y0,92),False,True);yield 2
        pawn.set_actor_location(u.Vector(x1,y1,92),True,True);yield 2
        l=pawn.get_actor_location();st['pos']=(l.x,l.y)
    for g_ in sweep(1000,600,1400,600):yield g_
    print('LK B1->B2 porte ouverte : x =',round(st['pos'][0]));assert st['pos'][0]>1390
    gm.call_method('SetPlayerZone',(1,False));gm.call_method('RequestDoorToggle',('b1 b2',0));yield 80
    for g_ in sweep(1000,600,1400,600):yield g_
    print('LK B1->B2 porte fermee : x =',round(st['pos'][0]));assert st['pos'][0]<1180
    gm.call_method('RequestDoorToggle',('b1 b2',0));yield 80
    for g_ in sweep(3000,900,3000,1500):yield g_
    print('LK B3->B4 ouverte : y =',round(st['pos'][1]));assert st['pos'][1]>1490
    for g_ in sweep(600,900,600,1500):yield g_
    print('LK cloison pleine B1/B6 : y =',round(st['pos'][1]));assert st['pos'][1]<1180
    for g_ in sweep(1800,900,1800,1500):yield g_
    print('LK cloison pleine B2/B5 : y =',round(st['pos'][1]));assert st['pos'][1]<1180
    for g_ in sweep(300,300,-200,300):yield g_
    print('LK mur ouest : x =',round(st['pos'][0]));assert st['pos'][0]>40
    print('LK PASS J1 walk')
def check():
    if time.monotonic()-start>200:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=20
    if st['wait']>0:st['wait']-=1;return
    try:st['wait']=next(st['gen'])
    except StopIteration:end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
