import unreal as u,time,traceback,csv,io,os
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('StartEnergy')]='0'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_p.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)
F=open(os.path.join(os.environ['TEMP'],'lockdown_s4','n_probe.txt'),'w',encoding='utf-8')
def print(*a):F.write(' '.join(str(x) for x in a)+'\n');F.flush()
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
for a in u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors():
    if a.get_actor_label() in ('Radio_G1','Radio_G2','Disjoncteur','BureauControle'):
        print('LK ACT',a.get_actor_label(),round(a.get_actor_location().x),round(a.get_actor_location().y),round(a.get_actor_location().z),'yaw',round(a.get_actor_rotation().yaw))
        for c in a.get_components_by_class(u.SceneComponent):
            extra=''
            if isinstance(c,u.TextRenderComponent):extra='text=%s size=%s col=%s'%(c.get_editor_property('text'),c.get_editor_property('world_size'),c.get_editor_property('text_render_color'))
            print('LK   ',c.get_name(),c.get_class().get_name(),'loc',round(c.relative_location.x),round(c.relative_location.y),round(c.relative_location.z),extra)
level.editor_request_begin_play();start=time.monotonic();st={}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def run(world,gm,gs):
    P=lambda n:gs.get_editor_property(n)
    gm.call_method('BeginShift',(True,));yield 5
    print('energy',P('Energy'))
    ok=gm.call_method('RequestDoorToggle',('b2 b3',0));yield 3;print('LK lever0',ok,repr(str(P('RadioMessage'))))
    gm.call_method('ApplyChoice',(2,));yield 3;print('LK relay0',repr(str(P('RadioMessage'))),P('RelayCount'))
    u.GameplayStatics.set_global_time_dilation(world,12)
    while P('Remaining')>120-46:yield 5
    u.GameplayStatics.set_global_time_dilation(world,1.0);yield 10
    gm.call_method('RequestMove',('G1','B4'));yield 4;print('LK order0',repr(str(P('RadioMessage'))))
    print('LK DONE')
def check():
    if time.monotonic()-start>200:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=20
    if st['wait']>0:st['wait']-=1;return
    try:st['wait']=next(st['gen'])
    except StopIteration:end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
h=u.register_slate_post_tick_callback(tick)
