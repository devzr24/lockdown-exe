import unreal as u,time,traceback
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();st={'t':0,'ph':0}
def key(n):
    k=u.Key();k.set_editor_property('key_name',n);return k
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    world=ed.get_game_world()
    if not world:return
    gs=u.GameplayStatics.get_game_state(world)
    if not gs or not gs.get_editor_property('Ready'):return
    st['t']+=1;t=st['t']
    pc=u.GameplayStatics.get_player_controller(world,0);pawn=pc.get_controlled_pawn()
    sc=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_WallScreen.BP_WallScreen_C'))[0]
    wc=sc.get_component_by_class(u.WidgetComponent);cam=pawn.get_component_by_class(u.CameraComponent);w=wc.get_user_widget_object()
    if t==200:
        w.get_editor_property('FreeStart').get_editor_property('on_clicked').broadcast()
        S=wc.get_world_location();k=0.3646
        bx=w.get_editor_property('ConsoleInput');geo=bx.get_cached_geometry();sz=u.SlateBlueprintLibrary.get_local_size(geo);ab=u.SlateBlueprintLibrary.local_to_absolute(geo,u.Vector2D(sz.x/2,sz.y/2));print('LK geo',sz,ab,wc.get_draw_size())
        fx,fy=ab.x/1920.0,ab.y/1080.0
        tgt=u.Vector(S.x+(fx*1920-960)*k,S.y,S.z-(fy*1080-540)*k)
        pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(cam.get_world_location(),tgt))
    if t==215:pawn.call_method('PointerPress',())
    if t==218:pawn.call_method('PointerRelease',())
    if t==225:
        pawn.call_method('ToggleTyping',());print('LK typing',pawn.get_editor_property('Typing'))
    if t==230:
        for n in ('V','E','R','R','O','U','I','L','L','E','R','SpaceBar','B','Two','Hyphen','B','Three'):pawn.call_method('ForwardKey',(key(n),))
    if t==245:
        tx=str(w.get_editor_property('ConsoleInput').get_text());print('LK text ->',repr(tx),[hex(ord(c)) for c in tx])
        pawn.call_method('ForwardKey',(key('BackSpace'),))
    if t==255:
        print('LK after backspace ->',repr(str(w.get_editor_property('ConsoleInput').get_text())))
        pawn.call_method('ToggleTyping',());print('LK typing',pawn.get_editor_property('Typing'));end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
