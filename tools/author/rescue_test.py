import unreal as u,time,traceback,os
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
wc=u.load_class(None,'/Game/UI/WBP_Main.WBP_Main_C')
level.load_level('/Game/Maps/L_Night1')
start=time.monotonic();phase=0;scenario=0
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    global phase,scenario
    if time.monotonic()-start>85:raise RuntimeError((scenario,phase))
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs:return
    prop=gs.get_editor_property
    if not prop('Ready'):return
    widgets=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary')).call_method('GetAllWidgetsOfClass',(world,wc,True))
    if not widgets:return
    assert len(widgets)==1
    w=widgets[0].get_editor_property
    now=u.GameplayStatics.get_time_seconds(world)
    def button(n):w(n).get_editor_property('on_clicked').broadcast()
    def door(n,v):w(n).set_is_checked(v);w(n).get_editor_property('on_check_state_changed').broadcast(v)
    def label(n):return str(w(n).get_text())
    if phase==0:
        if prop('Finished'):return
        assert prop('Energy')==100 and not prop('DoorLocked') and '2 personnes en B3' in label('GroupReadout'),(prop('Energy'),label('GroupReadout'))
        if scenario!=0:door('DoorB2B3',True)
        if scenario==2:
            button('TransmitMove');door('DoorB3B4',True)
        phase=1
    elif phase==1 and scenario==2 and now>2.2:
        assert prop('Energy')==77 and 'interrompu' in label('RadioReadout') and '2 personnes en B3' in label('GroupReadout'),(prop('Energy'),label('RadioReadout'))
        door('DoorB3B4',False);button('TransmitMove');phase=2
    elif phase==1 and now>4.25:
        button('TransmitMove');button('TransmitMove')
        assert prop('Energy')==(97 if scenario==0 else 87) and 'en route' in label('GroupReadout'),(prop('Energy'),label('RadioReadout'),label('GroupReadout'))
        phase=2
    elif phase==2 and now>(6.2 if scenario<2 else 4.2):
        if scenario==0:
            assert prop('Finished') and 'perdu' in label('GroupReadout') and 'perdue' in label('NightOutcome')
            print('LK open, group dead; replay');scenario=1;phase=0;button('ReplayNight')
        elif scenario==1:
            assert 'évacuées' in label('GroupReadout') and not prop('Finished')
            print('LK protected group evacuated, 87 units');u.GameplayStatics.set_global_time_dilation(world,20);phase=3
        else:
            assert 'évacuées' in label('GroupReadout') and prop('Energy')==74
            print('LK blocked route, second order succeeded; PASS');end()
    elif phase==3 and prop('Finished'):
        assert prop('Remaining')==0 and 'Aube' in label('NightOutcome') and prop('Energy')==87
        print('LK dawn reached, replay after victory');scenario=2;phase=0;button('ReplayNight')
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
level.editor_request_begin_play()

