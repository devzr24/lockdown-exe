# Jeu reel (-game, rendu hors ecran) : captures du prologue avec interface. SHOTS/pro_*.png
import unreal as u,time,os,traceback
start=time.monotonic();st={'wait':20};G=u.GameplayStatics
def gworld():
    c=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()]
    return c[-1].get_world() if c else None
def run(w):
    pc=G.get_player_controller(w,0);pawn=pc.get_controlled_pawn();gm=G.get_game_mode(w);gs=G.get_game_state(w)
    def vue(n,x,y,yaw,p=0,wait=80):
        if x is not None:pawn.set_actor_location(u.Vector(x,y,92),False,False)
        pc.set_control_rotation(u.Rotator(pitch=p,yaw=yaw,roll=0));t=time.monotonic()
        k=0
        while time.monotonic()-t<wait/20:k+=1;yield 0
        print('LK images/s',n,round(k/(time.monotonic()-t)))
        u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/pro_%s.png'%(os.environ['SHOTS'],n));yield 6;print('LK shot',n)
    yield from vue('1_depart',None,None,90,0,300);yield from vue('2_plaque',2700,-9330,112,0);yield from vue('3_sentier',1690,-7300,95,0);yield from vue('4_enceinte',2600,-3180,172,0)
    yield from vue('5_radio',850,-3020,110,0,40);yield from vue('6_cour',420,-2160,98,1);yield from vue('7_interphone',345,-1470,72,-4)
    gm.call_method('SequenceEvent',('Interphone',));yield from vue('8_porte_ouverte',290,-1580,90,0);yield from vue('9_couloir',285,-1200,92,0);yield from vue('10_couloir_poste',200,-440,88,0)
    yield from vue('11_briefing',205,420,75,0);print('LK SeqState',gs.get_editor_property('SeqState'));print('LK PASS pro_game')
def tick(dt):
    try:
        w=gworld()
        if time.monotonic()-start>95:raise RuntimeError('timeout')
        if not w or not G.get_game_state(w) or not G.get_game_state(w).get_editor_property('Ready'):return
        if 'g' not in st:st['g']=run(w)
        if st['wait']>0:st['wait']-=1;return
        st['wait']=next(st['g']);return
    except StopIteration:pass
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    u.unregister_slate_post_tick_callback(h);u.SystemLibrary.quit_game(gworld(),None,u.QuitPreference.QUIT,False)
h=u.register_slate_post_tick_callback(tick)
