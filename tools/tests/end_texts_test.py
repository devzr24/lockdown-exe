import unreal as u,time,os,io,csv,traceback
# Textes du bilan (WBP_End) en Exploration. C=miss|g1|g2|early|all|dead. En memoire seulement, rien n'est sauvegarde.
C=os.environ.get('C','miss')
gmc=u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
u.get_default_object(gmc).set_editor_property('BalanceRow','Night1_Explo')
dt=u.load_asset('/Game/Data/DT_Balance');rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())))
i=rows[0].index('SpreadProbability')
for r in rows[1:]:r[i]='0'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_et.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,u.load_asset('/Game/Data/S_Balance'))  # en memoire seulement
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={}
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow','Night1')
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
EXP={ # evacues, aube reelle, Outcome, debut d'Epilogue, titre
 'miss':(0,True,'Aucun survivant n’a rejoint B4','La nuit est terminée','ÉVACUATION MANQUÉE'),
 'g1':(2,True,'2 survivants sur 5 ont rejoint B4','La relève prend en charge les survivants arrivés à B4','ÉVACUATION'),
 'g2':(3,True,'3 survivants sur 5 ont rejoint B4','La relève prend en charge les survivants arrivés à B4','ÉVACUATION'),
 'early':(2,False,'2 survivants sur 5 ont rejoint B4','La relève prend en charge les survivants arrivés à B4','ÉVACUATION'),
 'all':(5,False,'Évacuation · les 5 survivants sont en sécurité','Les cinq survivants ont rejoint','ÉVACUATION'),
 'dead':(0,False,'Défaite · Aucun survivant','SILENCE RADIO',None)}
SYS=u.get_default_object(u.SystemLibrary)
def infect(gs,z):SYS.call_method('SetIntPropertyByName',(gs,'B%dInfection'%z,3))
def run(world,gm,gs):
    P=gs.get_editor_property
    gm.call_method('BeginShift',(False,));yield 5
    if C in ('g1','g2','early','all'):
        gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 2
        gm.call_method('RestoreExit',());yield 3
        for g in {'g1':('G1',),'early':('G1',),'g2':('G2',),'all':('G1','G2')}[C]:
            print('LK envoi',g,gm.call_method('RequestLocalSend',(g,)));yield 10
    if C=='early':
        # G2 perdu et reserve sous le cout d'un relais : CheckEarlyEnd termine la nuit avant l'aube
        SYS.call_method('SetDoublePropertyByName',(gs,'Energy',5.0));infect(gs,5)
    if C=='dead':
        infect(gs,3);infect(gs,5)
    if C in ('miss','g1','g2'):u.GameplayStatics.set_global_time_dilation(world,20)
    while not P('Finished'):yield 2
    yield 15
    w=WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_End.WBP_End_C'),False))[0]
    if EXP[C][0]:   # epilogue : le bilan attend l'arrivee dans la cour B4
        u.GameplayStatics.set_global_time_dilation(world,1);now=lambda:u.GameplayStatics.get_time_seconds(world)
        assert P('SeqState')==4 and not w.get_editor_property('Shown'),'epilogue attendu avant le bilan';t0=now()
        while P('SeqFade') and now()-t0<4:yield 1
        yield 5;gm.call_method('SequenceEvent',('CourB4',));t0=now()
        while not w.get_editor_property('Shown') and now()-t0<10:yield 1
    assert w.get_editor_property('Shown'),'bilan ouvert';yield 5
    T=lambda n:str(w.get_editor_property(n).get_text())
    el=u.GameplayStatics.get_time_seconds(world)-gm.get_editor_property('NightStart')
    got={n:T(n) for n in ('TitleWin','Stats1','Stats2','Stats3','StatsText','Outcome','Epilogue')}
    for n in got:print('LK',C,n,'|',got[n])
    ev,dawn,oc,ep,title=EXP[C];bad=[]
    if not got['Stats1'].startswith('À B4 : %d '%ev):bad.append('Stats1')
    if got['Outcome']!=oc:bad.append('Outcome')
    if not got['Epilogue'].startswith(ep):bad.append('Epilogue')
    if title and got['TitleWin']!=title:bad.append('TitleWin')
    if ('Aube atteinte : oui' in got['Stats3'])!=dawn or got['Stats3'] not in got['StatsText']:bad.append('Stats3')
    print('LK',C,'ecoule',round(el),'/',gm.get_editor_property('NightLengthSeconds'))
    print('LK','FAIL' if bad else 'PASS','end_texts',C,bad)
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
