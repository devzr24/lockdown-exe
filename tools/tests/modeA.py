import unreal as u,time,traceback
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
level.load_level('/Game/Maps/L_Night1');level.editor_request_begin_play();st={'t':0}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    world=ed.get_game_world()
    if not world:return
    gs=u.GameplayStatics.get_game_state(world)
    if not gs or not gs.get_editor_property('Ready'):return
    st['t']+=1
    if st['t']<30:return
    pc=u.GameplayStatics.get_player_controller(world,0)
    ws=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary')).call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_Main.WBP_Main_C'),True))
    fp=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_FPPawn.BP_FPPawn_C'))
    print('LK modeA pawn',pc.get_controlled_pawn().get_class().get_name(),'mode',gs.get_editor_property('ControlMode'),'WBP_Main',len(ws),'FPPawn',len(fp),'cursor',pc.get_editor_property('show_mouse_cursor'))
    assert len(ws)==1 and len(fp)==0 and gs.get_editor_property('ControlMode')==0
    print('LK PASS modeA');end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
