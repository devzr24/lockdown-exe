import unreal as u,time,traceback
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
wc=u.load_class(None,'/Game/UI/WBP_Main.WBP_Main_C')
level.load_level('/Game/Maps/L_Night1')
start=time.monotonic();scn=0;phase=0;last='';t0=0
# (nom, verrou B2B3 au depart, ordres G1/G2 a t=0)
SC=[('rien',0,0,0),('G1+G2 sans verrou',0,1,1),('verrou B2B3 + G1+G2',1,1,1),('verrou + G1 puis G2 apres 4s',1,1,0)]
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    global scn,phase,last,t0
    if time.monotonic()-start>150:raise RuntimeError('timeout %s'%scn)
    world=ed.get_game_world()
    if not world:return
    gs=u.GameplayStatics.get_game_state(world)
    if not gs or not gs.get_editor_property('Ready'):return
    ws=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary')).call_method('GetAllWidgetsOfClass',(world,wc,True))
    if not ws:return
    w=ws[0].get_editor_property;prop=gs.get_editor_property
    def button(n):w(n).get_editor_property('on_clicked').broadcast()
    def door(n,v):w(n).set_is_checked(v);w(n).get_editor_property('on_check_state_changed').broadcast(v)
    def label(n):return str(w(n).get_text()).replace('\n',' / ')
    el=180-prop('Remaining')
    name,lock,g1,g2=SC[scn]
    if phase==0:
        if prop('Finished'):return
        button('FreeStart');u.GameplayStatics.set_global_time_dilation(world,6)
        if lock:door('DoorB2B3',True)
        phase=1;t0=el;last=''
        print('LK === %s'%name)
    if phase==1:
        if g1 or g2:
            if g1:button('TransmitMove')
            if g2:button('TransmitSecond')
        elif scn==3 and el>=4 and not prop('G2Waiting')==False:pass
        if scn==3 and el>=4 and phase==1:
            button('TransmitSecond')
        txt='%s | %s | %s'%(label('GroupReadout'),label('SecondReadout'),label('NightOutcome'))
        if txt!=last:
            print('LK t=%3d E=%5.1f relay=%d | %s'%(el,prop('Energy'),prop('RelayCount'),txt));last=txt
        if prop('CallPending'):button('Answer3')
        if prop('Finished'):
            print('LK FIN t=%d E=%.1f outcome=%s'%(el,prop('Energy'),label('NightOutcome')))
            scn+=1;phase=0
            if scn>=len(SC):print('LK DONE');end();return
            button('ReplayNight')
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
level.editor_request_begin_play()
