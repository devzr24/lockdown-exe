import unreal as u,time,os,csv,io
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]='0'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_k.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
start=time.monotonic();st={'tick':0,'phase':0}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    if time.monotonic()-start>120:print('LK FAIL timeout',st);end();return
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    st['tick']+=1
    if st['tick']<10:return
    p=gs.get_editor_property
    if st['phase']==0:
        gm.call_method('BeginShift',());st['phase']=1;return
    if st['phase']==1:
        print('LK pending',p('CallPending'),'relay',p('RelayCount'),'energy',p('Energy'))
        if not p('CallPending'):return
        pc=u.GameplayStatics.get_player_controller(world,0)
        st['e0']=p('Energy');st['r0']=p('RelayCount')
        pawn=u.GameplayStatics.get_player_pawn(world,0);print('LK pawn',pawn.get_class().get_name());pawn.call_method('AnswerCall',(2,))
        st['phase']=2;st['n']=0;return
    if st['phase']==2:
        st['n']+=1
        if st['n']<5:return
        print('LK after key: relay',p('RelayCount'),'energy',p('Energy'),'pending',p('CallPending'),str(p('CallResult')))
        ok=p('RelayCount')==st['r0']+1 and abs(st['e0']-p('Energy')-12)<1e-6
        print('LK PASS keys' if ok else 'LK FAIL keys');end()
handle=u.register_slate_post_tick_callback(lambda dt_:check())
u.EditorPythonScripting.set_keep_python_script_alive(True)
level.editor_request_begin_play()
