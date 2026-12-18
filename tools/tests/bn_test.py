import unreal as u,time,traceback
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
level.editor_request_begin_play();start=time.monotonic();st={'p':0,'t':0}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    if time.monotonic()-start>120:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gs=u.GameplayStatics.get_game_state(world)
    if not gs or not gs.get_editor_property('Ready'):return
    st['t']+=1
    if st['t']<20:return
    cs=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_WallScreen.BP_WallScreen_C'))
    wc=cs[0].get_component_by_class(u.WidgetComponent);w=wc.get_user_widget_object()
    lab=str(w.get_editor_property('StatusBanner').get_text())
    if st['p']==0:
        print('LK before',lab);assert 'ATTENTE' in lab
        w.get_editor_property('FreeStart').get_editor_property('on_clicked').broadcast();st['p']=1;st['t']=0;return
    if st['p']==1:
        print('LK after',lab);assert 'EN COURS' in lab and gs.get_editor_property('ShiftStarted')
        st['p']=2;st['t']=0;u.GameplayStatics.set_global_time_dilation(world,40);return
    if st['p']==2 and gs.get_editor_property('Finished'):
        print('LK end',lab);assert 'TERMINÉE' in lab;print('LK PASS banner');end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
