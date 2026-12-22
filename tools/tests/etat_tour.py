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
    SY=u.get_default_object(u.SystemLibrary);D=lambda n,v:SY.call_method('SetDoublePropertyByName',(gs,n,v));I=lambda n,v:SY.call_method('SetIntPropertyByName',(gs,n,v))
    pawn.set_actor_location(u.Vector(600,600,92),False,False)
    print('LK clair',gs.get_editor_property('Remaining'))
    for n,(x,y),yaw,e,c in(('debut',(600,600),0,20.,0),('milieu',(3000,1500),90,65.,2),('plein',(1700,1700),180,100.,5),('vide',(2560,600),0,0.,3)):
        pawn.set_actor_location(u.Vector(x,y,92),False,False);pc.set_control_rotation(u.Rotator(pitch=0,yaw=yaw,roll=0));yield 40
        if n=='milieu':
            GS_.set_global_time_dilation(w,20);t0=time.monotonic()
            while time.monotonic()-t0<6:yield 1
            GS_.set_global_time_dilation(w,1);print('LK reste',gs.get_editor_property('Remaining'))
        D('Energy',e);I('ArrivedCount',c);gs.call_method('NotifyStateChanged',());yield 4
        u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/etat_%s.png'%(os.environ['SHOTS'],n));yield 6
    if os.environ.get('NUIT'):
        SY.call_method('SetBoolPropertyByName',(gs,'ExploActive',False));gs.call_method('NotifyStateChanged',());yield 6
        u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/etat_night1.png'%os.environ['SHOTS']);yield 6
    print('LK PASS etat_tour')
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
