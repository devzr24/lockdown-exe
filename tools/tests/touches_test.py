# Jeu reel (-game, fenetre hors de l'ecran, a lancer par touches.ps1) : frappes envoyees a la fenetre du jeu. Avance, capture, reprise, avance encore ; lampe si presente. Captures SHOTS/tou_*.png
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
    vk=ord(n);U.PostMessageW(wt.HWND(hwnd()),0x100 if down else 0x101,vk,(U.MapVirtualKeyW(vk,0)<<16)|1|(0 if down else -0x40000000))
def gworld():
    k=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()];return k[-1].get_world() if k else None
def run(w):
    pc=G.get_player_controller(w,0);pawn=pc.get_controlled_pawn();gs=G.get_game_state(w);gm=G.get_game_mode(w);P=gs.get_editor_property;now=lambda:G.get_time_seconds(w);pos=lambda:pawn.get_actor_location()
    def wait(s):
        t=now()
        while now()-t<s:yield 0
    def moved(a):b=pos();return math.hypot(a.x-b.x,a.y-b.y)
    def shot(n):u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/tou_%s.png'%(os.environ['SHOTS'],n))
    ck(hwnd() is not None,'fenetre du jeu trouvee')
    gm.call_method('TakeLamp',())   # lampe a ramasser depuis le 2026-12-22
    for n in('Interphone','Poste'):gm.call_method('SequenceEvent',(n,))
    yield 5
    WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/WBP_Intro.WBP_Intro_C'),False))[0].call_method('OnGuided',());yield 30
    pawn.set_actor_location(u.Vector(420,430,92),False,True);pc.set_control_rotation(u.Rotator(yaw=12));yield from wait(.3)
    a=pos();key('Z',1);yield from wait(.6);ck(moved(a)>60,'touche Z : avance de %d cm'%moved(a))
    try:
        P('LampOn');lamp=True
    except Exception:lamp=False;print('LK sans lampe')
    if lamp:
        key('Z',0);v=P('LampOn');yield from shot_(shot,wait,'lampe_eteinte');key('F',1);yield 3;key('F',0);yield from wait(.3);ck(P('LampOn')!=v,'touche F : lampe %s'%P('LampOn'));yield from shot_(shot,wait,'lampe_allumee');key('F',1);yield 3;key('F',0);yield from wait(.3);ck(P('LampOn')==v,'touche F encore : lampe %s'%P('LampOn'));key('Z',1)
    pawn.set_actor_location(u.Vector(2120,960,92),False,True);t=now()
    while not P('Caught') and now()-t<1:yield 0
    ck(P('Caught'),'capture, touche Z tenue');yield from wait(.4);a=pos();yield from wait(.5);ck(moved(a)<3,'immobile pendant le fondu (%d cm)'%moved(a))
    while P('Caught') and now()-t<5:yield 0
    a=pos();yield from wait(.7);key('Z',0);print('LK touche tenue apres la reprise : %d cm'%moved(a));yield from wait(.4)
    a=pos();key('Z',1);yield from wait(.6);key('Z',0);ck(moved(a)>60,'touche Z apres la reprise : avance de %d cm'%moved(a))
    print('LK','PASS' if not st['bad'] else 'FAIL','touches',st['bad'])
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
