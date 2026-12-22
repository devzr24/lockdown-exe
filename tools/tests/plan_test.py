# PIE : plan de l'aile (HUD, bas a gauche). Zone du joueur, zone de l'objectif a chaque etape, masquage hors de la nuit. Sans WBP_Hud.PlanExplo : seule la regle est testee. C=G1|G2 : groupe evacue. Lecture seule.
import unreal as u,time,os,traceback
G=u.GameplayStatics;level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem);SY=u.get_default_object(u.SystemLibrary)
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'));V=u.SlateVisibility
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={'bad':[]}
def end():level.editor_request_end_play();u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def ck(ok,w):
    print('LK ok  ' if ok else 'LK BAD',w)
    if not ok:st['bad'].append(w)
def run(world,gm,gs):
    P=gs.get_editor_property;I=lambda n,v:SY.call_method('SetIntPropertyByName',(gs,n,v));Bo=lambda n,v:SY.call_method('SetBoolPropertyByName',(gs,n,v));up=lambda:gs.call_method('NotifyStateChanged',())
    H=WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_Hud.WBP_Hud_C'),False))[0]
    try:L=H.get_editor_property('PlanExplo')
    except Exception:L=None;print('LK sans plan : regle seule')
    on=lambda x:x.get_visibility() not in(V.COLLAPSED,V.HIDDEN);lit=lambda n:[k for k in range(1,7) if on(H.get_editor_property('Plan%s%d'%(n,k)))]
    shown=lambda:on(H) and on(L)
    def see(ici,but,w):
        ck(P('ObjectiveZoneId')==but,'%s : cible B%d (%s)'%(w,but,P('ObjectiveText')))
        if L:ck(shown() and lit('But')==([but] if but else []) and (ici is None or lit('Ici')==[ici]),'%s : plan ici %s but %s'%(w,lit('Ici'),lit('But')))
    def hid(w):
        if L:ck(not shown(),w+' : plan cache')
    hid('avant la nuit, SeqState %s'%P('SeqState'));ck(P('ObjectiveZoneId')==0,'pas de cible avant la nuit')
    pawn=G.get_player_pawn(world,0);pawn.set_actor_location(u.Vector(600,600,92),False,False);yield 5
    if not os.environ.get('CAPTURE'):SY.call_method('SetDoublePropertyByName',(gm,'CatchDistance',1.0))   # le joueur est pose en B6 pres d'un infecte ; attrape, le HUD se masque. CAPTURE=1 la garde
    gm.call_method('BeginShift',(False,));yield 10;see(1,3,'debut')
    for k,(x,y) in{2:(1700,600),3:(2560,600),4:(3000,1500),5:(1700,1700),6:(600,1700),1:(600,600)}.items():
        pawn.set_actor_location(u.Vector(x,y,92),False,False);yield 12;ck(P('PlayerZoneId')==k,'joueur en B%d'%k);see(k,3,'marche B%d'%k)
    gm.call_method('SetPlayerZone',(5,False))   # sans NotifyStateChanged : seul OnPlayerZoneChanged est emis
    see(5,3,'changement de zone seul');gm.call_method('SetPlayerZone',(1,False))
    v=P('B4Infection');I('B4Infection',3);up();see(1,3,'infection sans effet sur le plan');I('B4Infection',v);up()
    C=os.environ.get('C','G1')   # vraie evacuation d'un seul groupe
    gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 2;gm.call_method('RestoreExit',());yield 5;see(1,0,'sas en service, deux groupes possibles')
    gm.call_method('RequestLocalSend',(C,));yield 0;G.set_global_time_dilation(world,10);t0=time.monotonic()
    while P('ArrivedCount')==0 and not P('Finished') and time.monotonic()-t0<30:yield 0
    G.set_global_time_dilation(world,1);yield 2;print('LK arrives',P('ArrivedCount'),'reste',P('Remaining'),'fini',P('Finished'));see(1,{'G1':5,'G2':3}[C],C+' sauve')
    gm.call_method('SetPhase',(3,));yield 2;see(1,0,'aube')
    for s in range(1,7):I('SeqState',s);up();hid('sequence %d'%s)
    I('SeqState',0);up();see(1,0,'retour nuit');Bo('ExploActive',False);up();hid('Night1');Bo('ExploActive',True);up();see(1,0,'retour Exploration');Bo('Finished',True);up();hid('bilan')
    print('LK captures',P('CaughtCount'))
    print('LK','PASS' if not st['bad'] else 'FAIL','plan',C,st['bad'])
def tick(dt):
    try:
        if time.monotonic()-start>80:raise RuntimeError('timeout')
        w=ed.get_game_world()
        if not w:return
        gm,gs=G.get_game_mode(w),G.get_game_state(w)
        if not gs or not gs.get_editor_property('Ready'):return
        if 'g' not in st:st.update(g=run(w,gm,gs),n=30)
        if st['n']>0:st['n']-=1;return
        st['n']=next(st['g']);return
    except StopIteration:pass
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    end()
u.EditorPythonScripting.set_keep_python_script_alive(True);h=u.register_slate_post_tick_callback(tick)
