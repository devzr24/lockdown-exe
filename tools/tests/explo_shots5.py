import unreal as u,time,traceback,os
# Captures de recette Exploration-5 : un jeu de vues par largeur (variable W = 1280 ou 920)
W=int(os.environ.get('SHOT_W','1280'));H=720 if W==1280 else 518
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
u.get_default_object(gmc).set_editor_property('BalanceRow','Night1_Explo')
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow','Night1')
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def cl(n):return u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
def run(world,gm,gs):
    P=gs.get_editor_property
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    def aim(pos,target):
        pawn.set_actor_location(u.Vector(*pos),False,False)
        cp=pawn.get_component_by_class(u.CameraComponent).get_world_location()
        u.GameplayStatics.get_player_controller(world,0).set_control_rotation(u.MathLibrary.find_look_at_rotation(cp,u.Vector(*target)))
    def shot(name):
        u.SystemLibrary.execute_console_command(world,'Shot ShowUI Name=x6_%d_%s'%(W,name));print('LK shot',name)
    gm.call_method('BeginShift',(False,));yield 60
    aim((1800,900,92),(1800,1060,100));yield 60;shot('01_B2_batterie_invite');yield 60
    aim((2000,700,110),(2060,1140,175));yield 40;shot('02_B2_panneaux');yield 60
    aim((2060,650,150),(2060,915,0));yield 40;shot('03_B2_fuite');yield 60
    aim((2730,1000,92),(2730,1130,100));yield 60;shot('04_B3_carte_pret');yield 60
    pawn.call_method('PointerPress',());yield 30
    u.GameplayStatics.set_global_time_dilation(world,10);t0=u.GameplayStatics.get_time_seconds(world)
    while P('ManualExitRemaining')>11 and u.GameplayStatics.get_time_seconds(world)-t0<40:yield 5
    u.GameplayStatics.set_global_time_dilation(world,1.0);yield 20;shot('05_B3_carte_maintien');yield 60
    pawn.call_method('PointerRelease',());yield 30;shot('06_B3_carte_interrompu');yield 60
    gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 5
    gm.call_method('RestoreExit',());yield 40;shot('07_B3_carte_ouvert');yield 60
    aim((3140,560,92),(3140,680,170));yield 60;shot('08_B3_G1_invite');yield 60
    pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 60;shot('09_G1_envoye_objectif');yield 60
    aim((2500,640,92),(3540,640,175));yield 40;shot('10_B3_mur_est');yield 60
    aim((3000,1300,92),(2890,2340,175));yield 40;shot('11_B4_mur_nord');yield 60
    aim((2450,1800,92),(2100,2250,120));yield 40;shot('12_B5_seuil_rayonnage');yield 60
    aim((1500,2000,92),(1262,2000,170));yield 40;shot('13_B5_panneau_danger');yield 60
    aim((1960,1950,150),(1960,2200,0));yield 40;shot('14_B5_fuite');yield 60
def check():
    if time.monotonic()-start>420:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=60
    if st['wait']>0:st['wait']-=1;return
    if st.get('busy'):return
    st['busy']=True
    try:st['wait']=next(st['gen'])
    except StopIteration:end()
    finally:st['busy']=False
st={}
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
