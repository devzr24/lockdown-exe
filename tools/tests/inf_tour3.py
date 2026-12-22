# Jeu réel (-game) : infectes, foyer de B2, vu de B1, du poste et de pres. Captures SHOTS/inf_*.png
import unreal as u,time,os,traceback
start=time.monotonic();st={'wait':20};GS_=u.GameplayStatics
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
def gworld():
    c=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()]
    return c[-1].get_world() if c else None
def run(w):
    pc=GS_.get_player_controller(w,0);pawn=pc.get_controlled_pawn();gs=GS_.get_game_state(w)
    for n in('Interphone','Poste'):GS_.get_game_mode(w).call_method('SequenceEvent',(n,))
    yield 5
    WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/WBP_Intro.WBP_Intro_C'),False))[0].call_method('OnGuided',());yield 30
    SY=u.get_default_object(u.SystemLibrary);cmd=lambda c:u.SystemLibrary.execute_console_command(w,c);cmd('t.MaxFPS 0');cmd('r.VSync 0')
    I=GS_.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/BP_Infecte.BP_Infecte_C'))
    def see(p,t):
        pawn.set_actor_location(u.Vector(p[0],p[1],92),False,False);c=pawn.get_component_by_class(u.CameraComponent).get_world_location();pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(c,u.Vector(*t)))
    def inf(k,x):SY.call_method('SetIntPropertyByName',(gs,'B%dInfection'%k,x));gs.call_method('NotifyStateChanged',())
    def shot(n):cmd('shot showui filename=%s/inf_%s.png'%(os.environ['SHOTS'],n))
    print('LK porte B1-B2 : infections',[gs.get_editor_property('B%dInfection'%k) for k in range(1,7)])
    t0=time.monotonic()
    while time.monotonic()-t0<5:yield 0
    see((820,505),(2180,800,120));yield 60;shot('B2_vu_de_B1');yield 6
    see((420,430),(1200,600,130));yield 45;shot('B2_du_poste');yield 6
    see((1980,740),(2180,800,125));yield 45;shot('B2_de_pres');yield 6
    see((2110,775),(2180,800,152));yield 45;shot('B2_visage');yield 6
    print('LK PASS inf_tour')
def tick(dt):
    try:
        w=gworld()
        if time.monotonic()-start>75:raise RuntimeError('timeout')
        if not w or not GS_.get_game_state(w) or not GS_.get_game_state(w).get_editor_property('Ready'):return
        if 'g' not in st:st['g']=run(w)
        if st['wait']>0:st['wait']-=1;return
        st['wait']=next(st['g'])
        return
    except StopIteration:pass
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    u.unregister_slate_post_tick_callback(h);u.SystemLibrary.quit_game(gworld(),None,u.QuitPreference.QUIT,False)
h=u.register_slate_post_tick_callback(tick)
