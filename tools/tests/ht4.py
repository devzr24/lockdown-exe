import unreal as u,time,traceback
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();st={'t':0,'ph':0,'i':0,'T':0}
SEQ=('V','E','R','R','O','U','I','L','L','E','R','SpaceBar','B','Two','Hyphen','B','Three')
GRID=[(0.04+0.03*a,0.78+0.02*b) for b in range(11) for a in range(14)]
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
    wc=sc.get_component_by_class(u.WidgetComponent);cam=pawn.get_component_by_class(u.CameraComponent);w=wc.get_user_widget_object();box=w.get_editor_property('ConsoleInput')
    if t==200:w.get_editor_property('FreeStart').get_editor_property('on_clicked').broadcast()
    if st['ph']==0 and t>=210:
        T=st['T'];st['T']+=1;i=T//4
        if i>=len(GRID):print('LK no field found');end();return
        fx,fy=GRID[i];S=wc.get_world_location();k=0.3646
        if T%4==0:
            tgt=u.Vector(S.x+(fx*1920-960)*k,S.y,S.z-(fy*1080-540)*k);pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(cam.get_world_location(),tgt))
        if T%4==3 and box.is_hovered():
            print('LK field at',fx,fy);st['ph']=1;st['t']=0;return
    elif st['ph']==1:
        if t==2:pawn.call_method('PointerPress',())
        if t==5:pawn.call_method('PointerRelease',())
        if t==10:pawn.call_method('ToggleTyping',());print('LK typing',pawn.get_editor_property('Typing'))
        if t==15:
            st['seq']=list(SEQ)
        if 15<=t<15+3*len(SEQ):
            j=t-15
            if j%3==0:
                k=key(st['seq'][j//3]);p=u.InputKeyParams(key=k,event=u.InputEvent.IE_PRESSED,amount_depressed=1.0,delta=u.Vector(1,0,0),delta_time=0.016,num_samples=1,gamepad=False)
                print('LK ik',st['seq'][j//3],pc.input_key(p) if hasattr(pc,'input_key') else 'noattr')
            if j%3==1:
                k=key(st['seq'][j//3]);p=u.InputKeyParams(key=k,event=u.InputEvent.IE_RELEASED,amount_depressed=0.0,delta=u.Vector(0,0,0),delta_time=0.016,num_samples=1,gamepad=False);pc.input_key(p)
        if t==15+3*len(SEQ)+20:
            tx=str(box.get_text());print('LK text ->',repr(tx),[hex(ord(c)) for c in tx]);end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
