# PIE : attaque des infectes. C=base (distance, capture, penalite, reprise, protection), C=garde (prologue, cache, pause, sas manuel, bilan, Night1), C=zero (temps a zero sans sauve : bilan), C=zero1 (avec G1 sauve : epilogue), C=dist (ecart entre infectes, objets et trajets). Lecture seule.
import unreal as u,time,os,math,traceback
G=u.GameplayStatics;level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem);SY=u.get_default_object(u.SystemLibrary)
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'));C=os.environ.get('C','base')
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={'bad':[]}
def end():level.editor_request_end_play();u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def ck(ok,w):
    print('LK ok  ' if ok else 'LK BAD',w)
    if not ok:st['bad'].append(w)
def run(world,gm,gs):
    P=gs.get_editor_property;M=gm.get_editor_property;now=lambda:G.get_time_seconds(world);pawn=G.get_player_pawn(world,0);pc=G.get_player_controller(world,0)
    I={a.get_actor_label():a for a in G.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_Infecte.BP_Infecte_C'))}
    W=lambda n:WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/%s.%s_C'%(n,n)),False))[0];on=lambda x:x.get_visibility() not in(u.SlateVisibility.COLLAPSED,u.SlateVisibility.HIDDEN)
    def wait(s):
        t=now()
        while now()-t<s:yield 0
    def at(x,y):pawn.set_actor_location(u.Vector(x,y,92),False,True)
    def near(n,d,ang=180):
        p=I['Infecte_'+n].get_actor_location();a=math.radians(ang);at(p.x+d*math.cos(a),p.y+d*math.sin(a))
    def inf(k,x):SY.call_method('SetIntPropertyByName',(gs,'B%dInfection'%k,x));gs.call_method('NotifyStateChanged',())
    pos=lambda:pawn.get_actor_location();poste=lambda:math.hypot(pos().x-M('CatchPointX'),pos().y-M('CatchPointY'))<25
    DB=lambda n,v:SY.call_method('SetDoublePropertyByName',(gm,n,v))
    # la propagation est coupee : seules les infections forcees comptent
    DB('SpreadProbability',0.0)
    DB('ChaseSpeed',0.0);DB('WanderSpeed',0.0)   # infectes tenus sur place : on verifie ici les distances ; la poursuite est dans mob_test.py
    if C=='dist':
        R=M('HeartDistance');S={'depart':(420,430),'porte B1-B2':(1200,600),'porte B2-B3':(2400,600),'porte B3-B4':(3000,1200),'porte B4-B5':(2400,1800),'porte B5-B6':(1200,1800),'B4':(2850,1700),'cour':(2901,2250)}
        for c in('BP_DoorLever','BP_Pickup','BP_ExitPanel','BP_RescuePoint','BP_ChoiceSwitch','BP_ControlDesk','BP_ExitCounter','BP_Survivor'):
            for a in G.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/%s.%s_C'%(c,c))):l=a.get_actor_location();S[a.get_actor_label()]=(l.x,l.y)
        def seg(p,a,b):
            dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p.x-a[0])*dx+(p.y-a[1])*dy)/(dx*dx+dy*dy)));return math.hypot(p.x-a[0]-t*dx,p.y-a[1]-t*dy)
        TR={'poste-B2':((420,430),(1200,600)),'traversee B2':((1200,600),(2400,600)),'porte B1 - batterie B2':((1200,600),(1800,1000)),'batterie B2 - porte B3':((1800,1000),(2400,600)),'B3 - sas':((2400,600),(2730,1050)),'sas - G1':((2730,1050),(3140,560)),'G1 - B4':((3140,560),(3000,1200)),'B4':((3000,1200),(2850,1700)),'B4 - B5':((2850,1700),(2400,1800)),'B5 - G2':((2400,1800),(1830,1840)),'G2 - batterie B5':((1830,1900),(1640,2140)),'B4 - batterie B4':((3000,1200),(3420,2070)),'B4 - cour':((3000,1200),(2901,2400)),'B5 - B6':((1830,1840),(1200,1800))}
        for n,a in sorted(I.items()):
            p=a.get_editor_property('Maison');k,o=min((math.hypot(p.x-x,p.y-y),m) for m,(x,y) in S.items());t,m=min((seg(p,*v),q) for q,v in TR.items())
            ck(k>170 and t>150,'%s (%d,%d) : objet le plus proche %s a %d cm, trajet %s a %d cm'%(n,p.x,p.y,o,k,m,t))
        ck(math.hypot(I['Infecte_B1'].get_actor_location().x-M('CatchPointX'),I['Infecte_B1'].get_actor_location().y-M('CatchPointY'))>R,'reprise hors de portee de l infecte de B1');return
    if C=='garde':   # avant la nuit : foyer visible, joueur dessus
        near('B2_Foyer',30);yield from wait(.6);ck(not P('Caught') and P('DangerLevel')==0,'avant la nuit (SeqState %d) : rien'%P('SeqState'));at(420,430);yield 5
    gm.call_method('BeginShift',(False,));yield from wait(.4);E=P('Energy')
    if C=='base':
        ck(P('DangerLevel')==0 and not P('Caught'),'debut : aucun danger au poste');L=[]
        for d in(400,300,220,120,220,400):near('B2_Foyer',d);yield from wait(.3);L.append(P('DangerLevel'))
        ck(L==[0,1,2,3,2,0] and not P('Caught'),'danger selon la distance %s, pas de capture a 1,2 m'%L)
        gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 2;gm.call_method('RestoreExit',());yield 5;gm.call_method('RequestLocalSend',('G1',));yield from wait(1.5);E=P('Energy');sas=(P('ExitPowered'),P('ExitDoorLocked'),P('ArrivedCount'),P('LootTaken'));print('LK avant',E,sas)
        ck(sas[0] and sas[2]==2,'preparation : sas en service, G1 sauve');n0=M('NightStart');near('B2_Foyer',80);yield from wait(.25)
        ck(P('Caught') and P('CaughtCount')==1,'capture a 0,8 m');ck(abs(n0-M('NightStart')-30)<.01 and abs(P('Remaining')-(M('NightStart')+M('NightLengthSeconds')-now()))<1.2,'30 s de moins, reste %d'%P('Remaining'))
        ck(not on(W('WBP_Hud')),'HUD masque');yield from wait(.7);ck(on(W('WBP_Sequence').get_editor_property('CaptureLayer')),'texte de capture');ck(P('CaughtCount')==1,'une seule capture pendant le fondu')
        yield from wait(1.2);ck(not P('Caught') and poste() and P('PlayerZoneId')==1,'reprise au poste B1 : %d,%d zone %d'%(pos().x,pos().y,P('PlayerZoneId')));ck(on(W('WBP_Hud')) and not on(W('WBP_Sequence').get_editor_property('CaptureLayer')),'HUD revenu, texte retire')
        ck(P('Energy')==max(0,E-M('CatchEnergyLoss')) and M('CatchEnergyLoss')==10,'10 unites de reserve en moins : %d puis %d'%(E,P('Energy')));ck(sas==(P('ExitPowered'),P('ExitDoorLocked'),P('ArrivedCount'),P('LootTaken')) and not P('Finished'),'sas, sauves et batteries conserves')
        inf(1,3);near('B1',60);yield from wait(2);ck(not P('Caught'),'protection apres la reprise');at(420,430);yield from wait(4);n=P('CaughtCount');yield from wait(2);ck(P('CaughtCount')==n==1,'infecte en B1 : pas de capture en boucle au poste')
        near('B1',60);yield from wait(.3);ck(P('Caught') and P('CaughtCount')==2,'protection terminee : deuxieme capture');yield from wait(2);ck(poste() and not P('Caught'),'deuxieme reprise')
        SY.call_method('SetDoublePropertyByName',(gs,'Energy',4.0));DB('CatchSafeUntil',0.0);near('B2_Foyer',80);yield from wait(2.4);ck(P('CaughtCount')==3 and P('Energy')==0 and not P('Finished'),'reserve 4 : tombe a zero, jamais dessous (%s), la nuit continue'%P('Energy'))
    if C=='garde':
        near('B3',20);yield from wait(.6);ck(not P('Caught') and P('DangerLevel')==0,'infecte cache : rien');at(420,430);yield 3
        G.set_game_paused(world,True);near('B2_Foyer',40);t=time.monotonic()
        while time.monotonic()-t<1.5:yield 0
        ck(not P('Caught'),'en pause : rien');at(420,430);G.set_game_paused(world,False);yield from wait(.3);ck(not P('Caught'),'reprise de pause loin : rien')
        at(2730,1000);yield from wait(.3);gm.call_method('BeginManualExit',());yield from wait(1.2);r=P('ManualExitRemaining');ck(0<r<20,'commande manuelle en cours %s'%r);inf(3,3);near('B3',70);yield from wait(.3)
        ck(P('Caught') and P('ManualExitRemaining')==0 and not P('ExitPowered'),'capture : commande manuelle interrompue');yield from wait(2.2);ck(poste() and P('ManualExitRemaining')==0 and not P('ExitPowered'),'le sas ne reprend pas seul')
        at(2730,1000);yield from wait(.3);gm.call_method('BeginManualExit',());yield from wait(.7);ck(P('ManualExitRemaining')>0,'commande manuelle a nouveau possible');gm.call_method('ReleaseManualExit',());yield from wait(4)
        SY.call_method('SetBoolPropertyByName',(gm,'ExploMode',False));near('B2_Foyer',40);yield from wait(.5);ck(not P('Caught'),'reglages Night1 : rien');at(420,430);yield from wait(.3);SY.call_method('SetBoolPropertyByName',(gm,'ExploMode',True))
        for s in(4,5):SY.call_method('SetIntPropertyByName',(gs,'SeqState',s));near('B2_Foyer',40);yield from wait(.4);ck(not P('Caught'),'epilogue %d : rien'%s)
        at(420,430);yield from wait(.3);SY.call_method('SetIntPropertyByName',(gs,'SeqState',0));gm.call_method('Dawn',());near('B2_Foyer',40);yield from wait(.6);ck(P('Finished') and not P('Caught') and P('CaughtCount')==1,'bilan : rien')
    if C in('zero','zero1'):
        if C=='zero1':gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 2;gm.call_method('RestoreExit',());yield 5;gm.call_method('RequestLocalSend',('G1',));yield from wait(1);ck(P('ArrivedCount')==2,'G1 sauve')
        DB('NightStart',now()-M('NightLengthSeconds')+12)
        near('B2_Foyer',60);yield from wait(.3);ck(P('Caught') and not P('Finished'),'capture a 12 s de l aube, reste %d'%P('Remaining'));yield from wait(1);ck(not P('Finished'),'la nuit ne finit pas pendant le fondu');yield from wait(1.3)
        ck(P('Finished') and not P('Caught') and P('Remaining')==0,'temps a zero : nuit finie')
        if C=='zero':
            yield from wait(2);t=time.monotonic()
            while P('ChoiceOpen') and time.monotonic()-t<3:yield 0
            print('LK choix',P('ChoiceOpen'),'seq',P('SeqState'));ck(W('WBP_End').get_editor_property('Shown') or P('ChoiceOpen'),'bilan affiche')
        else:
            yield from wait(1.5);ck(P('SeqState')==4 and not P('SeqFade') and P('PlayerZoneId')==3,'epilogue normal en B3 : seq %d zone %d'%(P('SeqState'),P('PlayerZoneId')))
def tick(dt):
    try:
        if time.monotonic()-start>90:raise RuntimeError('timeout')
        w=ed.get_game_world()
        if not w:return
        gm,gs=G.get_game_mode(w),G.get_game_state(w)
        if not gs or not gs.get_editor_property('Ready'):return
        if 'g' not in st:st.update(g=run(w,gm,gs),n=30)
        if st['n']>0:st['n']-=1;return
        st['n']=next(st['g'])or 0;return
    except StopIteration:print('LK','PASS' if not st['bad'] else 'FAIL','attaque',C,st['bad'])
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    end()
u.EditorPythonScripting.set_keep_python_script_alive(True);h=u.register_slate_post_tick_callback(tick)
