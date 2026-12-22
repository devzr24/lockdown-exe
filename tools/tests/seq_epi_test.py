# Épilogue jouable en PIE. C=all|g1|g2|miss|cour|night1. Lecture seule : l'équilibrage est modifié en mémoire.
# all : 5 sauvés, joueur en B3. g1 : 2 sauvés, joueur loin. g2 : 3 sauvés avec choix final. miss : personne. cour : 5 sauvés, joueur déjà dehors.
import unreal as u,time,os,io,csv,traceback
C=os.environ.get('C','all');EV={'all':5,'g1':2,'g2':3,'miss':0,'cour':5}[C]
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C');cdo=u.get_default_object(gmc);ROW=cdo.get_editor_property('BalanceRow');GAME0=os.environ.get('GAME');GAME0 or cdo.set_editor_property('BalanceRow','Night1_Explo')
GAME=os.environ.get('GAME')   # GAME=1 : dans le jeu lancé par -game (Slate réel : focus et captures avec interface)
if not GAME:   # fill_from_csv_file passe par UnrealEd : violation d'acces sous -game (GEditor nul)
    dt=u.load_asset('/Game/Data/DT_Balance');rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));i=rows[0].index('SpreadProbability')
    for r in rows[1:]:r[i]='0'
    o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue());assert dt.fill_from_csv_file(tmp,u.load_asset('/Game/Data/S_Balance'))
if not GAME:
    level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
    assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play()
def gworld():
    if not GAME:return ed.get_game_world()
    c=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()]
    return c[-1].get_world() if c else None
start=time.monotonic();st={'bad':[]};SHOT=os.environ.get('SHOT')
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'));SYS=u.get_default_object(u.SystemLibrary);GS_=u.GameplayStatics
def end():
    GAME or cdo.set_editor_property('BalanceRow',ROW)
    if not GAME:level.editor_request_end_play()
    u.unregister_slate_post_tick_callback(handle);GAME or u.EditorPythonScripting.set_keep_python_script_alive(False)
    if GAME:u.SystemLibrary.quit_game(gworld(),None,u.QuitPreference.QUIT,False)
    else:u.SystemLibrary.quit_editor()
def ck(ok,what):
    print('LK','ok  ' if ok else 'BAD ',what)
    if not ok:st['bad'].append(what)
def shot(world,n):
    if SHOT:u.SystemLibrary.execute_console_command(world,'shot showui filename=%s/%s_%s.png'%(os.environ.get('SHOTS','.'),C,n));print('LK shot',n)
def run(world,gm,gs):
    P=gs.get_editor_property;now=lambda:GS_.get_time_seconds(world);pc=GS_.get_player_controller(world,0);pawn=pc.get_controlled_pawn()
    W=lambda n:WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/%s.%s_C'%(n,n)),False))
    vis=lambda w:w.get_visibility() not in(u.SlateVisibility.COLLAPSED,u.SlateVisibility.HIDDEN)
    civ=lambda:sum(not a.get_editor_property('hidden') and a.get_actor_enable_collision() for a in GS_.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_Rescued.BP_Rescued_C')))
    if os.environ.get('PARCOURS'):   # du sentier au bilan : la nuit commence par la vraie marche du prologue
        import sys;sys.path[:0]=[os.environ['LOCK_AUTHOR']+'/../t',os.environ['LOCK_AUTHOR']+'/../tests']
        from pro_marche import walk
        yield from walk(world,gm,gs,pc,pawn,P,W,None,None,vis,ck)
    elif GAME:
        for n in('Interphone','Poste'):gm.call_method('SequenceEvent',(n,))
        yield 5;I=W('WBP_Intro')[0];print('LK focus briefing',I.get_editor_property('StartGuided').has_keyboard_focus(),I.get_editor_property('StartGuided').has_user_focus(pc));I.call_method('OnGuided',());yield 20   # vrai bouton : ferme le briefing
    else:gm.call_method('BeginShift',(False,));yield 5
    E=W('WBP_End')[0];S=W('WBP_Sequence');H=W('WBP_Hud')[0];ck(len(S)==1,'un seul WBP_Sequence');S=S[0]
    ck(civ()==0,'aucun civil pendant la nuit');ck(vis(H),'HUD visible la nuit')
    put=lambda x,y:pawn.set_actor_location(u.Vector(x,y,92),False,False)
    put(*{'all':(2700,700),'g1':(600,600),'g2':(600,1700),'miss':(600,600),'cour':(2901,3500)}[C]);yield 10
    if C=='cour':put(3000,1700);yield 10;put(2901,3500);yield 5
    if C!='miss':
        gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 2
        gm.call_method('RestoreExit',());yield 3
        if C=='g2':SYS.call_method('SetIntPropertyByName',(gs,'RelayCount',P('RequiredSignals')))
        for g in {'g1':('G1',),'g2':('G2',)}.get(C,('G1','G2')):gm.call_method('RequestLocalSend',(g,));yield 10
    if C in('g1','g2','miss'):GS_.set_global_time_dilation(world,20)
    while not P('Finished'):yield 1
    GS_.set_global_time_dilation(world,1);yield 3
    if C=='g2':
        ck(P('ChoiceOpen') and P('SeqState')==0 and not E.get_editor_property('Shown'),'choix final : ni epilogue ni bilan')
        gm.call_method('RequestFinalChoice',(1,));yield 3
    print('LK groupes a la fin',P('Group').export_text()[:230],'|',P('SecondGroup').export_text()[:230],'infection',[P('B%dInfection'%k) for k in range(1,7)],'heure',round(gm.get_editor_property('NightEnd')))
    print('LK evacues',EV,'ArrivedCount',P('ArrivedCount'),'RescuedCount',P('RescuedCount'),'zone',P('PlayerZoneId'),'SeqState',P('SeqState'))
    ck(P('RescuedCount')==EV==P('ArrivedCount'),'compte = bilan = ArrivedCount')
    if EV:
        ck(P('SeqState')==4 and not E.get_editor_property('Shown') and not vis(E),'bilan en attente');ck(not vis(H),'HUD masque')
        ck(not P('ExitDoorLocked'),'sas ouvert');ck(P('SeqFade')==(C!='all'),'fondu seulement si loin de B3')
        p=pawn.get_actor_location()
        t0=now()
        while P('SeqFade') and now()-t0<3:
            gm.call_method('SequenceEvent',('CourB4',));yield 1
        ck(P('SeqState')==4,'zone ignoree pendant le fondu');yield 12
        q=pawn.get_actor_location();print('LK position',[round(v) for v in p.to_tuple()],'->',[round(v) for v in q.to_tuple()],'yaw',round(pc.get_control_rotation().yaw),'zone',P('PlayerZoneId'))
        if C!='all':ck(abs(q.x-2560)<60 and abs(q.y-600)<60 and P('PlayerZoneId')==3,'replace en B3')
        T=lambda n:str(S.get_editor_property(n).get_text())
        ck(vis(S.get_editor_property('ObjectiveLayer')) and T('ObjectiveText')=='Rejoindre la cour par B4','objectif affiche')
        if GAME:pc.set_control_rotation(u.Rotator(pitch=3,yaw=75 if C=='all' else pc.get_control_rotation().yaw,roll=0));yield 10
        shot(world,'marche');yield 20
        ck(civ()==EV,'civils %d'%civ())
        who=sorted(a.get_component_by_class(u.SkeletalMeshComponent).get_editor_property('skeletal_mesh_asset').get_name()[-3:] for a in GS_.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_Rescued.BP_Rescued_C')) if not a.get_editor_property('hidden'))
        ck(who=={5:['005','006','010','012','013'],2:['005','006'],3:['010','012','013']}[EV],'personnes dans la cour : '+' '.join(who))
        fz=(P('Remaining'),round(P('Energy'),3),[P('B%dInfection'%k) for k in range(1,7)],gm.get_editor_property('NightEnd'))
        t0=now();seen=[]
        for x,y in((2750,900),(3000,960),(3000,1500),(2901,2250),(2901,2800),(2901,3380)):
            t1=now()
            while True:
                l=pawn.get_actor_location();d=u.Vector(x-l.x,y-l.y,0)
                if not seen and P('SeqState')==5:seen=[round(l.x),round(l.y)]
                if d.length()<35:break
                if now()-t1>9:ck(False,'bloque vers %s,%s en %s'%(x,y,l.to_tuple()));return
                pc.set_control_rotation(u.Rotator(pitch=-4,yaw=u.MathLibrary.find_look_at_rotation(l,u.Vector(x,y,l.z)).yaw if d.length()>90 else pc.get_control_rotation().yaw,roll=0));pawn.add_movement_input(u.MathLibrary.normal(d),1.0);yield 0
        print('LK marche',round(now()-t0,1),'s ; arrivee detectee en',seen);ck(P('SeqState')==5,'arrivee')
        yield 60;shot(world,'arrivee');yield 20
        line={5:'Les cinq sont avec nous.',3:'Trois personnes prises en charge.',2:'Deux personnes prises en charge.'}[EV]
        ck(T('SubtitleText')=='B4, ici la relève. '+line and vis(S.get_editor_property('SubtitleLayer')),'sous-titre : '+T('SubtitleText'));ck(not E.get_editor_property('Shown'),'bilan pas encore ouvert')
        t0=now()
        for k in range(3):gm.call_method('SequenceEvent',('CourB4',));gs.call_method('NotifyStateChanged',())
        while not E.get_editor_property('Shown') and now()-t0<10:yield 1
        print('LK bilan apres',round(now()-t0,1),'s');ck(now()-t0<=3.5,'bilan rapide : %.1f s apres l arrivee'%(now()-t0))
        ck(fz==(P('Remaining'),round(P('Energy'),3),[P('B%dInfection'%k) for k in range(1,7)],gm.get_editor_property('NightEnd')),'simulation et chrono figes')
        ck(P('SeqState')==6,'sequence terminee')
    else:ck(P('SeqState')==0,'pas d epilogue')
    yield 10
    ck(E.get_editor_property('Shown') and vis(E) and len(W('WBP_End'))==1,'bilan ouvert')
    T=lambda n:str(E.get_editor_property(n).get_text())
    print('LK etat final',{n:str(P(n)) for n in ('Remaining','ArrivedCount','EvacDirect','ChoiceOpen')},'NightEnd',gm.get_editor_property('NightEnd'),'Stats3',T('Stats3'),'Issue',T('Outcome'))
    print('LK bilan',T('TitleWin'),'|',T('Num0'),T('Num1'),T('Num2'),'|',T('StatsText'))
    ck(T('Num0')==str(EV),'bilan a B4');ck(('Aube atteinte : oui' in T('Stats3'))==(gm.get_editor_property('NightEnd')-gm.get_editor_property('NightStart')>=gm.get_editor_property('NightLengthSeconds')-.5),'aube : '+T('Stats3'))   # NightStart recule de 30 s a chaque capture ; .5 : tolerance du bilan
    B_=E.get_editor_property('ReplayButton');print('LK focus : clavier',B_.has_keyboard_focus(),'utilisateur',B_.has_user_focus(pc),'dans le bilan',E.has_focused_descendants(),E.has_user_focused_descendants(pc))
    if os.environ.get('FOC'):B_.set_keyboard_focus();yield 3;print('LK focus apres demande',B_.has_keyboard_focus(),B_.has_user_focus(pc))
    if GAME:ck(B_.has_keyboard_focus() or B_.has_user_focus(pc),'focus sur Rejouer')   # sans Slate (nullrhi), toujours faux
    shot(world,'bilan');yield 5
    st['old']=world.get_path_name();st['w']=world
    E.get_editor_property('ReplayButton').on_clicked.broadcast();st['replay']=True;yield 40

def after(gs):
    P=gs.get_editor_property;print('LK apres Rejouer SeqState',P('SeqState'));ck(P('SeqState') in (0,1,3) and (P('RescuedCount'),P('Finished'),P('ShiftStarted'))==(0,False,False),'Rejouer : etat neuf')   # 1 : sentier, 3 : briefing direct
    print('LK','FAIL' if st['bad'] else 'PASS','seq_epi',C,st['bad'])
def check():
    if time.monotonic()-start>85:raise RuntimeError('timeout')
    world=gworld()
    if not world:return
    gm=GS_.get_game_mode(world);gs=GS_.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if st.get('replay'):
        if gs.get_editor_property('Finished') and time.monotonic()-start<80:return
        after(gs);end();return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=15
    if st['wait']>0:st['wait']-=1;return
    try:st['wait']=next(st['gen'])
    except StopIteration:print('LK FAIL seq_epi',C,st['bad']);end()
def tick(dt):
    try:check()
    except Exception:print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
GAME or u.EditorPythonScripting.set_keep_python_script_alive(True);handle=u.register_slate_post_tick_callback(tick)
