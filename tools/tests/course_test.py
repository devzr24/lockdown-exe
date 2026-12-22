# PIE : course. C=nuit (vitesses, endurance, essoufflement, recuperation, maintien et bascule, capture), C=hors (sentier sans limite, briefing, pause, reperage, reglages Night1, bilan). Lecture seule. Les frappes reelles sont dans course_touches.py.
import unreal as u,time,os,math,traceback
G=u.GameplayStatics;level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem);SY=u.get_default_object(u.SystemLibrary);C=os.environ.get('C','nuit');WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
import sys;sys.path[:0]=[os.environ['LOCK_AUTHOR']+'/../t',os.environ['LOCK_AUTHOR']+'/../tests'];import pathgeo as pg
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={'bad':[]}
def end():level.editor_request_end_play();u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def ck(ok,w):
    print('LK ok  ' if ok else 'LK BAD',w)
    if not ok:st['bad'].append(w)
def run(world,gm,gs):
    P=gs.get_editor_property;M=gm.get_editor_property;now=lambda:G.get_time_seconds(world);pawn=G.get_player_pawn(world,0);pos=pawn.get_actor_location;H=WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_Hud.WBP_Hud_C'),False))[0]
    v=lambda:math.hypot(pawn.get_velocity().x,pawn.get_velocity().y);DB=lambda n,x:SY.call_method('SetDoublePropertyByName',(gm,n,x));SB=lambda o,n,x:SY.call_method('SetBoolPropertyByName',(o,n,x));want=lambda on,st=False:gm.call_method('SetRunWanted',(on,st))
    jauge=lambda:H.get_editor_property('CourseExplo').get_visibility()!=u.SlateVisibility.COLLAPSED;txt=lambda:str(H.get_editor_property('CourseText').get_text())
    def at(x,y):pawn.set_actor_location(u.Vector(x,y,92),False,True)
    st['dir']=1
    def marche(s,stop=lambda:False,x0=700,x1=2200):   # va-et-vient de B1 a B2, sur la ligne des portes
        t=now()
        while now()-t<s and not stop():
            if pos().x>x1:st['dir']=-1
            if pos().x<x0:st['dir']=1
            pawn.add_movement_input(u.Vector(st['dir'],0,0),1.0);yield 0
    def wait(s):
        t=now()
        while now()-t<s:yield 0
    for n,x in(('SpreadProbability',0.0),('ChaseSpeed',0.0),('WanderSpeed',0.0),('CatchDistance',1.0)):DB(n,x)
    if C=='nuit':
        gm.call_method('BeginShift',(False,));yield 5;at(800,600);yield 5;yield from marche(.8);ck(390<v()<410 and not P('Running'),'marche : %d cm/s'%v());ck(not jauge(),'jauge cachee quand l endurance est pleine')
        want(True);yield from wait(1);ck(not P('Running') and P('Stamina')==1,'a l arret, la touche ne fatigue pas');at(800,600);t=now();yield from marche(1.);ck(580<v()<620 and P('Running'),'course : %d cm/s'%v());ck(jauge() and txt()=='Endurance' and .6<P('Stamina')<.95,'jauge visible, endurance %.2f'%P('Stamina'))
        yield from marche(8,lambda:P('Winded'));d=now()-t;ck(P('Winded') and 4.6<d<5.8 and P('Stamina')==0,'essouffle apres %.1f s'%d);yield from marche(.5);ck(390<v()<410 and not P('Running') and txt()=='Essoufflé','essouffle : %d cm/s, %s'%(v(),txt()))
        t=now();yield from marche(6,lambda:P('Running'));ck(P('Running') and 1.5<now()-t<2.6,'touche tenue : la course reprend apres %.1f s'%(now()-t));want(False);yield from marche(.4);ck(not P('Running') and 390<v()<410,'touche relachee : marche')
        a=P('Stamina');t=now()
        while P('Stamina')<1 and now()-t<10:yield 0
        d=(now()-t)/max(.01,1-a);ck(7<d<9,'recuperation complete en %.1f s'%d);yield from wait(.4);ck(not M('RunActive') and not jauge(),'minuteur arrete, jauge cachee')
        want(True,True);yield from marche(.8);ck(P('Running'),'clic du stick : course');yield from wait(.6);ck(not P('Running') and not M('RunWanted'),'clic du stick : l arret met fin a la course');yield from marche(.6);ck(not P('Running'),'puis marche normale')
        want(True);yield from marche(.6);E=P('Energy');DB('CatchDistance',100.0);DB('CatchSafeUntil',0.0);f=next(a for a in G.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_Infecte.BP_Infecte_C')) if a.get_actor_label()=='Infecte_B2_Foyer').get_actor_location();at(f.x-60,f.y);yield from wait(.4);ck(P('Caught') and not P('Running') and not M('RunWanted'),'capture : la course s arrete');yield from wait(2.2);DB('CatchDistance',1.0);at(800,600);yield from marche(.7);ck(not P('Running') and not P('Caught'),'reprise en marchant');ck(P('Energy')==E-M('CatchEnergyLoss'),'courir ne coute rien : seules les 10 unites de la capture sont parties')
    else:
        ck(P('SeqState')==1,'depart sur le sentier');s0=pos();r=math.radians(G.get_player_controller(world,0).get_control_rotation().yaw);want(True);t=now()
        while now()-t<7:
            i=pg.pres(pos().x,pos().y)+5;q=pg.S[min(i,len(pg.S)-1)];d=u.Vector(q[0]-pos().x,q[1]-pos().y,0);d.normalize();pawn.add_movement_input(d,1.0);yield 0
        ck(P('Running') and P('Stamina')==1 and v()>570,'sentier : 7 s de course sans fatigue, %d cm/s'%v());ck(not jauge() or not H.is_visible(),'pas de jauge sur le sentier');want(False)
        for n in('Interphone','Poste'):gm.call_method('SequenceEvent',(n,))
        yield 5;want(True);yield from marche(.6,x0=0,x1=9999);ck(P('SeqState')==3 and not P('Running'),'briefing : pas de course');gm.call_method('BeginShift',(False,));yield 5
        ch=lambda d,c=False:bool(gm.call_method('InfectedChase',('B2',d,c)));at(1500,600);want(False);yield from wait(1);ck(P('PlayerZoneId')==2,'en B2');DB('CatchSafeUntil',0.0);w=[ch(d) for d in(340,360,590)];SB(gs,'Running',True);k=[ch(d) for d in(340,590,610)];SB(gs,'Running',False);ck(w==[True,False,False] and k==[True,True,False],'repere a 3,5 m en marchant %s, a 6 m en courant %s'%(w,k))
        want(True);yield from marche(.6);e=P('Stamina');G.set_game_paused(world,True);t=time.monotonic()
        while time.monotonic()-t<1:yield 0
        ck(P('Stamina')==e,'pause : endurance figee');G.set_game_paused(world,False);yield from marche(.5);ck(P('Running'),'course apres la pause')
        SB(gm,'ExploMode',False);yield from marche(.6);ck(not P('Running') and 390<v()<410,'reglages Night1 : pas de course, %d cm/s'%v());SB(gm,'ExploMode',True);want(True);yield from marche(.6);ck(P('Running'),'Exploration : course');gm.call_method('Dawn',());yield from marche(.6);ck(P('Finished') and not P('Running'),'bilan : pas de course')
def tick(dt):
    try:
        if time.monotonic()-start>85:raise RuntimeError('timeout')
        w=ed.get_game_world()
        if not w:return
        gm,gs=G.get_game_mode(w),G.get_game_state(w)
        if not gs or not gs.get_editor_property('Ready'):return
        if 'g' not in st:st.update(g=run(w,gm,gs),n=30)
        if st['n']>0:st['n']-=1;return
        st['n']=next(st['g'])or 0;return
    except StopIteration:print('LK','PASS' if not st['bad'] else 'FAIL','course',C,st['bad'])
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    end()
u.EditorPythonScripting.set_keep_python_script_alive(True);h=u.register_slate_post_tick_callback(tick)
