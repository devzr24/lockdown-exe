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
    gm=GS_.get_game_mode(w);SC=u.load_class(None,'/Game/Blueprints/BP_Survivor.BP_Survivor_C')
    S=GS_.get_all_actors_of_class(w,SC);G=lambda g:[a for a in S if a.get_editor_property('GroupId')==g]
    def see(pos,tgt,z=95):
        pawn.set_actor_location(u.Vector(pos[0],pos[1],92),False,False);c=pawn.get_component_by_class(u.CameraComponent).get_world_location()
        pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(c,u.Vector(tgt[0],tgt[1],z)))
    def shot(n):u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/civ_%s.png'%(os.environ['SHOTS'],n))
    def mid(L):
        p=[a.get_actor_location() for a in L];return sum(v.x for v in p)/len(p),sum(v.y for v in p)/len(p)
    see((3000,860),(3000,560));yield 60;shot('G1_attente');yield 6
    see((2060,1800),(1800,1810));yield 60;shot('G2_attente');yield 6
    gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 2
    gm.call_method('RestoreExit',());yield 60
    gm.call_method('RequestLocalSend',('G1',));gm.call_method('RequestLocalSend',('G2',))
    for i in range(3):
        yield 45;m=mid(G('G1'));see((m[0]-260,m[1]+120),m);yield 4;shot('G1_marche%d'%i);yield 4;print('LK G1',m)
    for i in range(2):
        m=mid(G('G2'));see((m[0]+130,m[1]-270),m);yield 4;shot('G2_marche%d'%i);yield 40;print('LK G2',m)
    for a in S:
        a.set_actor_hidden_in_game(False);a.call_method('ResetPose',())
    yield 5
    for a in G('G1'):a.get_component_by_class(u.SkeletalMeshComponent).play_animation(a.get_editor_property('DeathAnim'),False)
    see((3000,900),(3000,560),40)
    yield 40;shot('G1_chute0');yield 120;shot('G1_chute1');yield 6
    print('LK PASS civ_game')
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
