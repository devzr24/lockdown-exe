import unreal as u,time,traceback,os
SC=os.environ.get('SC','menu')
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_MainMenu' if SC=='menu' else '/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def W(world,n):return WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/%s.%s_C'%(n,n)),False))
def run(world,gm,gs):
    pc=u.GameplayStatics.get_player_controller(world,0)
    if SC=='menu':
        yield 20
        m=W(world,'WBP_MainMenu');print('LK menu widgets',len(m),[x.is_in_viewport() for x in m]);assert len(m)==1 and m[0].is_in_viewport()
        print('LK cursor',pc.get_editor_property('bShowMouseCursor'))
        e0=gs.get_editor_property('ReduceEffects');m[0].call_method('OnOptions',());yield 5
        e1=gs.get_editor_property('ReduceEffects');lab=str(m[0].get_editor_property('OptionsButtonLabel').get_text());print('LK options',e0,e1,lab);assert e0!=e1
        m[0].call_method('OnOptions',());yield 5;assert gs.get_editor_property('ReduceEffects')==e0
        print('LK PASS MENU')
    else:
        yield 20
        print('LK paused avant',u.GameplayStatics.is_game_paused(world))
        pc.call_method('OpenPause',());yield 10
        pw=W(world,'WBP_Pause');print('LK pause widgets',len(pw),u.GameplayStatics.is_game_paused(world));assert len(pw)==1 and u.GameplayStatics.is_game_paused(world)
        pw[0].call_method('OnResume',());yield 10
        print('LK apres',u.GameplayStatics.is_game_paused(world),[x.is_in_viewport() for x in W(world,'WBP_Pause')]);assert not u.GameplayStatics.is_game_paused(world)
        assert not any(x.is_in_viewport() for x in W(world,'WBP_Pause'))
        gm.call_method('BeginShift',());yield 20
        t0=gs.get_editor_property('Remaining');pc.call_method('OpenPause',());yield 60;t1=gs.get_editor_property('Remaining')
        print('LK chrono fige',t0,t1);assert abs(t0-t1)<=2.01
        pw=W(world,'WBP_Pause');pw[0].call_method('OnResume',());yield 5
        print('LK PASS PAUSE')
def check():
    if time.monotonic()-start>120:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs:return
    if SC!='menu' and not gs.get_editor_property('Ready'):return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=20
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
