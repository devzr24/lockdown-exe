# Monte Carlo des politiques de joueur sur la nuit complete (PIE, temps dilate).
# Variables d'environnement : N (parties par politique), DIL (dilatation), POL (liste separee par des virgules), TAG, et surcharges DT_Balance : HOLD, SPREAD, EXIT, DOORCOST.
import unreal as u,time,traceback,os,csv,io
N=int(os.environ.get('N','4'));DIL=float(os.environ.get('DIL','12'));TAG=os.environ.get('TAG','')
out=open(os.path.join(os.environ['TEMP'],'lockdown_s4','n_sim%s.txt'%TAG),'w',encoding='utf-8')
def W(s):
    out.write(s+'\n');out.flush()
ov={k:os.environ.get(k2) for k,k2 in (('DoorHoldSeconds','HOLD'),('SpreadProbability','SPREAD'),('ExitOpenSeconds','EXIT'),('DoorEnergyCost','DOORCOST'),('G2StartMorale','G2M'),('RelayCost','RELAYCOST'),('StartEnergy','START'))}
if any(ov.values()):
    dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
    rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())))
    for k,v in ov.items():
        if v:rows[1][rows[0].index(k)]=v
    o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_nsim.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
    assert dt.fill_from_csv_file(tmp,s_)
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
G=lambda gs,n:gs.get_editor_property(n)
def stat(x):
    try:return int(x.get_editor_property('Status').value)
    except Exception:return -1
def now(world,gm):return u.GameplayStatics.get_time_seconds(world)-gm.get_editor_property('NightStart')
def surv(gs):
    return sum(size for k,size in (('Group',2),('SecondGroup',3)) if stat(G(gs,k))!=2)
def evac(gs):
    return sum(size for k,size in (('Group',2),('SecondGroup',3)) if stat(G(gs,k))==3)
DV={'23':'DoorLocked','34':'ExitDoorLocked'}
def lockvar(door):
    x=door.replace('b','').replace(' ','');return DV.get(x,'LockedB'+x)
def lock(gm,gs,door):
    if G(gs,lockvar(door)):return False
    try:gm.call_method('SetPlayerZone',(int(door[1]),False))
    except Exception:pass
    return gm.call_method('RequestDoorToggle',(door,0))
# politiques : locks = portes reverrouillees des que libres jusqu'a lock_until ; order_from = debut des ordres talkie ; answer = reponse aux appels
POLS={
 'passif':dict(),
 'ordres':dict(order_from=46),
 'ordres_appels':dict(order_from=46,answer=2),
 'v_b23':dict(locks=['b2 b3'],lock_until=100,order_from=46),
 'v_b23_b15':dict(locks=['b2 b3','b1 b5'],lock_until=100,order_from=46),
 'v_b23_b15_appels':dict(locks=['b2 b3','b1 b5'],lock_until=100,order_from=46,answer=2),
 'v_b23_b15_appels_tard':dict(locks=['b2 b3','b1 b5'],lock_until=100,order_from=46,answer=2,answer_delay=10),
 'v_b23_x2':dict(locks=['b2 b3'],lock_until=25,order_from=46),
 'v_b23_b15_x2':dict(locks=['b2 b3','b1 b5'],lock_until=25,order_from=46),
 'v_b23_x2_appels':dict(locks=['b2 b3'],lock_until=25,order_from=46,answer=2),
 'bon_joueur':dict(locks=['b2 b3','b1 b5'],lock_until=50,order_from=46,answer=2,final=1),
 'bon_joueur_sacrifie':dict(locks=['b2 b3','b1 b5'],lock_until=50,order_from=46,answer=2,final=2),
 'moyen':dict(locks=['b2 b3','b1 b5'],lock_until=26,order_from=46,answer=2,final=1),
 'trois_signaux_serveur':dict(locks=['b2 b3','b1 b5'],lock_until=70,order_from=46,answer=2,final=1),
}
names=[n for n in os.environ.get('POL',','.join(POLS)).split(',')]
st={'run':0,'phase':'load','wait':0};results={}
def play(world,gm,gs,pol,log):
    gm.call_method('BeginShift',(True,))
    nxt=0;ans_t=-99;minE=999;died={};t_first_lock=None
    while True:
        t=now(world,gm);E=G(gs,'Energy');minE=min(minE,E)
        for k,nm in (('Group','G1'),('SecondGroup','G2')):
            if stat(G(gs,k))==2 and nm not in died:died[nm]=round(t)
        if G(gs,'Finished'):break
        if t>=nxt:
            nxt=t+1.0
            if t<pol.get('lock_until',-1):
                for d in pol.get('locks',[]):
                    ok=lock(gm,gs,d)
                    if ok and t_first_lock is None:t_first_lock=round(t)
            if 'order_from' in pol and t>=pol['order_from']:
                for g,k in (('G1','Group'),('G2','SecondGroup')):
                    if stat(G(gs,k))==0:gm.call_method('RequestMove',(g,'B4'))
            if pol.get('answer') and G(gs,'CallPending') and t>ans_t+pol.get('answer_delay',3):
                gm.call_method('ApplyChoice',(pol['answer'],));ans_t=t
            if pol.get('final') and G(gs,'ChoiceOpen') and not G(gs,'FinalChoice'):
                gm.call_method('RequestFinalChoice',(pol['final'],))
        yield
    return dict(surv=surv(gs),evac=evac(gs),E=round(G(gs,'Energy')),minE=round(minE),relay=G(gs,'RelayCount'),died=died,out=str(G(gs,'Outcome'))[:25],t=round(now(world,gm)),inf=[int(G(gs,'B%dInfection'%i)) for i in range(1,7)])
def end_all():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def tick(dt):
    try:
        world=ed.get_game_world()
        if st['phase']=='load':
            if st['wait']>0:st['wait']-=1;return
            if st['run']>=N*len(names):
                for k,v in results.items():
                    W('RESULT %s n=%d surv_moy=%.1f evac_moy=%.1f'%(k,len(v),sum(x['surv'] for x in v)/len(v),sum(x['evac'] for x in v)/len(v)))
                    for x in v:W('   '+str(x))
                end_all();return
            level.editor_request_begin_play();st['phase']='wait';st['wait']=20;return
        if st['phase']=='wait':
            if st['wait']>0:st['wait']-=1;return
            if not world:return
            gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
            if not gm or not gs or not gs.get_editor_property('Ready'):return
            name=names[st['run']%len(names)];W('=== RUN %d %s'%(st['run'],name))
            u.GameplayStatics.set_global_time_dilation(world,DIL)
            st['gen']=play(world,gm,gs,POLS[name],False);st['name']=name;st['phase']='run';st['t']=time.monotonic();return
        if st['phase']=='run':
            if time.monotonic()-st['t']>300:raise RuntimeError('timeout')
            try:next(st['gen'])
            except StopIteration as e:
                results.setdefault(st['name'],[]).append(e.value);W(st['name']+' '+str(e.value))
                level.editor_request_end_play();st['run']+=1;st['phase']='load';st['wait']=15
    except Exception:
        W('FAIL '+traceback.format_exc().replace('\n',' | '));end_all()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
