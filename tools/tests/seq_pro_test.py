# Prologue en PIE : foret -> radio -> interphone (visee et E) -> porte -> poste -> briefing -> BeginShift. Lecture seule.
# TMP=1 : acteurs du prologue poses en memoire dans la cour (essai de la logique avant le decor). C=walk (marche a pied par les reperes du decor) | direct (BeginShift en foret) | seen (deja joue)
import unreal as u,time,os,traceback
C=os.environ.get('C','logic');TMP=os.environ.get('TMP');G=u.GameplayStatics
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
cl=lambda n:u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
if TMP:
    def sp(n,x,y,z,yaw=0,**k):
        a=ea.spawn_actor_from_class(cl(n),u.Vector(x,y,z),u.Rotator(pitch=0,yaw=yaw,roll=0))
        for p,v in k.items():a.set_editor_property(p,v)
        return a
    sp('BP_PrologueStart',500,-700,92,90);sp('BP_Intercom',322,-66,140);sp('BP_PrologueDoor',110,0,0)
    for n,x,y in(('RadioForet',300,-450),('Poste',200,500)):sp('BP_SeqZone',x,y,150,EventName=n)
if C=='seen':u.get_default_object(cl('GI_Lockdown')).set_editor_property('PrologueSeen',True)
level.editor_request_begin_play();start=time.monotonic();st={'bad':[]}
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
def end():
    u.get_default_object(cl('GI_Lockdown')).set_editor_property('PrologueSeen',False)
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def ck(ok,w):
    print('LK','ok  ' if ok else 'BAD ',w)
    if not ok:st['bad'].append(w)
def run(world,gm,gs):
    P=gs.get_editor_property;pc=G.get_player_controller(world,0);pawn=pc.get_controlled_pawn()
    W=lambda n:WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/%s.%s_C'%(n,n)),False))
    one=lambda n:G.get_all_actors_of_class(world,cl(n))[0]
    T=lambda n:str(W('WBP_Sequence')[0].get_editor_property(n+'Text').get_text()) if W('WBP_Sequence')[0].get_editor_property(n+'Layer').is_visible() else ''
    vis=lambda w:w.get_visibility() not in(u.SlateVisibility.COLLAPSED,u.SlateVisibility.HIDDEN)
    leaf=lambda:one('BP_PrologueDoor').get_component_by_class(u.StaticMeshComponent)
    if C=='seen':
        ck(P('SeqState')==3 and len(W('WBP_Intro'))==1,'deja joue : briefing direct');gm.call_method('BeginShift',(False,));yield 5;ck(P('SeqState')==0 and P('ShiftStarted'),'nuit lancee');return
    a=one('BP_PrologueStart').get_actor_location();b=pawn.get_actor_location()
    ck(P('SeqState')==1 and (a-b).length()<60,'depart au repere, SeqState 1');ck(not W('WBP_Intro'),'pas de briefing dehors');ck(not vis(W('WBP_Hud')[0]),'HUD masque')
    ck(T('Objective').startswith('Suivre le sentier'),'objectif : '+T('Objective'));ck(not P('ShiftStarted') and P('Remaining')==0 or not P('ShiftStarted'),'chrono arrete')
    ck(str(leaf().get_collision_profile_name())=='BlockAll' and abs(leaf().relative_rotation.yaw)<1,'porte fermee')
    if C=='direct':
        gm.call_method('BeginShift',(False,));yield 5;ck((P('SeqState'),P('SeqObjective'),P('ShiftStarted'))==(0,'',True),'BeginShift clot le prologue');ck(P('HasLamp') and G.get_game_instance(world).get_editor_property('HasLamp'),'couloir contourne : lampe donnee');ck(G.get_game_instance(world).get_editor_property('PrologueSeen'),'PrologueSeen ecrit par BeginShift');ck(vis(W('WBP_Hud')[0]) and not W('WBP_Intro'),'HUD de nuit, pas de briefing')
        for n in('RadioForet','Interphone','Poste'):gm.call_method('SequenceEvent',(n,))
        yield 3;ck(P('SeqState')==0 and P('SeqSubtitle')=='','evenements du prologue sans effet la nuit');return
    if C=='walk':
        import sys;sys.path[:0]=[os.environ['LOCK_AUTHOR']+'/../t',os.environ['LOCK_AUTHOR']+'/../tests']
        from pro_marche import walk
        yield from walk(world,gm,gs,pc,pawn,P,W,T,one,vis,ck);return
    gm.call_method('SequenceEvent',('Poste',));yield 2;ck(P('SeqState')==1,'poste ignore avant l interphone')
    z={x.get_editor_property('EventName'):x for x in G.get_all_actors_of_class(world,cl('BP_SeqZone'))}
    now=lambda:G.get_time_seconds(world)
    q=z['RadioForet'].get_actor_location();pawn.set_actor_location(u.Vector(q.x,q.y,92),False,False);yield 8
    ck(T('Subtitle').startswith('Vous m’entendez'),'radio : '+T('Subtitle'));t0=now()
    while P('SeqSubtitle') and now()-t0<12:yield 1
    print('LK sous-titre efface apres',round(now()-t0,1),'s');ck(P('SeqSubtitle')=='' ,'sous-titre efface')
    gm.call_method('SequenceEvent',('RadioForet',));yield 2;ck(P('SeqSubtitle')=='','radio une seule fois')
    i=one('BP_Intercom').get_actor_location();pawn.set_actor_location(u.Vector(i.x-20,i.y-110,92),False,False);yield 2
    cam=pawn.get_component_by_class(u.CameraComponent).get_world_location();pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(cam,i));yield 25
    ck(T('Prompt')=='E · Appeler','invite : '+T('Prompt'));pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 12
    ck(P('SeqState')==2 and T('Subtitle').startswith('Vous êtes à B1'),'interphone : '+T('Subtitle'));ck(T('Objective').startswith('Prendre la lampe'),'objectif : '+T('Objective'));ck(T('Prompt')=='','invite retiree')
    ck(str(leaf().get_collision_profile_name())=='NoCollision' and abs(leaf().relative_rotation.yaw)>60,'porte ouverte')
    gm.call_method('ToggleLamp',());ck(not P('HasLamp') and not P('LampOn'),'sans lampe, F sans effet')
    if os.environ.get('LAMPE','1')=='1':gm.call_method('TakeLamp',());yield 4;ck(P('HasLamp') and T('Subtitle')=='F · Allumer la lampe' and T('Objective')=='Rejoindre le poste','lampe prise : '+T('Subtitle'))
    q=z['Poste'].get_actor_location();pawn.set_actor_location(u.Vector(q.x,q.y,92),False,False);yield 10
    I=W('WBP_Intro');ck(P('SeqState')==3 and len(I)==1,'briefing au poste');gs.call_method('NotifyStateChanged',());yield 3;ck(len(W('WBP_Intro'))==1,'un seul briefing')
    ck(G.get_game_instance(world).get_editor_property('PrologueSeen'),'prologue memorise')
    I[0].call_method('OnGuided',());yield 8;print('LK apres briefing',P('SeqState'),P('ShiftStarted'),I[0].is_in_viewport(),W('WBP_Hud')[0].get_visibility());ck((P('SeqState'),P('ShiftStarted'))==(0,True) and not I[0].is_in_viewport() and vis(W('WBP_Hud')[0]),'nuit lancee, HUD visible')
def check():
    if time.monotonic()-start>85:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=G.get_game_mode(world);gs=G.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=25
    if st['wait']>0:st['wait']-=1;return
    try:st['wait']=next(st['gen'])
    except StopIteration:print('LK','FAIL' if st['bad'] else 'PASS','seq_pro',C,st['bad']);end()
def tick(dt):
    try:check()
    except Exception:print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True);handle=u.register_slate_post_tick_callback(tick)
