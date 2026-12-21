import unreal as u,time,os
# Barre de la commande manuelle : visible pendant le maintien (pourcentage croissant), repliee au relachement et hors Exploration
S=os.environ.get('S','explo')
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
u.get_default_object(gmc).set_editor_property('BalanceRow','Night1_Explo' if S=='explo' else 'Night1')
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={}
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow','Night1')
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def hud(world):
    return WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_Hud.WBP_Hud_C'),False))[0]
def cl(n):
    return u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
def vis(w):
    return str(w.get_visibility()).upper()
def run(world,gm,gs):
    P=gs.get_editor_property
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    gm.call_method('BeginShift',(False,));yield 8
    h=hud(world);bar=h.get_editor_property('ManualBar');lab=h.get_editor_property('ManualLabel')
    assert 'COLLAPSED' in vis(bar) and 'COLLAPSED' in vis(lab),'masques au depart'
    if S!='explo':
        gm.call_method('BeginManualExit',());yield 6
        print('LK night barre',vis(bar),'restant',P('ManualExitRemaining'))
        assert 'COLLAPSED' in vis(bar),'hors Exploration la barre doit rester masquee'
        print('LK PASS test16 night');return
    assert P('ManualExitTotal')==20.0,P('ManualExitTotal')
    pawn.set_actor_location(u.Vector(2730,1000,92),False,False)
    cp=pawn.get_component_by_class(u.CameraComponent).get_world_location()
    u.GameplayStatics.get_player_controller(world,0).set_control_rotation(u.MathLibrary.find_look_at_rotation(cp,u.Vector(2730,1130,100)));yield 10
    pawn.call_method('PointerPress',());yield 20
    h=hud(world);bar=h.get_editor_property('ManualBar');lab=h.get_editor_property('ManualLabel')
    p1=bar.get_editor_property('percent');print('LK maintien restant',round(P('ManualExitRemaining'),1),'barre',vis(bar),'pct',round(p1,2),repr(str(lab.get_text())))
    assert P('ManualExitRemaining')>0 and 'COLLAPSED' not in vis(bar) and 'COLLAPSED' not in vis(lab)
    assert 'COMMANDE MANUELLE' in str(lab.get_text())
    u.GameplayStatics.set_global_time_dilation(world,10);t0=u.GameplayStatics.get_time_seconds(world)
    while P('ManualExitRemaining')>14 and u.GameplayStatics.get_time_seconds(world)-t0<40:
        yield 5
    u.GameplayStatics.set_global_time_dilation(world,1.0);yield 6
    print('LK apres acceleration restant',round(P('ManualExitRemaining'),1))
    assert 0<P('ManualExitRemaining')<=14.5,'le maintien doit etre en cours'
    p2=hud(world).get_editor_property('ManualBar').get_editor_property('percent');print('LK pct plus tard',round(p2,2))
    assert p2>p1,'le pourcentage doit croitre'
    pawn.call_method('PointerRelease',());yield 8
    h=hud(world);print('LK relache restant',P('ManualExitRemaining'),'barre',vis(h.get_editor_property('ManualBar')))
    assert P('ManualExitRemaining')==0 and 'COLLAPSED' in vis(h.get_editor_property('ManualBar')) and 'COLLAPSED' in vis(h.get_editor_property('ManualLabel'))
    print('LK PASS test16 explo')
def check():
    if time.monotonic()-start>200:
        print('LK FAIL timeout');end();return
    world=ed.get_game_world()
    if not world:
        return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):
        return
    if 'gen' not in st:
        st['gen']=run(world,gm,gs);st['wait']=30
    if st['wait']>0:
        st['wait']-=1;return
    try:
        st['wait']=next(st['gen'])
    except StopIteration:
        end()
    except Exception:
        import traceback;print('LK FAIL',traceback.format_exc().replace(chr(10),' | '));end()
handle=u.register_slate_post_tick_callback(lambda dt:check())
u.EditorPythonScripting.set_keep_python_script_alive(True)
