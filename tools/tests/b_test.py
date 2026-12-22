import unreal as u,time,traceback,os,csv,io
u.get_default_object(u.load_class(None,"/Game/Blueprints/GM_Lockdown.GM_Lockdown_C")).set_editor_property("BalanceRow","Night1")  # FORCE_NIGHT1 : ancienne nuit
SCN=os.environ.get('SCN','passive');P='0'
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())));rows[1][rows[0].index('SpreadProbability')]=P
if SCN=='early_low':rows[1][rows[0].index('StartEnergy')]='10'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_b.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_)  # en memoire seulement
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
start=time.monotonic();st={'phase':0,'tick':0,'next':0,'tries':0}
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def check():
    if time.monotonic()-start>150:raise RuntimeError('timeout %s'%st)
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):return
    st['tick']+=1
    if st['tick']<10:return
    p=gs.get_editor_property;now=u.GameplayStatics.get_time_seconds(world)
    def rf(c):gm.call_method('RequestFinalChoice',(c,))
    def snap():return dict(fin=p('Finished'),dec=p('FinalDecision'),open=p('ChoiceOpen'),rem=p('ChoiceRemaining'),ph=int(p('Phase')),fc=int(p('FinalChoice')),relay=p('RelayCount'),en=p('Energy'),epi=str(p('Epilogue'))[:140])
    if st['phase']==0:
        gm.call_method('BeginShift',());u.GameplayStatics.set_global_time_dilation(world,18);st['t0']=gm.get_editor_property('NightStart');st['phase']=1;print('LK SCN',SCN);return
    el=now-st['t0']
    if SCN=='relay' and st['phase']==1:
        for i in range(8):
            e0=p('Energy');r0=p('RelayCount');gm.call_method('RelaySignal',())
            assert p('RelayCount')==r0+1 and abs(e0-p('Energy')-12.0)<1e-6,(i,e0,p('Energy'),p('RelayCount'))
        print('LK 8 relays',p('RelayCount'),p('Energy'));assert p('Energy')==4.0
        gm.call_method('RelaySignal',())
        print('LK relay refused @4',p('RelayCount'),p('Energy'),str(p('CallResult')))
        assert p('RelayCount')==8 and p('Energy')==4.0
        print('LK PASS relay');end();return
    if (SCN.startswith('choice') or SCN=='early3') and st['phase']==1 and el>2:
        for i in range(3):gm.call_method('RelaySignal',())
        assert p('RelayCount')==3,p('RelayCount');st['phase']=2;print('LK 3 relays',p('Energy'));return
    if SCN in ('early','early3') and st['phase']==2 and SCN=='early3' and el>=46 and not p('Finished') and now>=st['next'] and st['tries']<14:
        gm.call_method('RequestMove',('G1','B4'));gm.call_method('RequestMove',('G2','B4'));st['next']=now+3;st['tries']+=1
    if SCN=='early3' and st['phase']==2 and p('ChoiceOpen'):
        s=snap();print('LK early3 choix ouvert el=%.1f'%el,s);assert el<110 and s['ph']==3 and s['open'] and s['relay']==3,s;print('LK PASS early3');end();return
    if SCN in ('early','early_low','early_g1') and st['phase']==1 and el>=46 and not p('Finished') and now>=st['next'] and st['tries']<14:
        gm.call_method('RequestMove',('G1','B4'))
        if SCN!='early_g1':gm.call_method('RequestMove',('G2','B4'))
        st['next']=now+3;st['tries']+=1
    if not p('Finished'):return
    s=snap()
    if SCN in ('passive','early','early_low','early_g1'):
        print('LK end el=%.1f'%el,s)
        assert s['ph']==4 and s['fc']==1 and not s['dec'] and not s['open'] and 'VACUATION' in s['epi'] and 'arrive à l’aube' in s['epi'] and 'à B4' not in s['epi'],s
        if SCN=='early_low':assert 46<=el<110 and s['en']<12,(el,s['en'])
        elif SCN=='early_g1':assert el>=118,el
        elif SCN=='early':assert el>=118,el
        else:assert 118<=el<=123,el
        if SCN in ('passive','early','early_g1'):
            WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
            ws=WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/WBP_End.WBP_End_C'),False))[0]
            if not ws:
                if st.get('wend',0)<60:st['wend']=st.get('wend',0)+1;return
                raise RuntimeError('WBP_End introuvable')
            if not ws.get_editor_property('Shown') and p('SeqState'):   # epilogue : le bilan attend l'arrivee dans la cour B4
                if p('SeqState')==4 and not p('SeqFade'):gm.call_method('SequenceEvent',('CourB4',))
                st['epi']=st.get('epi',0)+1;assert st['epi']<3000,'bilan jamais ouvert';return
            w=ws;tw=str(w.get_editor_property('TitleWin').get_text());s1=str(w.get_editor_property('Stats1').get_text());s2=str(w.get_editor_property('Stats2').get_text())
            print('LK bilan',tw,'|',s1,'|',s2)
            if SCN=='passive':assert 'MANQU' in tw.upper() and s1=='À B4 : 0 · Dans l’aile : 5' and s2=='Perdus : 0',(tw,s1,s2)
            elif SCN=='early_g1':assert 'MANQU' not in tw.upper() and s1=='À B4 : 2 · Dans l’aile : 3' and s2=='Perdus : 0',(tw,s1,s2)
            else:assert 'MANQU' not in tw.upper() and s1=='À B4 : 5 · Dans l’aile : 0' and s2=='Perdus : 0',(tw,s1,s2)
        print('LK PASS',SCN);end();return
    # choice scenarios : aube a 120 s, choix ouvert
    if st['phase']==2:
        print('LK dawn',s);assert s['dec'] and s['open'] and s['ph']==3 and s['rem']==30 and s['fc']==0,s
        st['phase']=3;st['dawn']=now;rf(0);s=snap();assert s['open'] and s['dec'] and s['fc']==0,('choix 0 rejete',s);return
    if st['phase']==3:
        if SCN=='choice_sac':
            if now-st['dawn']<5:return
            s=snap();print('LK before sacrifice',s);assert s['open'] and 20<=s['rem']<=26,s
            rf(2);s=snap();print('LK after sacrifice',s)
            assert not s['open'] and not s['dec'] and s['fc']==2 and s['ph']==4 and 'SEAU' in s['epi'],s
            rf(1);s2=snap();assert s2['fc']==2 and 'SEAU' in s2['epi'],('second choix rejete',s2)
            print('LK PASS choice_sac');end();return
        if SCN=='choice_timeout':
            if s['open']:return
            print('LK timeout',now-st['dawn'],s);assert 29<=now-st['dawn']<=33 and s['fc']==1 and s['ph']==4 and not s['dec'] and 'SERVEUR SAUV' in s['epi'],s
            rf(2);assert snap()['fc']==1,'choix apres expiration rejete'
            print('LK PASS choice_timeout');end();return
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
level.editor_request_begin_play()
