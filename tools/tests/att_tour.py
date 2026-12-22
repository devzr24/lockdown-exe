# Jeu reel (-game) : attaque d'un infecte, voile rouge, noir, reprise ; approche (coeur et bords rouges si presents). REDUIT=1 : Effets reduits. Captures SHOTS/att_*.png
import unreal as u,time,os,traceback
start=time.monotonic();st={'wait':20};G=u.GameplayStatics;SX='_reduit' if os.environ.get('REDUIT') else ''
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'));SY=u.get_default_object(u.SystemLibrary)
def gworld():
    c=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()]
    return c[-1].get_world() if c else None
def run(w):
    pc=G.get_player_controller(w,0);pawn=pc.get_controlled_pawn();gs=G.get_game_state(w);gm=G.get_game_mode(w);P=gs.get_editor_property;now=lambda:G.get_time_seconds(w)
    for n in('ChaseSpeed','WanderSpeed'):SY.call_method('SetDoublePropertyByName',(gm,n,0.0))   # infectes tenus sur place : points de vue fixes ; la poursuite est dans mob_test.py et jouer.py
    for n in('Interphone','Poste'):gm.call_method('SequenceEvent',(n,))
    yield 5
    WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/WBP_Intro.WBP_Intro_C'),False))[0].call_method('OnGuided',());yield 30
    SY.call_method('SetBoolPropertyByName',(gs,'ReduceEffects',bool(SX)));gs.call_method('NotifyStateChanged',())
    def see(p,t):
        pawn.set_actor_location(u.Vector(p[0],p[1],92),False,True);c=pawn.get_component_by_class(u.CameraComponent).get_world_location();pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(c,u.Vector(*t)))
    def shot(n):u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/att_%s%s.png'%(os.environ['SHOTS'],n,SX));print('LK image',n,round(now()-T,2),'danger',P('DangerLevel'),'capture',P('Caught'))
    def until(t):
        while now()-T<t:yield 0
    T=now();see((820,505),(2200,1000,120));yield from until(1.5);shot('1_vu_de_B1');yield 6
    T=now();see((1400,600),(2200,1000,120));yield from until(1.5);shot('2_entree_B2');yield 6
    for i,x in enumerate((1920,2010,2080)):T=now();see((x,900),(2200,1000,140));yield from until(1.2);shot('3_approche_%d'%(i+1));yield 6
    T=now();see((2125,960),(2200,1000,150))
    while not P('Caught') and now()-T<2:yield 0
    T=now()
    for t,n in((.08,'4a'),(.35,'4b_rouge'),(.75,'4c'),(1.5,'5_noir'),(2.0,'6a_reprise'),(3.4,'6b_reprise')):yield from until(t);shot(n);yield 1
    print('LK','PASS' if P('CaughtCount')==1 and not P('Caught') else 'FAIL','att_tour',SX)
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
