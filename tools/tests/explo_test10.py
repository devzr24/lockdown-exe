import unreal as u,time,traceback
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
u.get_default_object(gmc).set_editor_property('BalanceRow','Night1_Explo')
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow','Night1')
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def run(world,gm,gs):
    P=gs.get_editor_property
    cl=u.load_class(None,'/Game/Blueprints/BP_ExitPanel.BP_ExitPanel_C')
    panels={p.get_editor_property('Mode'):p for p in u.GameplayStatics.get_all_actors_of_class(world,cl)}
    def txt(m):
        d={}
        for t in panels[m].get_components_by_class(u.TextRenderComponent):d[t.get_name()]=str(t.get_editor_property('text')).replace('\n','|')
        return d
    gm.call_method('BeginShift',(False,));yield 8
    print('LK hors tension PAY',txt('PAY'),'MANUAL',txt('MANUAL'))
    assert 'HORS TENSION' in txt('PAY')['Label'] and 'ALIMENTER' in txt('PAY')['Cmd'] and '|' in txt('PAY')['Label']
    gm.call_method('BeginManualExit',());yield 20
    print('LK manuel en cours',txt('MANUAL'));assert 'MANUEL' in txt('MANUAL')['Label'] and 'ANNULER' in txt('MANUAL')['Cmd']
    gm.call_method('PowerExit',());yield 12
    print('LK en service PAY',txt('PAY'),'MANUAL',txt('MANUAL'));assert 'EN SERVICE' in txt('PAY')['Label'] and 'OUVERT' in txt('PAY')['Cmd'] and txt('MANUAL')['Cmd']=='PASSAGE OUVERT'
    print('LK PASS test10')
def check():
    if time.monotonic()-start>180:raise RuntimeError('timeout')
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
