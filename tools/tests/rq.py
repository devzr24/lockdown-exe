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
    def rq(did,zone,src=0):
        gm.call_method('SetPlayerZone',(zone,False));r=gm.call_method('RequestDoorToggle',(did,src));print('LK rq',did,'zone',zone,'src',src,'->',r,'energy',P('Energy'),'msg',str(P('RadioMessage'))[:60])
    for did,z in (('b1 b2',1),('b3 b6',3),('b3 b4',3),('b5 b6',5),('b4 b5',4),('b1 b5',1),('b2 b3',2)):
        rq(did,z);yield 30
    yield 600
    print('LK -- apres expiration')
    for did,z in (('b3 b6',6),('b3 b4',4),('b5 b6',6),('b3 b6',5)):
        rq(did,z);yield 30
    print('LK PASS probe')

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
