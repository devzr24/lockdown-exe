import unreal as u,time,traceback
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();st={'t':0,'i':0}
CMDS=['ferme b2-b3','ouvre B2 B3','FERME b2 et b3','verrouiller b2-b3','etat','verrouiller b2-b3','deverrouiller b2-b3','verrouiller B2 et B3','verrouiller b2 - b3','verrouiller B2-B3']
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    world=ed.get_game_world()
    if not world:return
    gs=u.GameplayStatics.get_game_state(world)
    if not gs or not gs.get_editor_property('Ready'):return
    st['t']+=1;t=st['t']
    sc=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_WallScreen.BP_WallScreen_C'))[0]
    w=sc.get_component_by_class(u.WidgetComponent).get_user_widget_object()
    if t==100:w.get_editor_property('FreeStart').get_editor_property('on_clicked').broadcast()
    if t>=110 and (t-110)%10==0:
        i=(t-110)//10
        if i>0:print('LK ->',CMDS[i-1],'|',str(w.get_editor_property('TerminalResult').get_text()),'| locked',gs.get_editor_property('DoorLocked'))
        if i>=len(CMDS):end();return
        w.get_editor_property('ConsoleInput').set_text(CMDS[i]);w.get_editor_property('SendLine').get_editor_property('on_clicked').broadcast()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
