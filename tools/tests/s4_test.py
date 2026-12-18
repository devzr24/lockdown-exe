import unreal as u,time,traceback
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');print('LK map loaded')
level.editor_request_begin_play();start=time.monotonic();st={'phase':0,'tick':0}
Z={1:(600,600),2:(1800,600),3:(3000,600),4:(3000,1800),5:(1800,1800),6:(600,1800)}
order=[2,3,4,5,6,1]
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    if time.monotonic()-start>90:raise RuntimeError('timeout %s'%st)
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    st['tick']+=1
    if st['tick']<20:return
    pc=u.GameplayStatics.get_player_controller(world,0);pawn=pc.get_controlled_pawn() if hasattr(pc,'get_controlled_pawn') else pc.get_editor_property('pawn')
    P=gs.get_editor_property
    if st['phase']==0:
        print('LK dbg',pc.get_class().get_name(),u.GameplayStatics.get_current_level_name(world,True),u.GameplayStatics.get_current_level_name(world,False))
        print('LK pawn',pawn.get_class().get_name(),'mode',P('ControlMode'),'zone',P('PlayerZoneId'),P('PlayerAtConsole'))
        assert pawn.get_class().get_name()=='BP_FPPawn_C' and P('ControlMode')==1
        ws=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary')).call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_Main.WBP_Main_C'),True))
        print('LK fullscreen WBP_Main count',len(ws));assert len(ws)==0
        cs=[a for a in u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_WallScreen.BP_WallScreen_C'))]
        wc=cs[0].get_component_by_class(u.WidgetComponent);w=wc.get_user_widget_object() if hasattr(wc,'get_user_widget_object') else wc.get_editor_property('widget')
        print('LK wall widget',w,'size',wc.get_draw_size(),'scale',wc.get_editor_property('relative_scale3d'),'loc',wc.get_world_location())
        assert w is not None and w.get_class().get_name() in ('WBP_Main_C','WBP_Main3D_C')
        st['phase']=1;st['i']=0;st['t']=0;return
    if st['phase']==1:
        z=order[st['i']];
        if st['t']==0:
            x,y=Z[z];pawn.set_actor_location(u.Vector(x,y,92),False,False)
        st['t']+=1
        if st['t']<10:return
        print('LK zone',z,'->',P('PlayerZoneId'),P('PlayerAtConsole'))
        assert P('PlayerZoneId')==z and P('PlayerAtConsole')==(z==1),(z,P('PlayerZoneId'))
        st['i']+=1;st['t']=0
        if st['i']==len(order):print('LK PASS S4');end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
