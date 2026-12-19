import unreal as u,time,os,csv,io
GUIDED=os.environ.get('GUIDED','1')=='1'
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]=os.environ.get('SPREAD','0')
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_g.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue());assert dt.fill_from_csv_file(tmp,s_)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play()
start=time.monotonic();st={'ph':0,'tick':0,'step':0}
def end():
    u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def vis(world):
    r={}
    for a in u.GameplayStatics.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_GuideMarker.BP_GuideMarker_C')):
        r[a.get_actor_label()]=bool(a.get_components_by_class(u.TextRenderComponent)[0].get_editor_property('visible'))
    return r
def only(v,names):
    exp={k:(k in names) for k in v};assert v==exp,(v,names)
def check():
    if time.monotonic()-start>150:raise RuntimeError('timeout %s'%st)
    w=ed.get_game_world()
    if not w:return
    gm=u.GameplayStatics.get_game_mode(w);gs=u.GameplayStatics.get_game_state(w)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    st['tick']+=1
    if st['tick']<10:return
    p=gs.get_editor_property;now=u.GameplayStatics.get_time_seconds(w)
    if st['ph']==0:
        gm.call_method('BeginShift',(GUIDED,));u.GameplayStatics.set_global_time_dilation(w,12);st['t0']=gm.get_editor_property('NightStart');st['ph']=1;print('LK GUIDED',GUIDED);return
    el=now-st['t0'];v=vis(w);s=st['step']
    if not GUIDED:
        if el>3:only(v,[]);print('LK PASS libre : aucun repere');end();return
        return
    if s==0 and el>2:
        only(v,['Guide_Plaque_depart','Guide_Fleche_conduit']);print('LK 0 depart OK',v);gm.call_method('SetPlayerZone',(1,False));assert gm.call_method('RequestDoorToggle',('b1 b5',0)) is not None;st['step']=1
    elif s==1 and el>3 and p('LockedB15'):
        only(v,[]);print('LK 1 apres verrou B1-B5 : tout masque OK');st['step']=2
    elif s==2 and not p('DoorLocked') and el<44:
        only(v,['Guide_Fleche_sortie_poste','Guide_Fleche_levier_G1']);print('LK 2 renouveler B2-B3 OK el=%.0f'%el);st['step']=3
    elif s==3 and int(p('Phase'))==2:
        only(v,['Guide_Retour_depuis_B2', 'Guide_Retour_dans_B1', 'Guide_Plaque_radios_B2', 'Guide_Rappel_radios_B1']);print('LK 3 B4 ouverte : fleches et plaques RADIOS OK el=%.0f'%el,v)
        gm.call_method('SetPlayerZone',(1,False));gm.call_method('RequestDoorToggle',('b1 b2',0));st['step']=4;st['t4']=now
    elif s==4 and now-st['t4']>0.5 and p('LockedB12'):
        gm.call_method('SetPlayerZone',(1,False));st['step']=5;st['t4']=now
    elif s==5 and now-st['t4']>0.3:
        only(v,[]);print('LK 5 B1-B2 verrouillee, joueur en B1 : tout masque, aucun message OK',v);gm.call_method('SetPlayerZone',(2,False));st['step']=6;st['t4']=now
    elif s==6 and now-st['t4']>0.3:
        only(v,['Guide_Message_B1B2_verrouillee']);print('LK 6 B1-B2 verrouillee, joueur en B2 : message seul OK',v);gm.call_method('SetPlayerZone',(3,False));st['step']=7;st['t4']=now
    elif s==7 and now-st['t4']>0.3:
        only(v,[]);print('LK 7 joueur en B3 : aucun message OK');gm.call_method('SetPlayerZone',(2,False));st['step']=8;st['t4']=now
    elif s==8 and now-st['t4']>0.3 and not p('LockedB12') and int(p('Phase'))==2:
        only(v,['Guide_Retour_depuis_B2', 'Guide_Retour_dans_B1', 'Guide_Plaque_radios_B2', 'Guide_Rappel_radios_B1']);print('LK 8 reouverture de B1-B2 : guidage retabli, message retire OK',v);print('LK PASS guide4');end()
def tick(dt_):
    try:check()
    except Exception:
        import traceback;print('LK FAIL',traceback.format_exc().replace('\n',' | '));end()
h=u.register_slate_post_tick_callback(tick);u.EditorPythonScripting.set_keep_python_script_alive(True)
