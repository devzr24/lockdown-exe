import unreal as u,time,os,csv,io
MODE=os.environ.get('MODE','flow')
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]='1' if MODE=='dead' else '0'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_h.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue());assert dt.fill_from_csv_file(tmp,s_)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play()
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
start=time.monotonic();st={'ph':0,'tick':0,'step':0,'seen':set()}
def end():
    u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    if time.monotonic()-start>150:raise RuntimeError('timeout %s %s'%(st['step'],st['seen']))
    w=ed.get_game_world()
    if not w:return
    gm=u.GameplayStatics.get_game_mode(w);gs=u.GameplayStatics.get_game_state(w)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    st['tick']+=1
    if st['tick']<10:return
    if st['ph']==0:
        gm.call_method('BeginShift',(True,));u.GameplayStatics.set_global_time_dilation(w,12);st['t0']=gm.get_editor_property('NightStart');st['ph']=1;return
    now=u.GameplayStatics.get_time_seconds(w);el=now-st['t0']
    hud=WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/WBP_Hud.WBP_Hud_C'),False))[0]
    t1=str(hud.get_editor_property('G1Line').get_text());t2=str(hud.get_editor_property('G2Line').get_text())
    p=gs.get_editor_property
    if MODE=='dead':
        if 'Contact perdu' in t1 or 'Contact perdu' in t2:
            print('LK dead',t1,'|',t2);assert t1.startswith('G1 · 2 pers. · ') and t2.startswith('G2 · 3 pers. · ');print('LK PASS hud_dead');end()
        return
    s=st['step']
    if s==0 and el>3:
        assert t1=='G1 · 2 pers. · Attend · B4 fermée' and t2=='G2 · 3 pers. · Attend · B4 fermée',(t1,t2);print('LK 0',t1,'|',t2);st['step']=1
    elif s==1 and int(p('Phase'))==2 and el>46:
        assert t1=='G1 · 2 pers. · Attend un ordre' and t2=='G2 · 3 pers. · Attend un ordre',(t1,t2);print('LK 1',t1,'|',t2)
        gm.call_method('RequestMove',('G1','B4'));gm.call_method('RequestMove',('G2','B4'));st['step']=2
    elif s==2:
        st['seen'].add((t1,t2))
        if 'En route vers B4' in t1+t2 and 'moving' not in st:st['moving']=(t1,t2);print('LK 2 moving',t1,'|',t2)
        if t1.endswith('À B4 · arrivée confirmée') and t2.endswith('À B4 · arrivée confirmée'):
            assert 'moving' in st,'jamais vu En route';print('LK 3',t1,'|',t2);print('LK PASS hud_flow');end()
def tick(dt_):
    try:check()
    except Exception:
        import traceback;print('LK FAIL',traceback.format_exc().replace('\n',' | '));end()
h=u.register_slate_post_tick_callback(tick);u.EditorPythonScripting.set_keep_python_script_alive(True)
