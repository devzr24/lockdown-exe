import unreal as u,time,os,io,csv,traceback
# Groupe perdu (infection 3 dans sa zone), en Exploration : objectif, zone du plan, message radio, ordre refuse. S=g2|g1|g2_avant|g1_avant|g2_puis|aucun|sas. En memoire seulement, rien n'est sauvegarde.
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
Z={'G1':3,'G2':5}
# S : (groupes envoyes, groupe perdu, groupe envoye ensuite, objectif attendu, zone du plan, radio attendue, arrives)
FIN='%s est perdu. Plus personne à envoyer : attendez l’aube.'
CAS={'g2':('G1','G2','',FIN%'G2',0,'2 sur 5 en sécurité. Contact perdu avec G2.',2),
 'g1':('G2','G1','',FIN%'G1',0,'3 sur 5 en sécurité. Contact perdu avec G1.',3),
 'g2_avant':('','G2','','G2 est perdu. Envoyez G1 : il attend en B3.',3,'G2 · Contact perdu.',0),
 'g1_avant':('','G1','','G1 est perdu. Envoyez G2 : il attend en B5.',5,'G1 · Contact perdu.',0),
 'g2_puis':('','G2','G1',FIN%'G2',0,'2 sur 5 en sécurité. Contact perdu avec G2.',2),
 'aucun':('G1','','','Envoyez G2 : il attend en B5. Visez son panneau et pressez E.',5,'2 sur 5 en sécurité. L’autre groupe attend votre ordre.',2),
 'sas':('','G2','',None,3,'G2 · Contact perdu.',0)}   # sas hors tension : l'objectif du sas reste
def run(world,gm,gs):
    P=gs.get_editor_property;now=lambda:u.GameplayStatics.get_time_seconds(world);S=os.environ.get('S','g2');avant,perdu,apres,obj,zone,radio,arr=CAS[S]
    SYS.call_method('SetDoublePropertyByName',(gm,'SpreadProbability',0.0));gm.call_method('BeginShift',(False,));yield 5
    if S=='sas':obj=str(P('ObjectiveText'))
    else:
        gm.call_method('RequestPickup',('B2_Armoire',25.0));yield 2
        gm.call_method('RestoreExit',());yield 3
    SYS.call_method('SetDoublePropertyByName',(gs,'Energy',45.0))
    if avant:gm.call_method('RequestLocalSend',(avant,));yield 5
    if perdu:infect(gs,Z[perdu])
    t=now()
    while now()-t<7 and not P('Finished'):yield 2
    if apres:gm.call_method('RequestLocalSend',(apres,));yield 5
    if perdu:gm.call_method('RequestLocalSend',(perdu,));yield 5   # un groupe perdu ne part plus
    t=now()
    while now()-t<3:yield 2
    got=(str(P('ObjectiveText')),P('ObjectiveZoneId'),str(P('RadioMessage')),P('ArrivedCount'),P('Finished'))
    hud=WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_Hud.WBP_Hud_C'),False))
    aff=[str(hud[0].get_editor_property(n).get_text()) for n in ('ObjectiveText','SubtitleText')] if hud else None
    print('LK',S,got,'| HUD',aff)
    print('LK','PASS' if got==(obj,zone,radio,arr,False) and aff and aff[0]==obj else 'FAIL','perdu',S)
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
