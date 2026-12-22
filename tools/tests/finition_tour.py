# Jeu reel (-game), pilote par script (joueur place, puis visee et E) : captures et controles. C=lampe_a | lampe_b | sas | manuel | cour. Captures SHOTS/fin_*.png, suffixe SX.
import unreal as u,time,os,traceback
C=os.environ['C'];SX=os.environ.get('SX','');start=time.monotonic();st={'wait':20,'bad':[]};G=u.GameplayStatics;ML=u.MathLibrary
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'));SY=u.get_default_object(u.SystemLibrary)
def ck(ok,w):
    print('LK ok  ' if ok else 'LK BAD',w)
    if not ok:st['bad'].append(w)
def gworld():
    c=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()];return c[-1].get_world() if c else None
def run(w):
    pc=G.get_player_controller(w,0);pawn=pc.get_controlled_pawn();gs=G.get_game_state(w);gm=G.get_game_mode(w);P=gs.get_editor_property;now=lambda:G.get_time_seconds(w);cam=pawn.get_component_by_class(u.CameraComponent)
    L=pawn.get_component_by_class(u.SpotLightComponent);W=lambda n:WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/%s.%s_C'%(n,n)),False));one=lambda n:G.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n)))[0]
    SY.call_method('SetDoublePropertyByName',(gm,'SpreadProbability',0.0))
    for n in('ChaseSpeed','WanderSpeed'):SY.call_method('SetDoublePropertyByName',(gm,n,0.0))   # infectes tenus sur place : points de vue fixes ; la poursuite est dans mob_test.py et jouer.py
    def wait(s):
        t=now()
        while now()-t<s:yield 0
    def shot(n):u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/fin_%s%s.png'%(os.environ['SHOTS'],n,SX));print('LK image',n);yield 5
    def see(p,t,s=1.3):
        if p:pawn.set_actor_location(u.Vector(p[0],p[1],92),False,True)
        yield 2;pc.set_control_rotation(ML.find_look_at_rotation(cam.get_world_location(),u.Vector(*t)));yield from wait(s)
    def go(x,y,r=40,lim=9):
        t=now()
        while True:
            q=pawn.get_actor_location();d=u.Vector(x-q.x,y-q.y,0)
            if d.length()<r:return
            if now()-t>lim:ck(False,'bloque vers %d,%d en %d,%d'%(x,y,q.x,q.y));return
            d.normalize();pawn.add_movement_input(d,1.0,True);pc.set_control_rotation(ML.r_interp_to(pc.get_control_rotation(),ML.conv_vector_to_rotator(d),G.get_world_delta_seconds(w),5));yield 0
    def press():pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 5
    def nuit():W('WBP_Intro')[0].call_method('OnGuided',());yield 30
    lamp=lambda:(gm.call_method('ToggleLamp',()),P('LampOn') and L.is_visible())[1]
    ck(not P('HasLamp') and not lamp(),'foret : sans lampe, F sans effet')
    gm.call_method('SequenceEvent',('Interphone',));yield 5
    a=one('BP_LampeSol');z=a.get_actor_location()
    if C.startswith('lampe'):
        ck(str(P('SeqObjective')).startswith('Prendre la lampe'),'objectif : '+str(P('SeqObjective')))
        yield from see((205,-420),(z.x,z.y,z.z+5),2);yield from shot('couloir_vue')
        yield from see((190,-330),(z.x,z.y,z.z+5));print('LK invite',P('FocusPrompt'));ck(P('FocusPrompt')=='E · Prendre la lampe','invite de la lampe');yield from shot('lampe_invite')
        if C=='lampe_a':
            yield from press();yield from wait(.6);ck(P('HasLamp') and a.get_editor_property('hidden') and P('FocusPrompt')=='','lampe prise, objet et invite retires');ck(P('SeqSubtitle')=='F · Allumer la lampe' and not P('ShiftStarted'),'retour : '+str(P('SeqSubtitle')));yield from shot('lampe_prise')
            ck(lamp(),'allumee dans le couloir');yield from wait(1);yield from shot('lampe_couloir')
            gm.call_method('TakeLamp',());ck(P('HasLamp'),'seconde prise sans effet')
        else:ck(not lamp(),'couloir : F sans effet sans la prise')
        for x,y in((200,-60),(205,420)):yield from go(x,y,35)
        yield from wait(1);ck(P('SeqState')==3 and not P('ShiftStarted'),'briefing, chrono arrete');yield from nuit();ck(P('ShiftStarted') and P('HasLamp')==(C=='lampe_a'),'nuit lancee, lampe %s'%P('HasLamp'))
        if C=='lampe_b':ck(not lamp(),'nuit : F sans effet sans lampe')
        if C=='lampe_a' and not P('LampOn'):lamp()
        on=C=='lampe_a';s='avec' if on else 'sans'
        for x,y in((600,600),(1150,600)):yield from go(x,y)
        yield from wait(1.5);yield from shot('b2_porte_'+s)
        yield from go(1330,600);yield from see((1330,600),(2130,560,110),2.5);yield from shot('b2_entree_'+s)
        for n,p,t in(('foyer',(1900,860),(2200,1000,130)),('zombie',(1700,420),(2050,170,120)),('centre',(1700,600),(2400,600,130)),('batterie_loin',(1600,700),(1800,1060,90))):yield from see(p,t,2);yield from shot('b2_%s_%s'%(n,s))
        ck(P('CaughtCount')==0,'aucune capture')
        yield from go(1700,600);yield from go(1800,900);yield from see(None,(1800,1060,100));ck('batterie' in str(P('FocusPrompt')),'visee batterie : '+str(P('FocusPrompt')));e=P('Energy');yield from press();yield from wait(.5);ck(P('Energy')>e,'batterie prise %d puis %d'%(e,P('Energy')))
        yield from go(1900,650);yield from see(None,(2400,600,130),2);yield from shot('b2_sortie_'+s)
        yield from go(2300,600);yield from go(2560,600);yield from wait(.5);ck(P('PlayerZoneId')==3 and P('CaughtCount')==0,'B3 atteinte a pied, captures %d'%P('CaughtCount'))
        pawn.set_actor_location(u.Vector(2140,960,92),False,True);yield from wait(.4);ck(P('Caught'),'capture volontaire');yield from wait(3.5);ck(not P('Caught') and P('HasLamp')==on and P('LampOn')==on,'reprise : lampe gardee %s, allumee %s'%(P('HasLamp'),P('LampOn')))
        gi=G.get_game_instance(w);ck(gi.get_editor_property('HasLamp')==on and gi.get_editor_property('PrologueSeen'),'session : lampe %s'%gi.get_editor_property('HasLamp'))
        st['rejeu']=on;u.GameplayStatics.open_level(w,'L_Night1_3D');return
    gm.call_method('TakeLamp',());gm.call_method('SequenceEvent',('Poste',));yield 5;yield from nuit();sig=one('BP_SasSignal');T=lambda:str(sig.get_component_by_class(u.TextRenderComponent).text);PX={a.get_editor_property('Mode'):a for a in G.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/BP_ExitPanel.BP_ExitPanel_C'))}
    X=lambda m:' / '.join(str(t.text).replace('\n',' ').replace('<br>',' ') for t in PX[m].get_components_by_class(u.TextRenderComponent));J=PX['MANUAL'].get_editor_property('Jauge');LG=lambda:J.get_editor_property('relative_scale3d').x/.7 if J.is_visible() else 0
    if C=='cour':
        SY.call_method('SetDoublePropertyByName',(gs,'Energy',45.0));gm.call_method('RestoreExit',());yield from wait(2)
        yield from see((3000,1290),(3000,2100,150),2);yield from shot('b4_seuil');yield from see((3000,1290),(3490,1700,170),1.5);yield from shot('b4_compteur')
        for g in('G1','G2'):gm.call_method('RequestLocalSend',(g,));yield 5
        yield from see((3000,1290),(3000,2100,150),2);t=now()
        while P('SeqState')!=4 and now()-t<15:yield 1
        yield from wait(2);yield from see((3000,1290),(3000,2100,150),2);yield from shot('b4_seuil_5');yield from see((2901,2800),(2901,3800,150),2);yield from shot('cour')
        yield from go(2901,3380);yield from wait(1.5);yield from shot('retrouvailles');return
    yield from see((2730,700),(2950,1200,230),1.5);ck(T().startswith('FERM'),'hors tension : '+T());yield from shot('sas_ferme')
    print('LK plaques',X('PAY'),'|',X('MANUAL'))
    if C=='sas':
        ck('HORS TENSION' in X('PAY') and 'E · ALIMENTER · 30 UNITÉS' in X('PAY') and 'MAINTENIR E · 20 s' in X('MANUAL') and not LG(),'libelles des deux commandes, jauge vide')
        for n,p,t in(('payer',(2730,980),(2730,1130,205)),('payer_centre',(2712,960),(2712,1130,192))):
            yield from see(p,t);ck('Alimenter' in str(P('FocusPrompt')) and P('FocusHigh'),'invite haute : '+str(P('FocusPrompt')));yield from shot('sas_'+n)
        yield from see((2712,960),(2712,1130,192));e=P('Energy');yield from press();ck(not P('ExitPowered') and P('Energy')==e,'20 unites : refus sans debit')
        gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 5;e=P('Energy');yield from press();yield from wait(1.5);ck(P('ExitPowered') and e-P('Energy')==30,'paiement : %d puis %d'%(e,P('Energy')));ck(T().startswith('OUVERT ·') and not P('FocusHigh') and P('FocusPrompt')=='','ouvert : '+T());yield from shot('sas_paye');e=P('Energy');yield from press();yield from wait(.5);ck(P('Energy')==e and 'PASSAGE OUVERT' in X('PAY') and 'PASSAGE OUVERT' in X('MANUAL'),'deuxieme appui sans debit : %d ; %s'%(P('Energy'),X('PAY')))
    else:
        yield from see((2712,960),(2712,1130,122));ck(P('FocusManual') and not P('FocusHigh'),'platine manuelle visee');yield from shot('sas_manuel_pret');e=P('Energy')
        pawn.call_method('PointerPress',());yield from wait(3);ck(P('ManualExitRemaining')>0 and T().startswith('OUVERTURE'),'maintien : '+T());a=LG();yield from shot('sas_maintien');yield from wait(1.5);ck(0<a<LG()<.5 and 'RELÂCHER' in X('MANUAL'),'jauge croissante %.2f puis %.2f ; %s'%(a,LG(),X('MANUAL')))
        pawn.call_method('PointerRelease',());yield from wait(.6);ck(P('ManualExitRemaining')==0 and not P('ExitPowered') and T().startswith('FERM') and P('Energy')==e and not LG() and '20 s' in X('MANUAL'),'relachement : retour a zero, '+T());yield from shot('sas_annule')
        pawn.call_method('PointerPress',());yield 2;ck(P('ManualExitRemaining')>19.4,'nouvel essai depuis %.1f s'%P('ManualExitRemaining'));yield from wait(2);yield from see(None,(2950,1200,230),.6);yield from shot('sas_maintien_baie');yield from see(None,(2712,1130,122),.3)
        if not P('ManualExitRemaining'):print('LK maintien coupe en tournant la tete');pawn.call_method('PointerRelease',());yield 5;pawn.call_method('PointerPress',())
        G.set_global_time_dilation(w,3);t=now()
        while not P('ExitPowered') and now()-t<30:yield 0
        G.set_global_time_dilation(w,1);print('LK maintien final',round(now()-t,1),'s');pawn.call_method('PointerRelease',());yield from wait(1);ck(P('ExitPowered') and P('Energy')==e and T().startswith('OUVERT ·'),'ouvert sans debit : %d, %s'%(P('Energy'),T()))
    yield from see((2730,700),(2950,1200,230),1.5);yield from shot('sas_ouvert_'+C);yield from go(2900,700);yield from go(3000,960);yield from go(3000,1500);ck(P('PlayerZoneId')==4,'passage a pied jusqu a B4')
def rejeu(w):
    gs=G.get_game_state(w);P=gs.get_editor_property;on=st['rejeu'];yield 20;gm=G.get_game_mode(w);ck(P('SeqState')==3 and P('HasLamp')==on,'rejeu sans prologue : etat %d, lampe %s'%(P('SeqState'),P('HasLamp')))
    WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/WBP_Intro.WBP_Intro_C'),False))[0].call_method('OnGuided',());yield 30;gm.call_method('ToggleLamp',());ck(P('LampOn')==on,'rejeu : F %s'%P('LampOn'))
def tick(dt):
    try:
        w=gworld()
        if time.monotonic()-start>80:raise RuntimeError('timeout')
        if not w or not G.get_game_state(w) or not G.get_game_state(w).get_editor_property('Ready'):return
        if 'g' not in st:st['g']=run(w)
        if 'attente' in st:
            if G.get_game_state(w).get_editor_property('ShiftStarted'):return
            del st['attente'];st['g']=rejeu(w)
        if st['wait']>0:st['wait']-=1;return
        try:st['wait']=next(st['g'])or 0;return
        except StopIteration:
            if 'rejeu' in st and 'fait' not in st:st['fait']=st['attente']=1;return
            print('LK','PASS' if not st['bad'] else 'FAIL','finition',C,st['bad'])
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    u.unregister_slate_post_tick_callback(h);u.SystemLibrary.quit_game(gworld(),None,u.QuitPreference.QUIT,False)
h=u.register_slate_post_tick_callback(tick)
