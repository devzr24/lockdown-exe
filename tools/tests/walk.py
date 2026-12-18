import unreal as u,time,traceback
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
ins=u.InputSettings.get_input_settings()
print('LK axes',sorted(set((str(m.axis_name),m.key.export_text(),m.scale) for m in ins.get_editor_property('axis_mappings'))))
print('LK acts',[(str(m.action_name),m.key.export_text()) for m in ins.get_editor_property('action_mappings')])
level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();st={'t':0}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    world=ed.get_game_world()
    if not world:return
    gs=u.GameplayStatics.get_game_state(world)
    if not gs or not gs.get_editor_property('Ready'):return
    st['t']+=1
    pc=u.GameplayStatics.get_player_controller(world,0);pawn=pc.get_controlled_pawn()
    if st['t']==20:
        st['p0']=pawn.get_actor_location();K=u.Key();K.set_editor_property('key_name','Z')
    if 20<=st['t']<80:pawn.add_movement_input(pawn.get_actor_forward_vector(),1.0)
    if st['t']==80:
        p=pawn.get_actor_location();d=st['p0']
        print('LK moved',round(p.x-d.x),round(p.y-d.y),'speed',pawn.get_velocity());
        print('LK zone',gs.get_editor_property('PlayerZoneId'))
        end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
