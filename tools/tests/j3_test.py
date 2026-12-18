import unreal as u,time,traceback,os,csv,io
S=os.environ.get('S','obj')
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]='0' if S=='obj' else '1'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_j3.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic()
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def cl(n):return u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
def byl(world,c,label):
    return [a for a in u.GameplayStatics.get_all_actors_of_class(world,cl(c)) if a.get_actor_label()==label][0]
def aim(world,pawn,pos,target):
    pawn.set_actor_location(u.Vector(*pos),False,False)
    cam=pawn.get_component_by_class(u.CameraComponent);cp=cam.get_world_location()
    rot=u.MathLibrary.find_look_at_rotation(cp,u.Vector(*target));pc=u.GameplayStatics.get_player_controller(world,0);pc.set_control_rotation(rot)
def run(world,gm,gs):
    P=gs.get_editor_property
    pawn=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_FPPawn'))[0]
    cams=lambda:[P('CameraB%d'%i) for i in range(1,7)]
    if S=='obj':
        br=byl(world,'BP_Breaker','Disjoncteur');g1=byl(world,'BP_RadioHandset','Radio_G1');g2=byl(world,'BP_RadioHandset','Radio_G2')
        print('LK init cams',cams(),'label',br.get_component_by_class(u.TextRenderComponent).get_editor_property('text'))
        assert cams()==[False]*6
        gm.call_method('BeginShift',(False,));yield 5
        br.call_method('Interact',());yield 3
        print('LK cams after direct Interact',cams(),'energy',P('Energy'));assert cams()==[True]*6
        br.call_method('Interact',());yield 3;assert cams()==[False]*6;print('LK direct toggle PASS')
        # visee par le pawn : appui E / clic
        aim(world,pawn,(222,330,92),(62,330,150));yield 3
        pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 3
        print('LK cams after pawn press',cams());assert cams()==[True]*6
        print('LK label',br.get_component_by_class(u.TextRenderComponent).get_editor_property('text'))
        pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 3;assert cams()==[False]*6
        print('LK pawn->breaker PASS')
        # radio : avant le depart, ordre refuse
        print('LK G1 status before',P('Group').get_editor_property('Status'),'text',g1.get_component_by_class(u.TextRenderComponent).get_editor_property('text'))
        u.GameplayStatics.set_global_time_dilation(world,6)
        while P('Remaining')>108:yield 10
        u.GameplayStatics.set_global_time_dilation(world,1.0)
        aim(world,pawn,(265,870,92),(155,870,120));yield 3
        e0=P('Energy');pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 10
        st1=P('Group').get_editor_property('Status').value;print('LK G1 status after press',st1,'energy',e0,'->',P('Energy'),'text',g1.get_component_by_class(u.TextRenderComponent).get_editor_property('text'));assert st1==1
        aim(world,pawn,(267,728,92),(157,728,120));yield 3
        pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 10
        st2=P('SecondGroup').get_editor_property('Status').value;print('LK G2 status after press',st2,'text',g2.get_component_by_class(u.TextRenderComponent).get_editor_property('text'));assert st2==1
        print('LK PASS obj')
    else:
        lz=u.GameplayStatics.get_all_actors_of_class(world,cl('BP_ZoneLight'));assert len(lz)==6
        def snap():return {a.get_editor_property('ZoneId'):(int(P('%sInfection'%a.get_editor_property('ZoneId'))),a.get_component_by_class(u.PointLightComponent).get_editor_property('light_color'),a.get_editor_property('Pulsing')) for a in lz}
        def show(tag):
            for k,(i,c,p) in sorted(snap().items()):print('LK',tag,k,'inf',i,'rgb',c.r,c.g,c.b,'pulsing',p)
        show('t0');gm.call_method('BeginShift',(False,));u.GameplayStatics.set_global_time_dilation(world,18)
        t=0
        while not P('Finished') and t<400:
            yield 10;t+=1
            if max(v[0] for v in snap().values())>=3:break
        u.GameplayStatics.set_global_time_dilation(world,1.0);yield 20;show('end')
        sn=snap();hot=[k for k,v in sn.items() if v[0]>=3];cold=[k for k,v in sn.items() if v[0]==0]
        print('LK hot',hot,'cold',cold,'corruption level',P('CorruptionLevel'))
        assert hot,'aucune zone a 3'
        for k in hot:
            i,c,p=sn[k];assert c.r>200 and c.g<80 and p,(k,c.r,c.g,p)
        for k in cold:
            i,c,p=sn[k];assert c.g>150 and not p,(k,c.g,p)
        print('LK PASS lights')
def check():
    if time.monotonic()-start>280:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=30
    if st['wait']>0:st['wait']-=1;return
    try:st['wait']=next(st['gen'])
    except StopIteration:end()
st={}
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
