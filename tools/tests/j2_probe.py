import unreal as u,time,traceback,os,csv,io,re
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]='0'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_story.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def comp(v):return re.findall(r'(?:ZoneId|Morale|Status)_\d+_[0-9A-F]+=("?[A-Za-z0-9.]+"?)',v.export_text())
def show(gs,tag):
    P=gs.get_editor_property
    print('LK',tag,'G1',comp(P('Group')),'G2',comp(P('SecondGroup')),'Fin',P('Finished'),'Rem',round(P('Remaining')),'Out',P('Outcome'),'Msg',str(P('RadioMessage'))[:50].encode('ascii','replace').decode())
def run(world,gm,gs):
    gm.call_method('BeginShift',(False,));yield 5
    u.GameplayStatics.set_global_time_dilation(world,6)
    last=None
    for i in range(400):
        yield 8
        if gs.get_editor_property('Remaining')<=108:
            for gid in ('G1','G2'):gm.call_method('RequestMove',(gid,'B4'))
        s=(comp(gs.get_editor_property('Group')),comp(gs.get_editor_property('SecondGroup')),gs.get_editor_property('Finished'))
        if s!=last:show(gs,'l%d'%i);last=s
        if gs.get_editor_property('Finished'):break
def check():
    if time.monotonic()-start>250:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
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
