import unreal as u,time,traceback,os,csv,io
P=os.environ.get('P','0')
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]=P
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_a.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)  # en memoire seulement, jamais sauvegarde
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
MAP=os.environ.get('MAP','/Game/Maps/L_Night1_3D')
assert level.load_level(MAP)
start=time.monotonic();st={'phase':0,'tick':0,'seen2':None}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    if time.monotonic()-start>120:raise RuntimeError('timeout %s'%st)
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    st['tick']+=1
    if st['tick']<10:return
    p=gs.get_editor_property;g=gm.get_editor_property
    now=u.GameplayStatics.get_time_seconds(world)
    if st['phase']==0:
        print('LK pre',p('Phase'),repr(str(p('ObjectiveText'))),g('NightLengthSeconds'),g('DawnChoiceSeconds'),g('ExitOpenSeconds'),g('DoorHoldSeconds'),g('RelayCost'),p('RequiredSignals'))
        assert int(p('Phase'))==0 and str(p('ObjectiveText'))=='' and not p('ShiftStarted')
        assert g('NightLengthSeconds')==120 and g('DawnChoiceSeconds')==30 and g('ExitOpenSeconds')==45 and g('DoorHoldSeconds')==25 and g('RelayCost')==12 and p('RequiredSignals')==3
        gm.call_method('BeginShift',())
        assert p('ShiftStarted') and int(p('Phase'))==1 and str(p('ObjectiveText'))=='Fermez les portes',(int(p('Phase')),str(p('ObjectiveText')))
        u.GameplayStatics.set_global_time_dilation(world,18);st['t0']=g('NightStart');st['phase']=1;print('LK started t0',st['t0']);return
    el=now-st['t0']
    if st['phase']==1:
        ph=int(p('Phase'))
        if ph==1 and el<44.0:return
        if ph==1:
            if el<46.5:return
            raise AssertionError('B4 phase 2 not reached at el=%.1f'%el)
        assert ph==2,ph
        print('LK phase2 at el=%.2f'%el,repr(str(p('ObjectiveText'))))
        assert 44.9<=el<=46.0 and str(p('ObjectiveText')).startswith('B4 ouverte')
        st['phase']=2;return
    if st['phase']==2:
        if not p('Finished'):
            assert int(p('Phase')) in (2,3),int(p('Phase'));return
        print('LK end el=%.1f phase=%d finished=%s remaining=%s obj=%r outcome=%r'%(el,int(p('Phase')),p('Finished'),p('Remaining'),str(p('ObjectiveText')),str(p('Outcome'))))
        assert int(p('Phase'))==4 and 118<=el<=123,(int(p('Phase')),el)
        print('LK PASS A');end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
level.editor_request_begin_play()
