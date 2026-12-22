# Jeu reel (-game) : lampe torche eteinte puis allumee, en foret, en B1, en B2 devant l'infecte et en B3 ; refusee au bilan. Captures SHOTS/lampe_*.png
import unreal as u,time,os,traceback
start=time.monotonic();st={'wait':20,'bad':[]};G=u.GameplayStatics
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'));SY=u.get_default_object(u.SystemLibrary)
def ck(ok,w):
    print('LK ok  ' if ok else 'LK BAD',w)
    if not ok:st['bad'].append(w)
def gworld():
    c=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()];return c[-1].get_world() if c else None
def run(w):
    pc=G.get_player_controller(w,0);pawn=pc.get_controlled_pawn();gs=G.get_game_state(w);gm=G.get_game_mode(w);P=gs.get_editor_property;now=lambda:G.get_time_seconds(w);L=pawn.get_component_by_class(u.SpotLightComponent)
    for n in('ChaseSpeed','WanderSpeed'):SY.call_method('SetDoublePropertyByName',(gm,n,0.0))   # infectes tenus sur place : points de vue fixes ; la poursuite est dans mob_test.py et jouer.py
    if os.environ.get('LUM'):   # essai d'un autre reglage, sans rien enregistrer
        for k,v in(('intensity_units',u.LightUnits.UNITLESS),('use_inverse_squared_falloff',False),('light_falloff_exponent',float(os.environ.get('EXPO','2'))),('intensity',float(os.environ['LUM']))):L.set_editor_property(k,v,u.PropertyAccessChangeNotifyMode.NEVER)
    def wait(s):
        t=now()
        while now()-t<s:yield 0
    def shot(n):u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/lampe_%s%s.png'%(os.environ['SHOTS'],n,'_L'+os.environ['LUM'] if os.environ.get('LUM') else ''));yield 4
    def see(p,t):
        if p:pawn.set_actor_location(u.Vector(p[0],p[1],92),False,True)
        c=pawn.get_component_by_class(u.CameraComponent).get_world_location();pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(c,u.Vector(*t)))
    def pair(n):
        yield from wait(1.5);yield from shot(n+'_0');gm.call_method('ToggleLamp',());ck(P('LampOn') and L.is_visible(),n+' : allumee');yield from wait(1.5);yield from shot(n+'_1');gm.call_method('ToggleLamp',());ck(not P('LampOn') and not L.is_visible(),n+' : eteinte')
    yield from wait(1);gm.call_method('ToggleLamp',());ck(not P('LampOn'),'sans lampe : F sans effet');gm.call_method('TakeLamp',());yield from pair('foret')
    for n in('Interphone','Poste'):gm.call_method('SequenceEvent',(n,))
    yield 5
    WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/WBP_Intro.WBP_Intro_C'),False))[0].call_method('OnGuided',());yield 30
    for n,p,t in(('B1',(420,430),(1200,600,130)),('B2',(1900,860),(2200,1000,130)),('B3',(2560,600),(3300,1000,130))):see(p,t);yield from pair(n)
    E=P('Energy');gm.call_method('ToggleLamp',());yield from wait(1);ck(P('Energy')==E,'pas de cout en energie');pawn.set_actor_location(u.Vector(2140,960,92),False,True);yield from wait(.4)
    ck(P('Caught'),'capture lampe allumee');gm.call_method('ToggleLamp',());ck(P('LampOn'),'touche ignoree pendant la capture');yield from wait(2.5);ck(P('LampOn') and L.is_visible(),'lampe gardee a la reprise');yield from shot('reprise')
    gm.call_method('ToggleLamp',());gm.call_method('Dawn',());yield from wait(.5);gm.call_method('ToggleLamp',());ck(not P('LampOn'),'refusee au bilan')
    pc.call_method('OpenPause',());yield 5;Z=WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/WBP_Pause.WBP_Pause_C'),False))[0];Z.get_editor_property('CommandsLayer').set_visibility(u.SlateVisibility.VISIBLE);yield 5;yield from shot('commandes')
    print('LK','PASS' if not st['bad'] else 'FAIL','lampe',st['bad'])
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
