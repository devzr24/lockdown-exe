# Jeu reel (-game) : infectes en marche et en poursuite, vus de cote et de face, quatre images par foulee. Captures SHOTS/mob_*.png
import unreal as u,time,os,traceback
start=time.monotonic();st={'wait':20};G=u.GameplayStatics;SX='_reduit' if os.environ.get('REDUIT') else ''
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'));SY=u.get_default_object(u.SystemLibrary)
def gworld():
    c=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()]
    return c[-1].get_world() if c else None
def run(w):
    pc=G.get_player_controller(w,0);pawn=pc.get_controlled_pawn();gs=G.get_game_state(w);gm=G.get_game_mode(w);P=gs.get_editor_property;now=lambda:G.get_time_seconds(w)
    gm.call_method('TakeLamp',())
    for n in('Interphone','Poste'):gm.call_method('SequenceEvent',(n,))
    yield 5
    WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/WBP_Intro.WBP_Intro_C'),False))[0].call_method('OnGuided',());yield 30
    SY.call_method('SetBoolPropertyByName',(gs,'ReduceEffects',bool(SX)));gs.call_method('NotifyStateChanged',())
    def see(p,t):
        pawn.set_actor_location(u.Vector(p[0],p[1],92),False,True);c=pawn.get_component_by_class(u.CameraComponent).get_world_location();pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(c,u.Vector(*t)))
    def shot(n):u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/mob_%s%s.png'%(os.environ['SHOTS'],n,SX));print('LK image',n,round(now()-T,2),'danger',P('DangerLevel'),'capture',P('Caught'))
    def until(t):
        while now()-T<t:yield 0
    T=now();gs.call_method('NotifyStateChanged',());yield from until(3)
    DB=lambda n,v:SY.call_method('SetDoublePropertyByName',(gm,n,v));DB('CatchDistance',1.0);DB('SpreadProbability',0.0)
    I={a.get_actor_label():a for a in G.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/BP_Infecte.BP_Infecte_C'))};gm.call_method('ToggleLamp',())
    def suivre(a,dx,dy,t):   # camera a cote de l'infecte, qui l'ignore ou le poursuit
        t0=now();k=0
        while now()-t0<t:
            p=a.get_actor_location();f=a.get_actor_forward_vector();r=a.get_actor_right_vector();see((p.x+f.x*dx+r.x*dy,p.y+f.y*dx+r.y*dy),(p.x,p.y,95));yield 0
    def rafale(n,a,dx,dy,k=4):
        for q in range(k):yield from suivre(a,dx,dy,.38);v=a.get_editor_property('Vit');shot('%s_%d'%(n,q));print('LK',n,q,'vitesse',round(v),'poursuit',a.get_editor_property('Chasse'))
    for n in('Infecte_B2_Foyer','Infecte_B2_Zombie'):
        a=I[n];DB('SpotDistance',1.0);DB('SpotLampDistance',1.0);t0=now()
        while (a.get_editor_property('Vit')<60 or abs(a.get_actor_location().x-1800)>560) and now()-t0<12:yield 0
        yield from rafale(n[8:]+'_marche',a,60,260);DB('SpotLampDistance',2000.0);DB('LoseDistance',3000.0);p=a.get_actor_location();see((1400,p.y),(p.x,p.y,100));yield from until(now()-T+.9)
        for q in range(3):pq=a.get_actor_location();c=pawn.get_actor_location();see((c.x,c.y),(pq.x,pq.y,110));shot(n[8:]+'_poursuite_%d'%q);yield from until(now()-T+.35)
        DB('SpotLampDistance',1.0);DB('LoseDistance',1.0);yield from until(now()-T+.5)
    print('LK PASS mob_tour')
def tick(dt):
    try:
        w=gworld()
        if time.monotonic()-start>75:raise RuntimeError('timeout')
        if not w or not G.get_game_state(w) or not G.get_game_state(w).get_editor_property('Ready'):return
        if 'g' not in st:st['g']=run(w)
        if st['wait']>0:st['wait']-=1;return
        st['wait']=next(st['g'])or 0;return
    except StopIteration:pass
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    u.unregister_slate_post_tick_callback(h);u.SystemLibrary.quit_game(gworld(),None,u.QuitPreference.QUIT,False)
h=u.register_slate_post_tick_callback(tick)
