import unreal as u,time,traceback,os,csv,io
S=os.environ.get('S','walk')
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]='0' if S=='walk' else '1'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_j2.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def run(world,gm,gs):
    P=gs.get_editor_property
    sv=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_Survivor.BP_Survivor_C'));assert len(sv)==5,len(sv)
    modes=lambda:[int(a.get_editor_property('Mode')) for a in sv]
    home=[a.get_actor_location() for a in sv]
    print('LK modes init',modes());assert modes()==[0]*5
    gm.call_method('BeginShift',(False,));yield 5
    u.GameplayStatics.set_global_time_dilation(world,6)
    if S=='walk':
        while P('Remaining')>108:yield 10
        for gid in ('G1','G2'):gm.call_method('RequestMove',(gid,'B4'))
        yield 12;print('LK modes moving',modes(),[a.get_actor_location().y for a in sv]);assert 1 in modes()
        seen_hidden=False;t=0
        while not P('Finished') and t<300:
            yield 10;t+=1
            if t%3==0:
                for gid,idx in (('G1',0),('G2',2)):
                    if modes()[idx]==0:gm.call_method('RequestMove',(gid,'B4'))
            if all(a.get_editor_property('hidden') for a in sv):seen_hidden=True;break
        print('LK modes after',modes(),'hidden',[a.get_editor_property('hidden') for a in sv],'locs',[(round(a.get_actor_location().x),round(a.get_actor_location().y)) for a in sv])
        assert modes()==[3]*5,modes()
        # attendre la fin puis rejouer
        while not P('Finished'):yield 20
        print('LK lvlname',u.GameplayStatics.get_current_level_name(world,True),u.GameplayStatics.get_current_level_name(world,False));gm.call_method('Replay',())
        for i in range(60):
            yield 10
            world=ed.get_game_world()
            if not world:continue
            gs=u.GameplayStatics.get_game_state(world)
            if not gs:continue
            P=gs.get_editor_property
            sv=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_Survivor.BP_Survivor_C'))
            if len(sv)==5 and P('Ready'):break
        yield 20;print('LK world',world.get_name(),u.SystemLibrary.get_path_name(world));print('LK n after replay',len(sv),'Fin',P('Finished'),'Started',P('ShiftStarted'))
        modes=lambda:[int(a.get_editor_property('Mode')) for a in sv]
        print('LK after replay',modes(),[round(a.get_actor_location().x) for a in sv],'Fin',P('Finished'))
        assert modes()==[0]*5 and not any(a.get_editor_property('hidden') for a in sv)
        print('LK PASS walk')
    else:
        while not P('Finished'):yield 20
        yield 10;print('LK modes dead',modes(),P('Outcome'));assert modes()==[2]*5,modes()
        print('LK PASS dead')
def check():
    if time.monotonic()-start>280:raise RuntimeError('timeout')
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
