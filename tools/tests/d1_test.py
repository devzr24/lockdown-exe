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
    for did in ('b1 b2','b2 b3','b3 b4','b4 b5','b5 b6','b1 b5','b3 b6'):
        v=DV.get(did.replace('b','').replace(' ',''),'LockedB'+did.replace('b','').replace(' ',''))
        gm.call_method('SetPlayerZone',(int(did[1]),False))
        ds=by(did);assert ds,did
        for d in ds:assert abs(d.get_editor_property('CurPos')-211)<0.5 and blk(d)==u.CollisionEnabled.NO_COLLISION,(did,d.get_editor_property('CurPos'),blk(d))
        r=gm.call_method('RequestDoorToggle',(did,0));yield 300
        assert P(v) is True,did
        for d in ds:assert abs(d.get_editor_property('CurPos'))<0.5 and blk(d)==u.CollisionEnabled.QUERY_AND_PHYSICS,(did,'ferme',d.get_editor_property('CurPos'),blk(d))
        gm.call_method('RequestDoorToggle',(did,0));yield 300
        assert P(v) is False
        for d in ds:assert abs(d.get_editor_property('CurPos')-211)<0.5 and blk(d)==u.CollisionEnabled.NO_COLLISION,(did,'rouvert')
        print('LK porte',did,len(ds),'instance(s) OK')
    print('LK PASS J1 doors')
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
