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
    gm.call_method('BeginShift',(False,));yield 40
    wc=u.load_class(None,'/Game/UI/WBP_Main3D.WBP_Main3D_C')
    ws=[]
    print('LK widgets',len(ws))
    if not ws:
        for a in u.GameplayStatics.get_all_actors_of_class(world,u.Actor):
            for c in a.get_components_by_class(u.WidgetComponent):
                w=c.get_editor_property('widget') if False else c.get_user_widget_object()
                if w and 'Main3D' in w.get_class().get_name():ws=[w]
        print('LK widgets via composants',len(ws))
    w=ws[0];t=w.get_editor_property('RadioTitle');print('LK titre depart',repr(str(t.get_editor_property('text'))))
    assert 'SAS B4 HORS TENSION' in str(t.get_editor_property('text'))
    gm.call_method('RequestPickup',('B2_Armoire',25.0));gm.call_method('RestoreExit',());yield 40
    print('LK titre apres',repr(str(t.get_editor_property('text'))));assert 'EN SERVICE' in str(t.get_editor_property('text'))
    print('LK PASS titre')
def check():
    if time.monotonic()-start>150:raise RuntimeError('timeout')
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
