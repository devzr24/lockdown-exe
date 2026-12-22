# Jeu reel (-game) : une partie jouee a pied, du menu au bilan, avec controle de chaque etape. A lancer par jouer.ps1 (fenetre visible, son actif).
# SENTIER = vitesse du temps sur le sentier (1 : vitesse reelle ; au-dela, les reperes peuvent etre depasses si l'image ralentit). Captures SHOTS/jeu_*.png. Seul raccourci : clics de menu envoyes aux boutons.
import unreal as u,time,os,sys,traceback
sys.path[:0]=[os.environ['LOCK_AUTHOR']+'/../t',os.environ['LOCK_AUTHOR']+'/../tests']
import pathgeo as pg
start=time.monotonic();st={'wait':0,'bad':[]};G=u.GameplayStatics;ML=u.MathLibrary
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
def gworld():
    c=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()]
    return c[-1].get_world() if c else None
def W(n):return WL.call_method('GetAllWidgetsOfClass',(gworld(),u.load_class(None,'/Game/UI/%s.%s_C'%(n,n)),False))
def ck(ok,w):
    print('LK ok  ' if ok else 'LK BAD',w)
    if not ok:st['bad'].append(w)
def pause(s):
    t=time.monotonic()
    while time.monotonic()-t<s:yield 0
def shot(n):u.SystemLibrary.execute_console_command(gworld(),'shot showui filename=%s/jeu_%s.png'%(os.environ['SHOTS'],n));print('LK etape',n,round(time.monotonic()-start),'s');yield 6
def play():
    while not W('WBP_MainMenu'):yield 1
    yield from pause(4);yield from shot('01_menu');W('WBP_MainMenu')[0].get_editor_property('PlayButton').on_clicked.broadcast();t=time.monotonic()
    while time.monotonic()-t<30:
        w=gworld()
        if w and 'Night1_3D' in w.get_path_name() and G.get_game_state(w) and G.get_game_state(w).get_editor_property('Ready'):break
        yield 1
    w=gworld();ck('Night1_3D' in w.get_path_name(),'Jouer ouvre la nuit');yield from pause(2)
    pc=G.get_player_controller(w,0);pawn=pc.get_controlled_pawn();gm,gs=G.get_game_mode(w),G.get_game_state(w);P=gs.get_editor_property;now=lambda:G.get_time_seconds(w)
    cam=pawn.get_component_by_class(u.CameraComponent)
    def turn(r,k):
        c=pc.get_control_rotation();pc.set_control_rotation(ML.r_interp_to(c,r,G.get_world_delta_seconds(w),k))
    def go(x,y,r=45,lim=9):
        t=now()
        while True:
            q=pawn.get_actor_location();d=u.Vector(x-q.x,y-q.y,0)
            if d.length()<r:return True
            if now()-t>lim:ck(False,'bloque vers %d,%d en %d,%d'%(x,y,q.x,q.y));return False
            d.normalize();pawn.add_movement_input(d,1.0,True);turn(ML.conv_vector_to_rotator(d),5);yield 0
    def look(x,y,z,s=.9):
        t=now()
        while now()-t<s:turn(ML.find_look_at_rotation(cam.get_world_location(),u.Vector(x,y,z)),7);yield 0
        pc.set_control_rotation(ML.find_look_at_rotation(cam.get_world_location(),u.Vector(x,y,z)));yield 4
    def press():pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 5
    # 1. sentier, interphone, couloir, briefing
    ck(P('SeqState')==1,'depart sur le sentier');yield from shot('02_sentier');G.set_global_time_dilation(w,float(os.environ.get('SENTIER','1')));radio=0
    q=pawn.get_actor_location();t0=now()
    for i in range(pg.pres(q.x,q.y)+4,len(pg.S),6):
        if not (yield from go(*pg.S[i],90,12)):break
        if P('SeqSubtitle') and not radio:radio=1;yield from shot('03_radio')
    G.set_global_time_dilation(w,1);ck(radio,'appel radio pendant la marche');yield from go(420,-2122);yield from go(370,-1440,40);print('LK marche jusqu a l interphone',round(now()-t0,1),'s de jeu')
    i=next(iter(G.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/BP_Intercom.BP_Intercom_C')))).get_actor_location();yield from look(i.x,i.y,i.z);yield from shot('04_interphone');yield from press();yield from pause(1.5)
    ck(P('SeqState')==2,'interphone : la porte s ouvre')
    for x,y in((280,-1400),(280,-1230),(250,-900),(200,-600)):yield from go(x,y)
    yield from shot('05_couloir')
    yield from go(200,-330,35);l=G.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/BP_LampeSol.BP_LampeSol_C'))[0].get_actor_location();yield from look(l.x,l.y,l.z+4);ck(P('FocusPrompt')=='E · Prendre la lampe','invite : '+str(P('FocusPrompt')));yield from shot('05b_lampe');yield from press();yield from pause(.6);ck(P('HasLamp'),'lampe prise');gm.call_method('ToggleLamp',());yield from pause(.8);ck(P('LampOn'),'lampe allumee dans le couloir');yield from shot('05c_lampe_allumee')
    for x,y in((200,-60),(205,420)):yield from go(x,y,35)
    yield from pause(3);ck(P('SeqState')==3 and len(W('WBP_Intro'))==1,'briefing au poste');yield from shot('06_briefing');W('WBP_Intro')[0].get_editor_property('StartGuided').on_clicked.broadcast();yield from pause(2)
    # 2. la nuit
    if not os.environ.get('HASARD'):u.get_default_object(u.SystemLibrary).call_method('SetDoublePropertyByName',(gm,'SpreadProbability',0.0));ck(gm.get_editor_property('SpreadProbability')==0,'propagation coupee pour l essai')   # en memoire seulement ; HASARD=1 garde la propagation reelle, qui peut tuer G2 avant l'ordre
    ck(P('ShiftStarted') and P('SeqState')==0 and P('ObjectiveZoneId')==3,'nuit lancee, objectif en B3');yield from shot('07_nuit_B1')
    yield from go(600,600);yield from go(1150,600);yield from go(1700,600);yield from look(2200,1000,140);yield from go(1960,850,40);yield from look(2200,1000,150)
    I=[a for a in G.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/BP_Infecte.BP_Infecte_C')) if a.get_editor_property('Seuil')==1][0];son=I.get_component_by_class(u.AudioComponent).is_playing()
    if os.environ.get('MUET'):print('LK rale non controle : jeu lance sans son')
    else:ck(son,'rale en lecture pres de l infecte de B2')
    yield from pause(9);yield from shot('08_infecte_B2')   # 9 s : une boucle entiere du rale
    yield from go(1800,900);yield from look(1800,1060,100);ck('batterie' in str(P('FocusPrompt')),'invite : '+str(P('FocusPrompt')));e=P('Energy');yield from press();yield from pause(1);ck(P('Energy')>e,'batterie : reserve %d puis %d'%(e,P('Energy')))
    yield from shot('09_batterie')
    # capture : aller au contact de l'infecte de B2, puis repartir du poste (dans B1, le danger doit retomber)
    e,rem=P('Energy'),P('Remaining');q=I.get_actor_location();t=now();ck(P('CaughtCount')==0,'aucune capture sur le trajet normal')
    while not P('Caught') and now()-t<8:
        p=pawn.get_actor_location();d=u.Vector(q.x-p.x,q.y-p.y,0);d.normalize();pawn.add_movement_input(d,1.0,True);turn(ML.conv_vector_to_rotator(d),5);yield 0
    ck(P('Caught'),'contact : le joueur est attrape');yield from pause(.35);yield from shot('09c_attrape');t=now()
    while P('Caught') and now()-t<5:yield 0
    yield from pause(1.2);q=pawn.get_actor_location();ck(P('PlayerZoneId')==1 and q.x<600 and not P('DangerLevel'),'reprise au poste B1 (%d,%d)'%(q.x,q.y));ck(P('Energy')==e and rem-40<=P('Remaining')<=rem-30,'energie gardee, aube %d puis %d'%(rem,P('Remaining')));yield from shot('09d_reprise')
    for x,y in((1150,600),(1700,600),(2560,600),(2730,980)):yield from go(x,y)
    yield from go(3140,560);yield from look(3140,680,170);ck('bouton rouge' in str(P('FocusPrompt')),'panneau G1 : '+str(P('FocusPrompt')));yield from shot('09b_G1_hors_tension');yield from go(2730,980)
    yield from look(2730,1130,205);yield from shot('10_panneau_sas');yield from press();yield from pause(2);ck(P('ExitPowered') and not P('ExitDoorLocked') and P('ObjectiveZoneId')==0,'sas en service, porte ouverte');yield from shot('11_sas_ouvert')
    yield from go(2900,700);yield from go(3140,560);yield from look(3140,680,170);yield from shot('12_ordre_G1');yield from press();yield from pause(2);ck(P('ArrivedCount')==2 and P('ObjectiveZoneId')==5,'G1 sauve, objectif en B5')
    for x,y in((2950,750),(3000,960),(3000,1500),(2850,1700)):yield from go(x,y)
    yield from shot('13_B4')
    for x,y in((2300,1700),(1950,1720),(1830,1840)):yield from go(x,y)
    yield from look(1830,1980,170);yield from shot('14_ordre_G2');print('LK infection B1 a B6',[P('B%dInfection'%k) for k in range(1,7)],'invite',P('FocusPrompt'));yield from press();yield from pause(1);ck(P('ArrivedCount')==5,'G2 sauve : 5 sur 5');t=time.monotonic()
    ck(P('CaughtCount')==1,'une seule capture dans la partie, celle de l essai')
    # 3. epilogue et bilan
    while (P('SeqState')!=4 or P('SeqFade')) and time.monotonic()-t<15:yield 1
    yield from pause(2);ck(P('SeqState')==4,'epilogue lance');q=pawn.get_actor_location();print('LK position',round(q.x),round(q.y))
    for x,y in((2750,900),(3000,960),(3000,1500),(2901,2250),(2901,2800)):yield from go(x,y)
    yield from shot('15_cour');yield from go(2901,3380);yield from pause(1.5);yield from shot('16_retrouvailles');t=time.monotonic();E=W('WBP_End')[0]
    while not E.get_editor_property('Shown') and time.monotonic()-t<15:yield 1
    yield from pause(2);ck(E.get_editor_property('Shown') and str(E.get_editor_property('Num0').get_text())=='5','bilan : 5 sauves');yield from shot('17_bilan');yield from pause(5)
    print('LK','PASS' if not st['bad'] else 'FAIL','partie',st['bad'])
def tick(dt):
    try:
        if time.monotonic()-start>240:raise RuntimeError('timeout')
        if 'g' not in st:st['g']=play()
        if st['wait']>0:st['wait']-=1;return
        st['wait']=next(st['g']);return
    except StopIteration:pass
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    u.unregister_slate_post_tick_callback(h);u.SystemLibrary.quit_game(gworld(),None,u.QuitPreference.QUIT,False)
h=u.register_slate_post_tick_callback(tick)
