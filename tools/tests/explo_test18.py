import unreal as u,time,os
# Bilan fin directe ; (ancien) Compteur HUD « n sur 5 sauvés » en Exploration ; lignes G1/G2 conservees hors Exploration
S=os.environ.get('S','explo')
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
u.get_default_object(gmc).set_editor_property('BalanceRow','Night1_Explo')
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={}
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow','Night1')
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def hud(world):
    return WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_Hud.WBP_Hud_C'),False))[0]
def run(world,gm,gs):
    P=gs.get_editor_property
    gm.call_method('BeginShift',(False,));yield 8
    h=hud(world)
    sv=h.get_editor_property('SavedText');g1=h.get_editor_property('G1Line');g2=h.get_editor_property('G2Line')
    print('LK',S,'ExploActive',P('ExploActive'),'saved',str(sv.get_text()),sv.get_visibility(),'G1',g1.get_visibility(),'G2',g2.get_visibility())
    def cl(n):
        return u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
    def find(label):
        return [a for a in u.GameplayStatics.get_all_actors_of_class(world,u.Actor) if a.get_actor_label()==label][0]
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    def aim(pos,target):
        pawn.set_actor_location(u.Vector(*pos),False,False)
        cp=pawn.get_component_by_class(u.CameraComponent).get_world_location()
        u.GameplayStatics.get_player_controller(world,0).set_control_rotation(u.MathLibrary.find_look_at_rotation(cp,u.Vector(*target)))
    def press():
        pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 6
    def txt(n):
        return str(hud(world).get_editor_property(n).get_text())
    def vis(n):
        return str(hud(world).get_editor_property(n).get_visibility()).upper()
    yield 5
    assert txt('EnergyText')=='RÉSERVE : 20' and 'COLLAPSED' not in vis('EnergyText'),txt('EnergyText')
    assert 'Fouillez' in str(P('RadioMessage'))
    gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 4
    assert txt('EnergyText')=='RÉSERVE : 45',txt('EnergyText')
    gm.call_method('RestoreExit',());yield 5
    rm=str(P('RadioMessage'));print('LK sas',rm)
    assert 'Fouillez' not in rm and 'Sas B4 en service' in rm and txt('EnergyText')=='RÉSERVE : 15',txt('EnergyText')
    lev=find('Levier_B3-B6').get_actor_location();pan=find('Panneau_Sas_Manuel').get_actor_location()
    assert ((lev.x-pan.x)**2+(lev.y-pan.y)**2)**.5>200
    aim((3140,560,92),(3140,680,170));yield 10
    pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 8
    rm=str(P('RadioMessage'));print('LK G1',rm)
    assert 'Évacuation confirmée' not in rm and '2 sur 5' in rm
    ob=txt('ObjectiveText');print('LK objectif',ob)
    assert ob.startswith('Envoyez G2') and 'B5' in ob,ob
    aim((1830,1860,92),(1830,1980,170));yield 10
    pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 20
    assert P('Finished') and P('EvacDirect')
    ws=WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_End.WBP_End_C'),False))[0]
    # Epilogue : le bilan attend que le joueur rejoigne la cour B4
    if P('SeqState'):
        assert P('SeqState')==4 and P('RescuedCount')==5 and not ws.get_editor_property('Shown'),'epilogue attendu avant le bilan'
        t0=u.GameplayStatics.get_time_seconds(world)
        while P('SeqFade') and u.GameplayStatics.get_time_seconds(world)-t0<4:yield 1
        yield 5;gm.call_method('SequenceEvent',('CourB4',));t0=u.GameplayStatics.get_time_seconds(world)
        while not ws.get_editor_property('Shown') and u.GameplayStatics.get_time_seconds(world)-t0<10:yield 1
        print('LK bilan apres la cour',round(u.GameplayStatics.get_time_seconds(world)-t0,1),'s')
        assert ws.get_editor_property('Shown') and P('SeqState')==6;yield 5
    vals=[str(ws.get_editor_property(n).get_text()) for n in ('Stats3','Outcome','Epilogue')]
    print('LK fin',vals)
    assert vals[0].startswith('Évacuation avant') and vals[1].startswith('Évacuation ·') and vals[2].startswith('Les cinq') and 'serveur' not in vals[2]
    print('LK PASS test18',S)
def check():
    if time.monotonic()-start>150:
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
