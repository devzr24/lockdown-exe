import unreal as u,time,os
# Batteries posees sur leurs supports : visee reelle depuis la camera, gain exact, objet retire
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
u.get_default_object(gmc).set_editor_property('BalanceRow','Night1_Explo')
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={}
def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow','Night1')
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def cl(n):
    return u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
def find(world,label):
    r=[a for a in u.GameplayStatics.get_all_actors_of_class(world,u.Actor) if a.get_actor_label()==label]
    return r[0] if r else None
def aim(world,pawn,pos,target):
    pawn.set_actor_location(u.Vector(*pos),False,False)
    cp=pawn.get_component_by_class(u.CameraComponent).get_world_location()
    u.GameplayStatics.get_player_controller(world,0).set_control_rotation(u.MathLibrary.find_look_at_rotation(cp,u.Vector(*target)))
def run(world,gm,gs):
    P=gs.get_editor_property
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    gm.call_method('BeginShift',(False,));yield 5
    e=P('Energy');assert e==20.0,e
    for lab,stand,gain,top in (('Batterie_B2',(1800,950,92),25.0,85),('Batterie_B5',(1640,2130,92),25.0,85),('Batterie_B4',(3317,1960,92),15.0,91)):
        a=find(world,lab);loc=a.get_actor_location()
        assert abs(loc.z-top)<0.5,(lab,loc.z)
        o,ext=a.get_actor_bounds(False)
        print('LK',lab,'pos',round(loc.x),round(loc.y),round(loc.z),'hauteur visuelle max',round(o.z+ext.z-loc.z,1),'echelle',a.get_actor_scale3d().x)
        aim(world,pawn,stand,(loc.x,loc.y,loc.z+12));yield 12
        pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 8
        n=P('Energy');print('LK',lab,'energie',e,'->',n,'hint',repr(str(P('HintText'))))
        assert abs((n-e)-gain)<0.01,(lab,n-e)
        yield 6;assert find(world,lab) is None,'objet toujours la : '+lab
        e=n
    print('LK PASS test15')
def check():
    if time.monotonic()-start>200:
        print('LK FAIL timeout');end();return
    world=ed.get_game_world()
    if not world:
        return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):
        return
    if 'gen' not in st:
        st['gen']=run(world,gm,gs);st['wait']=30
    if st['wait']>0:
        st['wait']-=1;return
    try:
        st['wait']=next(st['gen'])
    except StopIteration:
        end()
    except Exception:
        import traceback;print('LK FAIL',traceback.format_exc().replace(chr(10),' | '));end()
handle=u.register_slate_post_tick_callback(lambda dt:check())
u.EditorPythonScripting.set_keep_python_script_alive(True)
