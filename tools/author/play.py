import unreal as u,time,traceback
from pathlib import Path
import os
level=u.get_editor_subsystem(u.LevelEditorSubsystem)
ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
gmclass=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
gsclass=u.load_class(None,'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C')
wc=u.load_class(None,'/Game/UI/WBP_Main.WBP_Main_C')
level.load_level('/Game/Maps/L_Night1')
start=time.monotonic(); stage=0
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    global stage,locktime
    world=ed.get_game_world()
    if time.monotonic()-start>65:raise RuntimeError('Play timed out at '+str(stage))
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs:return
    assert gm.get_class()==gmclass and gs.get_class()==gsclass,(gm,gs)
    def prop(k):return gs.get_editor_property(k)
    if not prop('Ready'):return
    widgets=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary')).call_method('GetAllWidgetsOfClass',(world,wc,True));assert len(widgets)==1,widgets
    widget=widgets[0];box=widget.get_editor_property('DoorB2B3')
    def click(flag):
        box.set_is_checked(flag)
        # Slate dispatches the same component delegate for a player toggle.
        box.get_editor_property('on_check_state_changed').broadcast(flag)
    now=u.GameplayStatics.get_time_seconds(world)
    if stage==0:
        assert prop('Energy')==100
        if now<2.2:return
        assert prop('B3Infection')==1 and not prop('DoorLocked')
        print('LK fresh session, B3 infected on first open step')
        click(True);assert prop('Energy')==90
        stage=1;locktime=now
    elif stage==1 and now-locktime>2:
        click(False);assert prop('Energy')==90 and not prop('DoorLocked')
        click(True);assert prop('Energy')==80 and prop('DoorLocked')
        stage=2;locktime=now
    elif stage==2 and now-locktime>6.5:
        assert prop('DoorLocked') and prop('B3Infection')==1
        print('LK previous deadline did not release new lock');stage=3
    elif stage==3:
        age=now-locktime
        if prop('DoorLocked'):
            assert age<8.2,age
            return
        assert 7.95<=age<=8.2 and prop('Energy')==80,age
        print('LK measured hold seconds '+str(age));print('LK PASS');end()


def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
level.editor_request_begin_play()



