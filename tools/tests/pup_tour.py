# Jeu reel (-game) : vues rapprochees des textes du decor. Captures SHOTS/tx_*.png
import unreal as u,time,os,traceback
start=time.monotonic();st={'wait':20};GS_=u.GameplayStatics
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
V=[('face',(860,810),(1100,810,115)),('serveur',(960,700),(1100,700,115)),('b6',(960,920),(1100,920,115)),('biais',(900,1010),(1100,850,100)),('porte',(700,600),(1200,640,130)),('poste',(330,800),(1100,800,130)),('de_b2',(1420,640),(1100,730,110))]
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
        u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/pup_%s.png'%(os.environ['SHOTS'],n));yield 6
    print('LK PASS pup_tour')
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
