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
    yield 20
    m=W(world,'WBP_Main3D')[0]
    try:
        tr=m.get_editor_property('widget_tree')
    except Exception as e:
        print('LK err',e);return
    def walk(x,d=0):
        t=''
        if isinstance(x,u.TextBlock):t=str(x.get_text()).replace('\n',' / ')[:50]
        print('LK',' '*d+x.get_name(),x.get_class().get_name(),str(x.get_visibility()).split('.')[-1][:12],t)
        if isinstance(x,u.PanelWidget):
            for i in range(x.get_children_count()):walk(x.get_child_at(i),d+1)
    walk(tr.get_editor_property('root_widget'))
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
