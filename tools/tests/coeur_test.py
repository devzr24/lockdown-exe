# PIE : battements de coeur et bords rouges du HUD selon la distance a l'infecte du foyer. Lecture seule.
import unreal as u,time,math,traceback
G=u.GameplayStatics;level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem);SY=u.get_default_object(u.SystemLibrary)
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={'bad':[]}
def end():level.editor_request_end_play();u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def ck(ok,w):
    print('LK ok  ' if ok else 'LK BAD',w)
    if not ok:st['bad'].append(w)
def run(world,gm,gs):
    P=gs.get_editor_property;now=lambda:G.get_time_seconds(world);pawn=G.get_player_pawn(world,0);SY.call_method('SetDoublePropertyByName',(gm,'SpreadProbability',0.0))
    for k in('ChaseSpeed','WanderSpeed'):SY.call_method('SetDoublePropertyByName',(gm,k,0.0))   # infectes tenus sur place : la poursuite est dans mob_test.py
    H=WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_Hud.WBP_Hud_C'),False))[0];D=H.get_editor_property('DangerBords');on=lambda:D.get_visibility()!=u.SlateVisibility.COLLAPSED
    def at(d):pawn.set_actor_location(u.Vector(f.get_actor_location().x-d,f.get_actor_location().y,92),False,True)
    def beats(s):   # compte les battements : remontees d'opacite
        t=now();n=0;v=D.get_render_opacity();R=[]
        while now()-t<s:
            x=D.get_render_opacity();n+=x>v+.05;v=x;R.append(round(x,2));yield 0
        st['r']=(n,sorted(set(R)))
    f=next(a for a in G.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_Infecte.BP_Infecte_C')) if a.get_actor_label()=='Infecte_B2_Foyer')
    gm.call_method('BeginShift',(False,));yield 20;ck(not on(),'loin : bords caches');L=[]
    for d in(320,220,130):
        at(d);yield 40;yield from beats(4.2);L.append(st['r']);ck(on(),'a %d cm : danger %d, bords visibles, battements %s'%(d,P('DangerLevel'),st['r']))
    ck([P('DangerLevel')]==[3] and L[0][0] in(4,5) and L[1][0] in(5,6) and L[2][0] in(7,8,9),'plus vite de pres %s'%[x[0] for x in L]);ck(L[0][1][-1]<L[1][1][-1]<L[2][1][-1],'plus marque de pres %s'%[x[1] for x in L])
    at(1500);yield 30;t=now()
    while on() and now()-t<1.5:yield 0
    ck(not on() and P('DangerLevel')==0,'en s eloignant : tout s arrete')
    SY.call_method('SetBoolPropertyByName',(gs,'ReduceEffects',True));at(130);yield 40;yield from beats(2.5);ck(on() and st['r'][0]==0 and st['r'][1]==[.5],'Effets reduits : bords fixes %s'%(st['r'],))
    at(60);t=now()
    while not P('Caught') and now()-t<1:yield 0
    ck(P('Caught') and P('DangerLevel')==0,'capture : danger a zero');t=now()
    while now()-t<3:yield 0
    ck(not on() and not P('Caught'),'reprise : bords caches')
def tick(dt):
    try:
        if time.monotonic()-start>90:raise RuntimeError('timeout')
        w=ed.get_game_world()
        if not w:return
        gm,gs=G.get_game_mode(w),G.get_game_state(w)
        if not gs or not gs.get_editor_property('Ready'):return
        if 'g' not in st:st.update(g=run(w,gm,gs),n=30)
        if st['n']>0:st['n']-=1;return
        st['n']=next(st['g'])or 0;return
    except StopIteration:print('LK','PASS' if not st['bad'] else 'FAIL','coeur',st['bad'])
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    end()
u.EditorPythonScripting.set_keep_python_script_alive(True);h=u.register_slate_post_tick_callback(tick)
