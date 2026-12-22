# Jeu reel (-game) : vues rapprochees des textes du decor. Captures SHOTS/tx_*.png
import unreal as u,time,os,traceback
start=time.monotonic();st={'wait':20};GS_=u.GameplayStatics
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
V=[('aide',(880,330),(880,75,240)),('leviers',(960,310),(1124,310,60)),('levier_loin',(850,310),(1124,310,90)),('radios',(340,800),(200,800,170)),('choix',(850,810),(1100,810,150)),('choix_loin',(500,810),(1100,810,150)),('b6_face',(1560,2040),(1285,2040,200)),('b6_dos',(1000,2040),(1285,2040,200)),('g1',(2960,690),(3126,680,150)),('g1_loin',(2700,690),(3126,680,150)),('g2',(1960,1890),(1841,1972,150)),('g2_loin',(2150,1770),(1841,1972,150)),('compteur',(3250,1700),(3476,1700,150)),('bat_b2',(1600,1060),(1782,1060,130)),('bat_b5',(1450,2240),(1622,2240,130)),('bat_b4',(3300,2070),(3487,2070,130))]
F=os.environ.get('SEUL','');V=[v for v in V if not F or v[0].split('_')[0] in F.split(',')]
def gworld():
    c=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()]
    return c[-1].get_world() if c else None
def run(w):
    pc=GS_.get_player_controller(w,0);pawn=pc.get_controlled_pawn();gm=GS_.get_game_mode(w)
    for n in('Interphone','Poste'):gm.call_method('SequenceEvent',(n,))
    yield 5
    WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/WBP_Intro.WBP_Intro_C'),False))[0].call_method('OnGuided',());yield 30
    if not F:
        for a in GS_.get_all_actors_of_class(w,u.Actor):
            for c in a.get_components_by_class(u.TextRenderComponent):
                if a.get_class().get_name().startswith('BP_'):print('LK txt',a.get_class().get_name(),a.get_name()[-12:],c.get_name(),str(c.get_editor_property('text')).replace('\n','/'),c.get_editor_property('text_render_color').to_tuple())
    if os.environ.get('CHOIX'):
        gs=GS_.get_game_state(w);SY=u.get_default_object(u.SystemLibrary);SY.call_method('SetBoolPropertyByName',(gs,'ChoiceOpen',True));SY.call_method('SetBoolPropertyByName',(gs,'ExitPowered',True));gs.call_method('NotifyStateChanged',());yield 5
    for n,p,t in V:
        pawn.set_actor_location(u.Vector(p[0],p[1],92),False,False);yield 3
        cam=pawn.get_component_by_class(u.CameraComponent).get_world_location()
        pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(cam,u.Vector(*t)));yield 40
        u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/tx_%s.png'%(os.environ['SHOTS'],n));yield 6
    print('LK PASS plaques_tour')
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
