# Jeu reel (-game) : zombie de B2 vu de B1, de l entree, en pied et de pres, sans et avec lampe. Captures SHOTS/zom_*.png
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
    def shot(n):u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/zom_%s%s.png'%(os.environ['SHOTS'],n,SX));print('LK image',n,round(now()-T,2),'danger',P('DangerLevel'),'capture',P('Caught'))
    def until(t):
        while now()-T<t:yield 0
    T=now();gs.call_method('NotifyStateChanged',());yield from until(3)
    SY.call_method('SetDoublePropertyByName',(gm,'CatchDistance',1.0))
    for n,p,t in(('depuis_B1',(820,505),(2100,560,120)),('entree_B2',(1330,600),(2130,560,110)),('entier',(1880,330),(2050,170,95)),('visage',(1985,205),(2050,170,150))):
        T=now();see(p,t);yield from until(1.2);shot(n);yield 6
        gm.call_method('ToggleLamp',());yield from until(1.8);shot(n+'_lampe');yield 6;gm.call_method('ToggleLamp',())
    print('LK PASS zom_tour')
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
