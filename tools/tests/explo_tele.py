import unreal as u,os,traceback
CMD=r'C:\Users\6336749\AppData\Local\Temp\claude\s\162375036804\scratchpad\tele.txt'
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
st={'started':False,'mt':0,'n':0}
def tick(dt):
    try:
        st['n']+=1
        if st['n']==60 and not st['started']:
            level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();st['started']=True;print('LK pie lance')
        if not os.path.exists(CMD):return
        mt=os.path.getmtime(CMD)
        if mt==st['mt']:return
        st['mt']=mt;txt=open(CMD).read().strip().split()
        world=ed.get_game_world()
        if not world:return
        pawn=u.GameplayStatics.get_player_pawn(world,0);gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
        if txt[0]=='tp':
            x,y,z,yaw=[float(v) for v in txt[1:5]]
            pawn.set_actor_location(u.Vector(x,y,z),False,False)
            u.GameplayStatics.get_player_controller(world,0).set_control_rotation(u.Rotator(0,0,yaw))
        elif txt[0]=='stat':
            P=gs.get_editor_property
            open(CMD+'.out','w').write('energy %s powered %s arrived %s finished %s outcome %s hint %s zone %s'%(P('Energy'),P('ExitPowered'),P('ArrivedCount'),P('Finished'),P('Outcome'),P('HintText'),P('PlayerZoneId')))
        elif txt[0]=='begin':
            gm.call_method('BeginShift',(txt[1]=='1',))
        elif txt[0]=='quit':
            level.editor_request_end_play();u.SystemLibrary.quit_editor()
        print('LK cmd',txt)
    except Exception:print('LK ERR '+traceback.format_exc().replace('\n',' | '))
u.EditorPythonScripting.set_keep_python_script_alive(True)
u.register_slate_post_tick_callback(tick)
