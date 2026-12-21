import unreal as u,time,os
# Platines d'ordre G1/G2 : hauteur du texte et visee reelle depuis la camera du joueur
EXPECT_Z=float(os.environ.get('EXPECT_Z','170'))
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
    return [a for a in u.GameplayStatics.get_all_actors_of_class(world,u.Actor) if a.get_actor_label()==label][0]
def aim(world,pawn,pos,target):
    pawn.set_actor_location(u.Vector(*pos),False,False)
    cam=pawn.get_component_by_class(u.CameraComponent);cp=cam.get_world_location()
    rot=u.MathLibrary.find_look_at_rotation(cp,u.Vector(*target));pc=u.GameplayStatics.get_player_controller(world,0);pc.set_control_rotation(rot)
    return cp
def run(world,gm,gs):
    P=gs.get_editor_property
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    gm.call_method('BeginShift',(False,));yield 5
    for lab,stand,gid in (('Ordre_G1_B3',(3140,520,92),'G1'),('Ordre_G2_B5',(1830,1840,92),'G2')):
        a=find(world,lab);loc=a.get_actor_location()
        lbl=a.get_components_by_class(u.TextRenderComponent)[0].get_world_location()
        print('LK',lab,'actor z',loc.z,'texte z',round(lbl.z,1))
        assert abs(loc.z-EXPECT_Z)<0.5,loc.z
        cp=aim(world,pawn,stand,(loc.x,loc.y,lbl.z));yield 12
        print('LK',lab,'oeil z',round(cp.z,1),'ecart texte-oeil',round(lbl.z-cp.z,1),'zone',P('PlayerZoneId'))
        assert abs(lbl.z-cp.z)<=40,'texte trop loin de la hauteur du regard'
        pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 8
        print('LK',lab,'hint',repr(str(P('HintText'))),'prepared',P('Prepared'+gid))
        assert 'Redonnez' in str(P('HintText')) and not P('Prepared'+gid),gid  # sas eteint : refus du GameMode, pas de depart
    print('LK PASS test13')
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
        import traceback;print('LK FAIL',traceback.format_exc());end()
handle=u.register_slate_post_tick_callback(lambda dt:check())
u.EditorPythonScripting.set_keep_python_script_alive(True)
