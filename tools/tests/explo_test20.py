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
    def hudtxt():
        return str(hud(world).get_editor_property('FocusPrompt').get_text()),str(hud(world).get_editor_property('FocusPrompt').get_visibility()).upper()
    def look(stand,target,expect,label):
        aim(stand,target)
        for i in range(120):
            yield 3
            if str(P('FocusPrompt'))==expect:break
        t0=u.GameplayStatics.get_time_seconds(world)   # laisser la fiche du sas s'afficher ou se fermer : elle suit la visee avec quelques images de retard
        while u.GameplayStatics.get_time_seconds(world)-t0<.4:yield 0
        t,v=hudtxt();print('LK',label,repr(str(P('FocusPrompt'))),'HUD',repr(t),v)
        assert str(P('FocusPrompt'))==expect,(label,str(P('FocusPrompt')),expect)
        fiche='COLLAPSED' not in str(hud(world).get_editor_property('CardBg').get_visibility()).upper()   # la fiche du sas remplace l'invite
        assert (t==expect) and (('COLLAPSED' in v)==(expect=='' or fiche)) and fiche==label.startswith(('manuel','panneau')),(label,v,fiche)
        if label.startswith('panneau'):   # decision du proprietaire, 2026-12-22 : la fiche reste et confirme la mise en service
            c=str(hud(world).get_editor_property('CardStatus').get_text());assert c=='EN SERVICE',(label,c)
    yield 10
    yield from look((1800,900,92),(1800,1060,100),'E · Prendre la batterie','batterie')
    yield from look((2730,1000,92),(2730,1130,205),'E · Alimenter le sas (−30 d’énergie)','payer')
    yield from look((2730,1000,92),(2730,1130,100),'Maintenir E · commande manuelle (20 s)','manuel')
    yield from look((3140,560,92),(3140,680,170),'Sas hors tension : bouton rouge en B3, à droite de la porte B4','G1 hors tension')
    yield from look((1500,900,92),(1500,300,300),'','rien')
    gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 3
    gm.call_method('RestoreExit',());yield 5
    yield from look((2730,1000,92),(2730,1130,100),'','panneau apres mise en service')
    yield from look((3140,560,92),(3140,680,170),'E · Envoyer G1 vers le sas','G1 pret')
    aim((3140,560,92),(3140,680,170));yield 10
    pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 8
    yield from look((3140,560,92),(3140,680,170),'','G1 parti')
    yield from look((1830,1860,92),(1830,1980,170),'E · Envoyer G2 vers le sas','G2 pret')
    print('LK PASS test20',S)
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
