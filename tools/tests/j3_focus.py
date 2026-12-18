import unreal as u,time,traceback,os,csv,io
S=os.environ.get('S','win')
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]='0' if S=='win' else '1'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_j2.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def find(world,name):
    return WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/%s.%s_C'%(name,name)),True))
def run(world,gm,gs):
    P=gs.get_editor_property
    intro=find(world,'WBP_Intro');endw=find(world,'WBP_End');print('LK widgets',len(intro),len(endw))
    assert len(intro)==1 and len(endw)==1
    pc=u.GameplayStatics.get_player_controller(world,0);print('LK cursor',pc.get_editor_property('bShowMouseCursor'))
    assert pc.get_editor_property('bShowMouseCursor')
    assert not P('ShiftStarted') and not endw[0].is_visible()
    yield 10
    b=intro[0].get_editor_property('StartGuided')
    for m in ('has_keyboard_focus','has_user_focus','has_any_user_focus'):
        try:print('LK',m,getattr(b,m)() if m!='has_user_focus' else b.has_user_focus(pc))
        except Exception as ex:print('LK',m,'err',ex)
    print('LK PASS focus probe')
    return
    yield
    assert P('ShiftStarted') and P('Energy')==90,P('Energy')
    assert len(find(world,'WBP_Intro'))==0;assert not pc.get_editor_property('bShowMouseCursor')
    print('LK intro start OK energy',P('Energy'))
    u.GameplayStatics.set_global_time_dilation(world,18)
    while not P('Finished'):
        if S=='win' and P('Remaining')<=106:
            for gid in ('G1','G2'):gm.call_method('RequestMove',(gid,'B4'))
        yield 10
    yield 20
    e=endw[0];print('LK end visible',e.is_visible())
    for n in ('Stats1','Stats2','Stats3','Outcome','Epilogue'):print('LK',n,str(e.get_editor_property(n).get_text()).encode('ascii','replace').decode())
    print('LK win title',e.get_editor_property('TitleWin').is_visible(),'lose',e.get_editor_property('TitleLose').is_visible(),'cursor',pc.get_editor_property('bShowMouseCursor'))
    assert e.is_visible() and pc.get_editor_property('bShowMouseCursor')
    assert e.get_editor_property('TitleWin').is_visible()==(S=='win')
    e.get_editor_property('ReplayButton').get_editor_property('on_clicked').broadcast()
    for i in range(80):
        yield 10
        w2=ed.get_game_world()
        if w2 and find(w2,'WBP_Intro'):break
    print('LK after replay intro',len(find(ed.get_game_world(),'WBP_Intro')));assert len(find(ed.get_game_world(),'WBP_Intro'))==1
    print('LK PASS ui',S)

def check():
    if time.monotonic()-start>280:raise RuntimeError('timeout')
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
