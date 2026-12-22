# Jeu reel (-game, fenetre hors de l'ecran, a lancer par touches.ps1 -Script course_touches.py) : course avec de vraies frappes (Z, Maj, F) envoyees a la fenetre du jeu : vitesse, essoufflement, pause, capture. Captures SHOTS/course_*.png
import unreal as u,time,os,traceback,math,ctypes as c
from ctypes import wintypes as wt
start=time.monotonic();st={'wait':30,'bad':[]};G=u.GameplayStatics;U=c.windll.user32;U.PostMessageW.argtypes=(wt.HWND,wt.UINT,wt.WPARAM,wt.LPARAM)
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'));SY=u.get_default_object(u.SystemLibrary)
def ck(ok,w):
    print('LK ok  ' if ok else 'LK BAD',w)
    if not ok:st['bad'].append(w)
def hwnd():
    R=[];pid=os.getpid()
    @c.WINFUNCTYPE(wt.BOOL,wt.HWND,wt.LPARAM)
    def f(h,_):
        p=wt.DWORD();U.GetWindowThreadProcessId(h,c.byref(p));r=wt.RECT();U.GetWindowRect(h,c.byref(r));b=c.create_unicode_buffer(64);U.GetClassNameW(h,b,64)
        if p.value==pid and b.value=='UnrealWindow' and r.right-r.left>600:R.append(h)
        return True
    U.EnumWindows(f,0);return R[0] if R else None
def key(n,down):   # message clavier Windows envoye a la fenetre de ce jeu seulement
    vk=n if isinstance(n,int) else ord(n)
    if vk==SHIFT:   # le moteur relache Maj si l'etat clavier de son fil la dit levee : on l'ecrit pour ce fil seulement, le clavier du PC n'est pas touche
        K=(c.c_ubyte*256)();U.GetKeyboardState(K);K[0x10]=K[0xA0]=0x80 if down else 0;U.SetKeyboardState(K)
    U.PostMessageW(wt.HWND(hwnd()),0x100 if down else 0x101,vk,(U.MapVirtualKeyW(vk,0)<<16)|1|(0 if down else -0x40000000))
SHIFT=0x10
def gworld():
    k=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()];return k[-1].get_world() if k else None
def run(w):
    pc=G.get_player_controller(w,0);pawn=pc.get_controlled_pawn();gs=G.get_game_state(w);gm=G.get_game_mode(w);P=gs.get_editor_property;now=lambda:G.get_time_seconds(w);pos=lambda:pawn.get_actor_location()
    def wait(s):
        t=now()
        while now()-t<s:yield 0
    def moved(a):b=pos();return math.hypot(a.x-b.x,a.y-b.y)
    def shot(n):u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/%s.png'%(os.environ['SHOTS'],n))
    ck(hwnd() is not None,'fenetre du jeu trouvee')
    gm.call_method('TakeLamp',())   # lampe a ramasser depuis le 2026-12-22
    for n in('Interphone','Poste'):gm.call_method('SequenceEvent',(n,))
    yield 5
    WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/WBP_Intro.WBP_Intro_C'),False))[0].call_method('OnGuided',());yield 30
    v=lambda:math.hypot(pawn.get_velocity().x,pawn.get_velocity().y);SY.call_method('SetDoublePropertyByName',(gm,'SpreadProbability',0.0))
    for k in('ChaseSpeed','WanderSpeed'):SY.call_method('SetDoublePropertyByName',(gm,k,0.0))
    def place(x=420,y=600):pawn.set_actor_location(u.Vector(x,y,92),False,True);pc.set_control_rotation(u.Rotator(yaw=0))
    place();yield from wait(.3);key('Z',1);yield from wait(.7);ck(390<v()<410,'Z seul : %d cm/s'%v());key(SHIFT,1);yield from wait(.8);ck(P('Running') and v()>580,'Z puis Maj : %d cm/s'%v());yield from shot_(shot,wait,'course_jauge');a=pos();yield from wait(.3)
    key(SHIFT,0);yield from wait(.6);ck(not P('Running') and 390<v()<410,'Maj relachee, Z tenue : %d cm/s'%v());key('Z',0);yield from wait(.3)
    place();key(SHIFT,1);yield from wait(.5);ck(not P('Running'),'Maj seule, sans avancer : pas de course');key('Z',1);yield from wait(.7);ck(P('Running'),'Maj puis Z : course')
    lamp=P('LampOn');key('F',1);yield 3;key('F',0);yield from wait(.3);ck(P('LampOn')!=lamp,'touche F pendant la course')
    place();t=now()
    while not P('Winded') and now()-t<8:
        if pos().x>2200:place()
        yield 0
    ck(P('Winded'),'essouffle, touches tenues');yield from wait(.4);ck(v()<410,'essouffle : %d cm/s'%v());yield from shot_(shot,wait,'course_essouffle');key('Z',0);yield from wait(4)
    place();key('Z',1);yield from wait(.5);ck(P('Running'),'course revenue');pc.call_method('OpenPause',());t=time.monotonic()
    while time.monotonic()-t<.6:yield 0
    ck(G.is_game_paused(w),'pause ouverte');Z=WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/WBP_Pause.WBP_Pause_C'),False))[0];Z.get_editor_property('CommandsLayer').set_visibility(u.SlateVisibility.VISIBLE);yield 6;shot('course_commandes');yield 8;Z.get_editor_property('CommandsLayer').set_visibility(u.SlateVisibility.COLLAPSED)
    key(SHIFT,0);key('Z',0);yield 5;Z.call_method('OnResume',());yield 5;ck(not G.is_game_paused(w),'pause fermee');yield from wait(.5);ck(v()<5,'touches relachees en pause : arret (%d cm/s)'%v());key('Z',1);yield from wait(.7);ck(not P('Running') and 380<v()<410,'puis Z seul : marche, %d cm/s'%v());key('Z',0)
    place(1900,1000);key(SHIFT,1);key('Z',1);t=now()
    while not P('Caught') and now()-t<2:yield 0
    ck(P('Caught'),'capture en courant');yield from wait(.3);key(SHIFT,0);yield from wait(2.4);place();yield from wait(.7);ck(not P('Running') and not P('Caught') and v()<410,'Maj relachee pendant le fondu : pas de course bloquee (%d cm/s)'%v());key('Z',0)
    print('LK','PASS' if not st['bad'] else 'FAIL','course au clavier',st['bad'])
def shot_(shot,wait,n):shot(n);yield from wait(.3)
def tick(dt):
    try:
        w=gworld()
        if time.monotonic()-start>70:raise RuntimeError('timeout')
        if not w or not G.get_game_state(w) or not G.get_game_state(w).get_editor_property('Ready'):return
        if 'g' not in st:st['g']=run(w)
        if st['wait']>0:st['wait']-=1;return
        st['wait']=next(st['g'])or 0;return
    except StopIteration:pass
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    u.unregister_slate_post_tick_callback(h);u.SystemLibrary.quit_game(gworld(),None,u.QuitPreference.QUIT,False)
h=u.register_slate_post_tick_callback(tick)
