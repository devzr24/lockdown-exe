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
    NAMES=('CardBg','CardAccent','CardTitle','CardStatus','CardSub','CardTimeLabel','CardTime','CardBar','CardKey','CardHint')
    def card():
        h=hud(world);return {n:h.get_editor_property(n) for n in NAMES}
    def shown(c):return all('COLLAPSED' not in vis(w) for w in c.values())
    def hidden(c):return all('COLLAPSED' in vis(w) for w in c.values())
    def txt(c,n):return str(c[n].get_text())
    def aim(stand,target):
        pawn.set_actor_location(u.Vector(*stand),False,False)
        cp=pawn.get_component_by_class(u.CameraComponent).get_world_location()
        u.GameplayStatics.get_player_controller(world,0).set_control_rotation(u.MathLibrary.find_look_at_rotation(cp,u.Vector(*target)))
    def wait_for(cond,n=120):
        for i in range(n):
            yield 3
            if cond():break
    if S!='explo':
        gm.call_method('BeginManualExit',());yield 6
        assert hidden(card()),'hors Exploration la carte doit rester masquee'
        print('LK PASS test16 night');return
    assert hidden(card()),'masquee au depart'
    assert P('ManualExitTotal')==20.0
    # etat pret : platine manuelle visee
    aim((2730,1000,92),(2730,1130,100))
    yield from wait_for(lambda:shown(card()))
    c=card();print('LK pret',[txt(c,n) for n in ('CardTitle','CardStatus','CardSub','CardTimeLabel','CardTime','CardHint')],round(c['CardBar'].get_editor_property('percent'),2))
    assert shown(c) and txt(c,'CardTitle')=='SAS B4' and txt(c,'CardStatus')=='FERMÉ' and txt(c,'CardSub')=='Commande manuelle' and txt(c,'CardTime')=='20 s' and txt(c,'CardHint')=='Maintenir'
    # platine payante : pas de carte
    aim((2730,1000,92),(2730,1130,205));yield from wait_for(lambda:hidden(card()))
    assert hidden(card()),'pas de carte sur la platine payante'
    aim((2730,1000,92),(2730,1130,100));yield from wait_for(lambda:shown(card()))
    # maintien
    pawn.call_method('PointerPress',());yield 20
    c=card();p1=c['CardBar'].get_editor_property('percent');print('LK maintien',[txt(c,n) for n in ('CardSub','CardTimeLabel','CardTime','CardHint')],round(p1,2))
    assert txt(c,'CardSub')=='Commande en cours' and txt(c,'CardHint')=='Relâcher pour annuler' and txt(c,'CardTimeLabel')=='Temps restant'
    u.GameplayStatics.set_global_time_dilation(world,10);t0=u.GameplayStatics.get_time_seconds(world)
    while P('ManualExitRemaining')>14 and u.GameplayStatics.get_time_seconds(world)-t0<40:yield 5
    u.GameplayStatics.set_global_time_dilation(world,1.0);yield 6
    p2=card()['CardBar'].get_editor_property('percent');print('LK pct plus tard',round(p2,2),txt(card(),'CardTime'))
    assert p2>p1 and 0.2<p2<0.5
    # regard detourne pendant le maintien : la carte reste
    aim((2730,1000,92),(2000,300,300));yield 10
    assert shown(card()),'la carte reste pendant le maintien meme si le regard se detourne'
    aim((2730,1000,92),(2730,1130,100));yield 6
    # annulation
    pawn.call_method('PointerRelease',());yield 10
    c=card();print('LK annule',[txt(c,n) for n in ('CardSub','CardTime','CardHint')],round(c['CardBar'].get_editor_property('percent'),2))
    assert txt(c,'CardSub')=='Commande interrompue' and txt(c,'CardHint')=='Réessayer' and txt(c,'CardTime')=='20 s' and c['CardBar'].get_editor_property('percent')==0
    # ouverture
    gm.call_method('RestoreExit',());yield 10
    gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 3
    c=card();print('LK ouvert',[txt(c,n) for n in ('CardStatus','CardSub','CardTime','CardHint')],round(c['CardBar'].get_editor_property('percent'),2))
    if not P('ExitPowered'):
        gm.call_method('RestoreExit',());yield 10;c=card()
    assert P('ExitPowered') and txt(c,'CardStatus')=='EN SERVICE' and txt(c,'CardSub')=='Sas ouvert' and txt(c,'CardHint')=='Activé' and c['CardBar'].get_editor_property('percent')==1.0
    # regard ailleurs : carte masquee
    aim((2730,1000,92),(2000,300,300));yield from wait_for(lambda:hidden(card()))
    assert hidden(card())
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
