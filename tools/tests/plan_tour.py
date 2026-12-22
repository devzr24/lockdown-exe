# Jeu réel (-game) : plan de l'aile dans le HUD. Captures SHOTS/plan_*.png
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
    gm=GS_.get_game_mode(w)
    def go(n,x,y,yaw,wait=40):
        pawn.set_actor_location(u.Vector(x,y,92),False,False);pc.set_control_rotation(u.Rotator(pitch=0,yaw=yaw,roll=0));yield wait
        print('LK',n,'zone',gs.get_editor_property('PlayerZoneId'),'cible',gs.get_editor_property('ObjectiveZoneId'))
        u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/plan_%s.png'%(os.environ['SHOTS'],n));yield 6
    yield from go('1_debut_B1',600,600,0)
    yield from go('2_B2',1700,600,0)
    yield from go('3_B3_cible',2560,600,0)
    gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 2;gm.call_method('RestoreExit',());yield 5
    yield from go('4_sas_ouvert_B6',600,1700,0)
    gm.call_method('RequestLocalSend',('G1',));yield 20
    yield from go('5_G1_sauve_B4',3000,1500,180)
    yield from go('6_G2_B5',1700,1700,0)
    gm.call_method('RequestLocalSend',('G2',));yield 60
    print('LK fin SeqState',gs.get_editor_property('SeqState'))
    u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/plan_7_epilogue.png'%os.environ['SHOTS']);yield 6
    print('LK PASS plan_tour')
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
