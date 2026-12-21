import unreal as u,time,os
S=os.environ.get('S','explo')
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
row='Night1_Explo' if S=='explo' else 'Night1'
u.get_default_object(gmc).set_editor_property('BalanceRow',row)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={}
def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow','Night1')
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def find(world,label):
    return [a for a in u.GameplayStatics.get_all_actors_of_class(world,u.Actor) if a.get_actor_label()==label][0]
def run(world,gm,gs):
    gm.call_method('BeginShift',(False,));yield 10
    mode=gm.get_editor_property('ExploMode')
    for lab in ('EcranMural','AideMurale'):
        a=find(world,lab);hid=a.get_editor_property('hidden')
        print('LK',S,lab,'ExploMode',mode,'hidden',hid,'collision',a.get_actor_enable_collision())
        if S=='explo':assert mode and hid and not a.get_actor_enable_collision(),lab
        else:assert (not mode) and (not hid) and a.get_actor_enable_collision(),lab
    for lab,want in (('Sig_B1_Explo',mode),('Sig_B1B2',not mode)):
        a=find(world,lab);hid=a.get_editor_property('hidden');print('LK',S,lab,'hidden',hid)
        assert hid==(not want),lab
    print('LK PASS',S)
def check():
    if time.monotonic()-start>120:print('LK FAIL timeout');end();return
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=30
    if st['wait']>0:st['wait']-=1;return
    try:st['wait']=next(st['gen'])
    except StopIteration:end()
    except Exception as e:
        import traceback;print('LK FAIL',traceback.format_exc());end()
handle=u.register_slate_post_tick_callback(lambda dt:check())
u.EditorPythonScripting.set_keep_python_script_alive(True)


