import unreal as u,time,os,io,csv,traceback
# G2 perdu en B5 (infection 3) apres le sauvetage de G1 : statut, ordre refuse, textes affiches. En memoire seulement, rien n'est sauvegarde.
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
u.get_default_object(gmc).set_editor_property('BalanceRow','Night1_Explo')
dt=u.load_asset('/Game/Data/DT_Balance');rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())))
i=rows[0].index('SpreadProbability')
for r in rows[1:]:r[i]='0'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_g2p.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,u.load_asset('/Game/Data/S_Balance'))  # en memoire seulement
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={}
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow','Night1')
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
SYS=u.get_default_object(u.SystemLibrary)
def infect(gs,z):SYS.call_method('SetIntPropertyByName',(gs,'B%dInfection'%z,3))
def run(world,gm,gs):
    P=gs.get_editor_property;now=lambda:u.GameplayStatics.get_time_seconds(world)
    st2=lambda v:P(v).export_text()
    def dump(t):print('LK',t,'| B5',P('B5Infection'),'| G2',st2('SecondGroup'),'| arrives',P('ArrivedCount'),'| fini',P('Finished'),'| objectif',P('ObjectiveText'),'| zone',P('ObjectiveZoneId'),'| radio',P('RadioMessage'))
    gm.call_method('BeginShift',(False,));yield 5
    gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 2
    gm.call_method('RestoreExit',());yield 3
    print('LK envoi G1',gm.call_method('RequestLocalSend',('G1',)));yield 10
    dump('avant');SYS.call_method('SetDoublePropertyByName',(gs,'Energy',45.0));infect(gs,5);t=now()
    while now()-t<12 and not P('Finished'):yield 2
    dump('apres 12 s');r=gm.call_method('RequestLocalSend',('G2',));yield 5;print('LK envoi G2',r);dump('apres envoi')
    sauve=P('ArrivedCount');objectif=str(P('ObjectiveText'));radio=str(P('RadioMessage'))
    ok=sauve==2 and 'Envoyez G2' not in objectif and 'attend votre ordre' not in radio
    print('LK','PASS' if ok else 'FAIL','g2_perdu : arrives',sauve)
def check():
    if time.monotonic()-start>70:raise RuntimeError('timeout')
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    if 'gen' not in st:st['gen']=run(world,gm,gs);st['wait']=15
    if st['wait']>0:st['wait']-=1;return
    try:st['wait']=next(st['gen'])
    except StopIteration:end()
def tick(dt):
    try:check()
    except Exception:print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
