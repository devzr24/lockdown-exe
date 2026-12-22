# Jeu réel (-game) : HUD dans les six zones, deux orientations chacune. Captures SHOTS/hud_*.png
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
    for n,x,y,yaws in (('B1',600,600,(0,180)),('B2',1700,600,(0,-90)),('B3',2560,600,(0,)),('B3s',2900,800,(75,120)),('B3p',2716,960,(90,)),('B4',3000,1500,(90,180)),('B5',1700,1700,(0,180)),('B6',600,1700,(0,180))):
        pawn.set_actor_location(u.Vector(x,y,92),False,False)
        for i,a in enumerate(yaws):
            pc.set_control_rotation(u.Rotator(pitch=0,yaw=a,roll=0));yield 45
            u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/hud_%s_%d.png'%(os.environ['SHOTS'],n,i));yield 6
        print('LK',n,'zone',gs.get_editor_property('PlayerZoneId'))
    print('LK PASS hud_tour')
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
