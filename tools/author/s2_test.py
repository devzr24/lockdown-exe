import unreal as u,time
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
level.load_level('/Game/Maps/L_Night1');level.editor_request_begin_play();start=time.monotonic();done=[False]
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def run(gm,gs):
    P=lambda n:gs.get_editor_property(n)
    def req(d,s):
        r=gm.call_method('RequestDoorToggle',(d,s));print('LK req',d,s,r);return r[0] if isinstance(r,(tuple,list)) else r
    assert P('PlayerZoneId')==1 and P('PlayerAtConsole') is True and P('ControlMode')==0,(P('PlayerZoneId'),P('PlayerAtConsole'))
    r=gm.call_method('CanUseConsole',());print('LK can',r);assert (r[0] if isinstance(r,(tuple,list)) else r) is True
    gm.call_method('SetPlayerZone',(3,False));assert P('PlayerZoneId')==3 and P('PlayerAtConsole') is False
    r=gm.call_method('CanUseConsole',());assert (r[0] if isinstance(r,(tuple,list)) else r) is False
    gm.call_method('BeginShift',(False,));assert P('ShiftStarted');e0=P('Energy');print('LK energy',e0)
    # levier hors de portee (zone 3, porte b1 b2)
    assert req('b1 b2',0) is False and P('Energy')==e0 and not P('LockedB12'),'hors portee'
    assert 'hors de port' in str(P('RadioMessage')),str(P('RadioMessage'))
    # levier a portee (zone 3 touche b2 b3) : cout normal 10
    assert req('B2 B3 ',0) is True and P('DoorLocked') and abs(P('Energy')-(e0-10))<1e-6,'levier'
    # terminal : cout 1,5 x 10 = 15, ordre inverse accepte
    assert req('b2 b1',2) is True and P('LockedB12') and abs(P('Energy')-(e0-25))<1e-6,P('Energy')
    # console : on vide l'energie (4 x 15 puis b3 b4), puis une porte deverrouillee ne peut plus etre reverrouillee
    for d in ['b1 b5','b3 b6','b4 b5','b5 b6','b3 b4']:
        assert req(d,1) is True,d
    assert abs(P('Energy')-(e0-25-75))<1e-6,P('Energy')
    # deverrouillage a distance : gratuit
    assert req('b1 b2',3) is True and not P('LockedB12') and abs(P('Energy')-(e0-100))<1e-6,'deverrou'
    # reverrouillage sans energie : refuse, aucun debit
    assert req('b1 b2',1) is False and not P('LockedB12') and 'insuffisante' in str(P('RadioMessage')),'insuffisant'
    # porte inconnue
    assert req('b9 b9',2) is False
    print('LK PASS S2')
def check():
    if time.monotonic()-start>120:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world or done[0]:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    done[0]=True
    try:run(gm,gs)
    except Exception as ex:
        import traceback;print('LK FAIL',repr(ex));traceback.print_exc()
    end()
handle=u.register_slate_post_tick_callback(lambda dt:check())
