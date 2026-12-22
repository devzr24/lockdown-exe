# PIE : chaque etiquette dynamique tient sur sa tole, dans tous les etats ; toles sans collision ; ancien texte B6 masque. Lecture seule.
import unreal as u,time,os,traceback
G=u.GameplayStatics;level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={'bad':[]}
SY=u.get_default_object(u.SystemLibrary);CL='BP_RescuePoint BP_ExitCounter BP_RadioHandset BP_ChoiceSwitch BP_Pickup BP_DoorLever'.split()
def end():level.editor_request_end_play();u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def ck(ok,w):
    if not ok:st['bad'].append(w);print('LK BAD',w)
def run(world,gm,gs):
    P=gs.get_editor_property;seen={}
    def scan(tag):
        for n in CL:
            for a in G.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))):
                C={c.get_name():c for c in a.get_components_by_class(u.StaticMeshComponent)};l=next(c for c in a.get_components_by_class(u.TextRenderComponent) if c.get_name()=='Label')
                t=C['Tole'];w=t.get_editor_property('relative_scale3d');z=l.get_text_local_size();s=str(l.get_editor_property('text')).replace('\n','/')
                if s not in seen:
                    seen[s]=1;print('LK',tag,n,round(z.y),'/',round(w.y*100),round(z.z),'/',round(w.z*100),s)
                ck(z.y<=w.y*100-6 and z.z<=w.z*100-1,'%s deborde : %s'%(n,s));ck(str(t.get_collision_profile_name())=='NoCollision','collision '+n)
    levers=G.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_DoorLever.BP_DoorLever_C'))
    gm.call_method('BeginShift',(False,));yield 5;scan('debut')
    for a in levers[:2]:a.call_method('Interact',())
    yield 5;scan('verrou')
    SY.call_method('SetDoublePropertyByName',(gs,'Energy',0.0));yield 1
    for a in levers:a.call_method('Interact',())
    yield 2;scan('refus')
    pawn=G.get_player_pawn(world,0)
    for a in levers:
        q=a.get_actor_location()+a.get_actor_forward_vector()*90;pawn.set_actor_location(u.Vector(q.x,q.y,92),False,False);yield 6
        SY.call_method('SetDoublePropertyByName',(gs,'Energy',0.0));a.call_method('Interact',());yield 1;scan('refus energie')
    SY.call_method('SetBoolPropertyByName',(gs,'ExitPowered',True));gs.call_method('NotifyStateChanged',());yield 3;scan('sas')
    SY.call_method('SetBoolPropertyByName',(gs,'ChoiceOpen',True));gs.call_method('NotifyStateChanged',());yield 3;scan('choix')
    SY.call_method('SetBoolPropertyByName',(gs,'ChoiceOpen',False));SY.call_method('SetIntPropertyByName',(gs,'Phase',2));SY.call_method('SetBytePropertyByName',(gs,'Phase',2));gs.call_method('NotifyStateChanged',());yield 3;scan('phase2')
    r=[a for a in G.get_all_actors_of_class(world,u.TextRenderActor) if str(a.text_render.get_editor_property('text'))=='SALLE SERVEURS · B6' and a.text_render.is_visible()]
    ck(len(r)==1,'une seule enseigne B6 visible : %d'%len(r))
def tick(dt):
    try:
        if time.monotonic()-start>80:raise RuntimeError('timeout')
        w=ed.get_game_world()
        if not w:return
        gm=G.get_game_mode(w);gs=G.get_game_state(w)
        if not gm or not gs or not gs.get_editor_property('Ready'):return
        if 'g' not in st:st['g']=run(w,gm,gs);st['n']=10
        if st['n']>0:st['n']-=1;return
        st['n']=next(st['g'])
    except StopIteration:print('LK','FAIL' if st['bad'] else 'PASS','plaques',st['bad']);end()
    except Exception:print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True);h=u.register_slate_post_tick_callback(tick)
