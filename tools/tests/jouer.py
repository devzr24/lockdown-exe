# Jeu reel (-game) : une partie jouee a pied, du menu au bilan, avec controle de chaque etape. A lancer par jouer.ps1 (fenetre visible, son actif).
# COURIR=1 : court sur le sentier et quand un infecte le poursuit (sinon marche toujours). LAMPE=0 : lampe eteinte la nuit. TOUR=1 : passe par les batteries de B4 et B5 avant G2.
# SENTIER = vitesse du temps sur le sentier (1 : vitesse reelle ; au-dela, les reperes peuvent etre depasses si l'image ralentit). Captures SHOTS/jeu_*.png. Seul raccourci : clics de menu envoyes aux boutons.
import unreal as u,time,os,sys,math,traceback
sys.path[:0]=[os.environ['LOCK_AUTHOR']+'/../t',os.environ['LOCK_AUTHOR']+'/../tests']
import pathgeo as pg
COURIR=os.environ.get('COURIR')=='1';LAMPE=os.environ.get('LAMPE','1')=='1';TOUR=os.environ.get('TOUR')=='1'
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
    PORTES=[(1200,600,1,0),(2400,600,1,0),(3000,1200,0,1),(2400,1800,-1,0),(1200,1800,-1,0)];st['chasse']=0.
    salle=lambda x,y:max(0,min(2,int(x//1200))) if y<1200 else 5-max(0,min(2,int(x//1200)))
    def nuit(x,y,r=45,essais=4):   # trajet de nuit : par les portes, court si on le poursuit ; attrape, il repart du poste comme un joueur
        while True:
            q=pawn.get_actor_location();a,b=salle(q.x,q.y),salle(x,y);d=1 if b>a else -1;L=[]
            for k in range(a,b,d):px,py,ux,uy=PORTES[k if d>0 else k-1];L+=[(px-120*ux*d,py-120*uy*d),(px+120*ux*d,py+120*uy*d)]
            pris=False
            for wx,wy in L+[(x,y)]:
                t=now()
                while True:
                    if P('Caught'):pris=True;break
                    q=pawn.get_actor_location();v=u.Vector(wx-q.x,wy-q.y,0);suivi=any(i.get_editor_property('Chasse') for i in INF)
                    if v.length()<r:break
                    if now()-t>12:ck(False,'bloque vers %d,%d en %d,%d'%(wx,wy,q.x,q.y));return False
                    if suivi:st['chasse']+=G.get_world_delta_seconds(w)
                    if COURIR and suivi!=st.get('court'):gm.call_method('SetRunWanted',(suivi,False));st['court']=suivi
                    v.normalize();pawn.add_movement_input(v,1.0,True);turn(ML.conv_vector_to_rotator(v),5);yield 0
                if pris:break
            if not pris:return True
            q=pawn.get_actor_location();st['court']=None;print('LK attrape en',round(q.x),round(q.y));essais-=1
            while P('Caught'):yield 0
            if not essais:ck(False,'attrape trop de fois');return False
    INF=G.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/BP_Infecte.BP_Infecte_C'))
    def look(x,y,z,s=.9):
        t=now()
        while now()-t<s:turn(ML.find_look_at_rotation(cam.get_world_location(),u.Vector(x,y,z)),7);yield 0
        pc.set_control_rotation(ML.find_look_at_rotation(cam.get_world_location(),u.Vector(x,y,z)));yield 4
    def press():pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 5
    # 1. sentier, interphone, couloir, briefing
    ck(P('SeqState')==1,'depart sur le sentier');yield from shot('02_sentier');G.set_global_time_dilation(w,float(os.environ.get('SENTIER','1')));radio=0
    if COURIR:gm.call_method('SetRunWanted',(True,False))
    q=pawn.get_actor_location();t0=now()
    for i in range(pg.pres(q.x,q.y)+4,len(pg.S),6):
        if not (yield from go(*pg.S[i],90,12)):break
        if P('SeqSubtitle') and not radio:radio=1;yield from shot('03_radio')
    G.set_global_time_dilation(w,1);ck(radio,'appel radio pendant la marche');yield from go(420,-2122);yield from go(370,-1440,40);print('LK',('course' if COURIR else 'marche')+' jusqu a l interphone',round(now()-t0,1),'s de jeu');gm.call_method('SetRunWanted',(False,False))
    i=next(iter(G.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/BP_Intercom.BP_Intercom_C')))).get_actor_location();yield from look(i.x,i.y,i.z);yield from shot('04_interphone');yield from press();yield from pause(1.5)
    ck(P('SeqState')==2,'interphone : la porte s ouvre')
    for x,y in((280,-1400),(280,-1230),(250,-900),(200,-600)):yield from go(x,y)
    yield from shot('05_couloir')
    yield from go(200,-330,35);l=G.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/BP_LampeSol.BP_LampeSol_C'))[0].get_actor_location();yield from look(l.x,l.y,l.z+4);ck(P('FocusPrompt')=='E · Prendre la lampe','invite : '+str(P('FocusPrompt')));yield from shot('05b_lampe');yield from press();yield from pause(.6);ck(P('HasLamp'),'lampe prise');gm.call_method('ToggleLamp',());yield from pause(.8);ck(P('LampOn'),'lampe allumee dans le couloir');yield from shot('05c_lampe_allumee')
    for x,y in((200,-60),(205,420)):yield from go(x,y,35)
    yield from pause(3);ck(P('SeqState')==3 and len(W('WBP_Intro'))==1,'briefing au poste');yield from shot('06_briefing');W('WBP_Intro')[0].get_editor_property('StartGuided').on_clicked.broadcast();yield from pause(2)
    # 2. la nuit
    if not os.environ.get('HASARD'):u.get_default_object(u.SystemLibrary).call_method('SetDoublePropertyByName',(gm,'SpreadProbability',0.0));ck(gm.get_editor_property('SpreadProbability')==0,'propagation coupee pour l essai')   # en memoire seulement ; HASARD=1 garde la propagation reelle, qui peut tuer G2 avant l'ordre
    ck(P('ShiftStarted') and P('SeqState')==0 and P('ObjectiveZoneId')==3,'nuit lancee, objectif en B3');yield from shot('07_nuit_B1');print('LK aube dans',P('Remaining'),'s')
    if not LAMPE and P('LampOn'):gm.call_method('ToggleLamp',())
    I=next(a for a in INF if a.get_actor_label()=='Infecte_B2_Foyer');yield from nuit(1330,600)
    if P('Caught')==False:yield from look(2100,700,130)
    yield from shot('08_infectes_B2');son=I.get_component_by_class(u.AudioComponent).is_playing()
    if os.environ.get('MUET'):print('LK rale non controle : jeu lance sans son')
    else:ck(son,'rale en lecture dans B2')
    def agir(x,y,vise,fait,invite=None,image=None,n=5):   # aller a un objet, le viser, l'utiliser ; recommence si on est attrape avant
        for _ in range(n):
            if not (yield from nuit(x,y,40)):return
            yield from look(*vise,.6)
            if P('Caught') or math.hypot(pawn.get_actor_location().x-x,pawn.get_actor_location().y-y)>120:continue
            if invite:ck(invite in str(P('FocusPrompt')),'invite : '+str(P('FocusPrompt')))
            if image:yield from shot(image)
            yield from press();yield from pause(.6)
            if fait():return
        ck(False,'action impossible en %d,%d'%(x,y))
    e=P('Energy');yield from agir(1800,900,(1800,1060,100),lambda:P('Energy')>e,'batterie','09_batterie');ck(P('Energy')>e,'batterie : reserve %d puis %d'%(e,P('Energy')))
    st['voulu']=0;print('LK captures avant l essai',P('CaughtCount'),'poursuivi',round(st['chasse'],1),'s')
    if os.environ.get('ESSAI_CAPTURE','1')=='1':   # se laisser prendre une fois : reprise au poste, 10 unites et 30 s de moins
        while P('Caught'):yield 0
        yield from nuit(1800,900);gm.call_method('SetRunWanted',(False,False));e,rem,n0=P('Energy'),P('Remaining'),P('CaughtCount');t=now()
        while not P('Caught') and now()-t<12:
            p=pawn.get_actor_location();q=I.get_actor_location();d=u.Vector(q.x-p.x,q.y-p.y,0);d.normalize();pawn.add_movement_input(d,1.0,True);turn(ML.conv_vector_to_rotator(d),5);yield 0
        ck(P('Caught'),'contact : le joueur est attrape');yield from pause(.35);yield from shot('09c_attrape');t=now()
        while P('Caught') and now()-t<5:yield 0
        yield from pause(1.2);q=pawn.get_actor_location();ck(P('PlayerZoneId')==1 and q.x<600 and not P('DangerLevel'),'reprise au poste B1 (%d,%d)'%(q.x,q.y));ck(P('Energy')==max(0,e-10) and rem-46<=P('Remaining')<=rem-30,'reserve %d puis %d, aube %d puis %d'%(e,P('Energy'),rem,P('Remaining')));ck(P('CaughtCount')==n0+1,'une capture de plus');st['voulu']=1;yield from shot('09d_reprise')
    if P('Energy')>=30:yield from agir(2730,980,(2730,1130,205),lambda:P('ExitPowered'),None,'10_panneau_sas')
    else:   # pas assez de reserve apres des captures : commande manuelle, gratuite, E maintenu
        print('LK reserve %d : sas a la main'%P('Energy'));t=now()
        while not P('ExitPowered') and now()-t<90:
            yield from nuit(2712,960);yield from look(2712,1130,122,.8);pawn.call_method('PointerPress',());n=P('CaughtCount');t1=now()
            while not P('ExitPowered') and P('CaughtCount')==n and now()-t1<23:yield 0
            pawn.call_method('PointerRelease',())
            while P('Caught'):yield 0
    yield from pause(1.4);ck(P('ExitPowered') and not P('ExitDoorLocked') and P('ObjectiveZoneId')==0,'sas en service, porte ouverte');yield from shot('11_sas_ouvert')
    yield from agir(3140,560,(3140,680,170),lambda:P('ArrivedCount')==2,None,'12_ordre_G1');yield from pause(1.4);ck(P('ArrivedCount')==2 and P('ObjectiveZoneId')==5,'G1 sauve, objectif en B5')
    yield from nuit(2850,1700);yield from shot('13_B4')
    if TOUR:
        for c,x,y,vx,vy in(('B4',3317,1960,3502,2070),('B5',1640,2130,1640,2240)):e=P('Energy');yield from agir(x,y,(vx,vy,110),lambda:P('Energy')>e or P('Energy')>=100);print('LK batterie',c,e,P('Energy'),P('FocusPrompt'))
    print('LK avant G2 : aube dans',P('Remaining'),'s')
    print('LK infection B1 a B6',[P('B%dInfection'%k) for k in range(1,7)]);yield from agir(1830,1840,(1830,1980,170),lambda:P('ArrivedCount')==5,None,'14_ordre_G2');yield from pause(.6);ck(P('ArrivedCount')==5,'G2 sauve : 5 sur 5');t=time.monotonic()
    print('LK bilan partie : COURIR',COURIR,'LAMPE',LAMPE,'TOUR',TOUR,'captures subies',P('CaughtCount')-st['voulu'],'poursuivi',round(st['chasse'],1),'s, aube dans',P('Remaining'),'s')
    ck(P('CaughtCount')-st['voulu']<=2,'captures subies : %d'%(P('CaughtCount')-st['voulu']))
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
