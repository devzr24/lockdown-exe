import unreal as u,time,traceback,os,csv,io
P=os.environ.get('P','0')
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]=P
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_story.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)  # en m�moire seulement, jamais sauvegard�
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
wc=u.load_class(None,'/Game/UI/WBP_Main.WBP_Main_C')
level.load_level('/Game/Maps/L_Night1')
start=time.monotonic();phase=0;scn=0;calls=0;early=False
# (propagation, depart guide, relais voulus) ; la relève ouvre B4 à 70 s
SC=[(0.0,True,False),(0.0,False,True),(0.0,True,True)] if P=='0' else [(1.0,False,False)]
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    global phase,scn,calls,early
    if time.monotonic()-start>300:raise RuntimeError((scn,phase))
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    ws=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary')).call_method('GetAllWidgetsOfClass',(world,wc,True))
    if not ws:return
    assert len(ws)==1
    w=ws[0].get_editor_property;prop=gs.get_editor_property
    def button(n):w(n).get_editor_property('on_clicked').broadcast()
    def label(n):return str(w(n).get_text())
    if scn>=len(SC):print('LK PASS');end();return
    p,guided,relays=SC[scn]
    el=180-prop('Remaining')
    if phase==0:
        if prop('Finished') or prop('ShiftStarted'):return
        assert prop('Energy')==100 and prop('RequiredSignals')==3 and prop('RelayCount')==0 and prop('Remaining')==180
        assert abs(gm.get_editor_property('SpreadProbability')-float(P))<1e-6
        button('GuideStart' if guided else 'FreeStart');button('FreeStart')
        assert prop('ShiftStarted') and prop('Energy')==(90 if guided else 100),prop('Energy')
        u.GameplayStatics.set_global_time_dilation(world,18);calls=0;early=False;phase=1
        print('LK start',scn,prop('Energy'));return
    if phase==1:
        if prop('CallPending') and relays and calls<3:
            button('Answer2' if calls<2 else 'Answer1');calls+=1
        if p>0:
            if prop('Finished'):
                print('LK end',scn,label('StoryResult'),label('NightOutcome'))
                assert 'SILENCE' in label('StoryResult') and not prop('FinalDecision') and el<70
                print('LK PASS');end()
            return
        if not early and el>=3:
            e0=prop('Energy');button('TransmitMove')
            assert prop('Energy')==e0 and 'fermée' in label('RadioReadout') and 'perdu' not in label('GroupReadout'),label('RadioReadout')
            print('LK early order refused',scn);early=True
        if el>=72 and not prop('Finished') and 'vacu' not in label('GroupReadout'):
            button('TransmitMove');button('TransmitSecond')
        if not prop('Finished'):return
        print('LK end',scn,prop('RelayCount'),label('StoryResult'),label('NightOutcome'),prop('Energy'))
        assert '5 survivants' in label('NightOutcome') and prop('Remaining')==0
        if not relays:
            assert 'ÉVACUATION' in label('StoryResult') and not prop('FinalDecision') and prop('Energy')==(90-6)
        else:
            assert prop('RelayCount')==3 and prop('FinalDecision') and not w('ReplayNight').get_is_enabled()
            button('NetworkEnd' if scn==1 else 'EvacEnd');button('EvacEnd' if scn==1 else 'NetworkEnd')
            assert not prop('FinalDecision') and ('RÉSEAU REPRIS' if scn==1 else 'ÉVACUATION') in label('StoryResult'),label('StoryResult')
            print('LK chosen',label('StoryResult'))
        scn+=1;phase=0;button('ReplayNight')
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
level.editor_request_begin_play()
