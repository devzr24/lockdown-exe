import unreal as u,time,traceback,os
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={'t':0,'ph':0}
KEY=u.Key();KEY.set_editor_property('key_name','LeftMouseButton');print('LK KEY',KEY.export_text(),u.InputLibrary.key_is_valid(KEY) if hasattr(u,'InputLibrary') else '?')
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    if time.monotonic()-start>220:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gs=u.GameplayStatics.get_game_state(world)
    if not gs or not gs.get_editor_property('Ready'):return
    st['t']+=1
    pc=u.GameplayStatics.get_player_controller(world,0);pawn=pc.get_controlled_pawn()
    sc=u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_WallScreen.BP_WallScreen_C'))[0]
    wc=sc.get_component_by_class(u.WidgetComponent);wic=pawn.get_component_by_class(u.WidgetInteractionComponent);cam=pawn.get_component_by_class(u.CameraComponent)
    if st['ph']==0 and st['t']>200:
        wc.get_user_widget_object().get_editor_property('FreeStart').get_editor_property('on_clicked').broadcast()
        u.GameplayStatics.set_global_time_dilation(world,4);st['ph']=5;st['t']=0;return
    if st['ph']==5:
        r=gs.get_editor_property('Remaining')
        if r==st.get('lr'):st['same']=st.get('same',0)+1
        else:st['same']=0;st['lr']=r
        if r<=125 and st['same']>40:
            st['txt0']=str(wc.get_user_widget_object().get_editor_property('RadioReadout').get_text())
            u.GameplayStatics.set_global_time_dilation(world,1.0);st['ph']=1;st['t']=0;st['i']=0;st['grid']=[(0.2,0.60+0.02*b) for b in range(0,20)]
        return
    if st['ph']==1:
        fx,fy=st['grid'][st['i']];S=wc.get_world_location();k=0.3646
        t=st['t']
        if t==1:
            tgt=u.Vector(S.x+(fx*1920-960)*k,S.y,S.z-(fy*1080-540)*k)
            pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(cam.get_world_location(),tgt))
        if t==4:
            w=wc.get_user_widget_object();hv=[n for n in ('TransmitMove','TransmitSecond') if w.get_editor_property(n).is_hovered()]
            cr=pc.get_control_rotation();cw=cam.get_world_rotation();print('LK rot',round(cr.pitch),round(cr.yaw),'cam',round(cw.pitch),round(cw.yaw),'tick',wic.is_component_tick_enabled());print('LK probe',round(fx,2),round(fy,2),'hov',hv,'comp',wic.get_hovered_widget_component() is not None,'2d',[round(wic.get2d_hit_location().x),round(wic.get2d_hit_location().y)],'overbtn',wic.is_over_hit_test_visible_widget())
        if t==5:pawn.call_method('PointerPress',())
        if t==7:pawn.call_method('PointerRelease',())
        if t==12:
            print('LK txt',fy,str(wc.get_user_widget_object().get_editor_property('RadioReadout').get_text()).replace('\n',' ')[:80],'rem',gs.get_editor_property('Remaining'))
            if str(wc.get_user_widget_object().get_editor_property('RadioReadout').get_text())!=st['txt0']:
                print('LK CLICKED at',fx,fy,'energy',gs.get_editor_property('Energy'),'hover',wic.get_hovered_widget_component() is not None);st['ph']=3;st['t']=0;return
            st['i']+=1;st['t']=0
            if st['i']>=len(st['grid']):print('LK no click effect');st['ph']=4
            return
    if st['ph']==3 and st['t']==20:
        u.SystemLibrary.execute_console_command(world,'HighResShot 1280x720');st['ph']=4;st['t']=0;return
    if st['ph']==4 and st['t']>60:print('LK done');end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
