import unreal as u,time,traceback,os
# Menus de la maquette (etape 25). SC=menu (L_MainMenu), SC=night (briefing, pause, bilan), SC=fx (GameInstance -> nuit)
SC=os.environ.get('SC','menu')
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_MainMenu' if SC=='menu' else '/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={}
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
def end():
    level.editor_request_end_play();u.unregister_slate_post_tick_callback(handle);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def W(world,n):return [x for x in WL.call_method('GetAllWidgetsOfClass',(world,u.load_class(None,'/Game/UI/%s.%s_C'%(n,n)),False))]
def part(w,n):
    # widget de l'instance en jeu (l'arbre copie n'a pas forcement le nom « WidgetTree »)
    return next(x for x in u.ObjectIterator(u.Widget) if x.get_name()==n and x.get_outer().get_outer()==w)
def txt(w,n):return str(part(w,n).get_text())
def shown(w,n):return part(w,n).is_visible()
def run(world,gm,gs):
    P=gs.get_editor_property
    pc=u.GameplayStatics.get_player_controller(world,0)
    gi=u.GameplayStatics.get_game_instance(world)
    if SC=='menu':
        yield 20
        m=W(world,'WBP_MainMenu');assert len(m)==1 and m[0].is_in_viewport();m=m[0]
        print('LK focus Play',part(m,'PlayButton').has_keyboard_focus(),'etat',txt(m,'OptionsState'))
        e0=P('ReduceEffects');m.call_method('OnOptions',());yield 5
        print('LK effets',e0,P('ReduceEffects'),gi.get_editor_property('ReduceEffects'),txt(m,'OptionsState'))
        assert P('ReduceEffects')!=e0 and gi.get_editor_property('ReduceEffects')==P('ReduceEffects') and txt(m,'OptionsState')=='Oui'
        m.call_method('OnOptions',());yield 5;assert txt(m,'OptionsState')=='Non'
        for op,cl,layer in (('OnCommands','OnCloseCommands','CommandsLayer'),('OnCredits','OnCloseCredits','CreditsLayer'),('OnQuit','OnQuitStay','QuitLayer')):
            m.call_method(op,());yield 3
            a=(shown(m,layer),part(m,'MainLayer').get_is_enabled());m.call_method(cl,());yield 3
            b=(shown(m,layer),part(m,'MainLayer').get_is_enabled());print('LK panneau',layer,a,b)
            assert a==(True,False) and b==(False,True)
        assert 'Niagara Examples Pack — Epic Games (Fab)' in txt(m,'CreditsText')
        print('LK PASS MENU25')
    elif SC=='fx':
        yield 20
        # la valeur du GameInstance doit etre reprise au chargement d'une nuit
        print('LK avant',P('ReduceEffects'),gi.get_editor_property('ReduceEffects'))
        gm.call_method('ToggleReduceEffects',());yield 3
        v=P('ReduceEffects');assert gi.get_editor_property('ReduceEffects')==v
        u.GameplayStatics.open_level(world,'L_Night1_3D');yield 90
        w2=ed.get_game_world();g2=u.GameplayStatics.get_game_state(w2)
        print('LK apres chargement',v,g2.get_editor_property('ReduceEffects'));assert g2.get_editor_property('ReduceEffects')==v and v
        print('LK PASS FX25')
    else:
        yield 20
        for n in('Interphone','Poste'):u.GameplayStatics.get_game_mode(world).call_method('SequenceEvent',(n,))   # passe le prologue
        i=W(world,'WBP_Intro');assert len(i)==1;i=i[0]
        for n in ('TagText','Head0','Body0','Body1','Body2','GuidedSub','FreeSub'):print('LK',n,'|',txt(i,n))
        print('LK focus guide',part(i,'StartGuided').has_keyboard_focus())
        assert '20 unités sur 100' in txt(i,'Body0') and '30 unités' in txt(i,'Body1') and '20 s' in txt(i,'Body1') and '05:00' in txt(i,'TagText').replace(' 5:00',' 05:00')
        i.call_method('OnGuided',());yield 30
        assert P('ShiftStarted') and P('GuidedRun')
        pc.call_method('OpenPause',());yield 10
        p=W(world,'WBP_Pause')[0]
        for n in ('TagText','ObjectiveBody','G1Status','G1Size','G2Status','G2Size','FooterLeft','OptionsState'):print('LK',n,'|',txt(p,n))
        print('LK focus Resume',part(p,'ResumeButton').has_keyboard_focus())
        assert 'sas hors tension' in txt(p,'G1Status') and txt(p,'FooterLeft')=='Départ guidé'
        p.call_method('OnOptions',());yield 5;print('LK effets pause',txt(p,'OptionsState'));assert txt(p,'OptionsState')=='Oui'
        p.call_method('OnOptions',());yield 5
        for op,cl,layer in (('OnCommands','OnCloseCommands','CommandsLayer'),('OnRestart','OnRestartStay','RestartLayer'),('OnQuit','OnMenuStay','MenuLayer')):
            p.call_method(op,());yield 3;a=shown(p,layer);p.call_method(cl,());yield 3
            print('LK panneau',layer,a,shown(p,layer));assert a and not shown(p,layer) and u.GameplayStatics.is_game_paused(world)
        p.call_method('OnResume',());yield 10;assert not u.GameplayStatics.is_game_paused(world)
        gm.call_method('Dawn',());yield 30
        e=W(world,'WBP_End')[0]
        for n in ('TitleWin','TitleLose','Num0','Num1','Num2','G1Status','G2Status','StatsText','Outcome','Epilogue'):print('LK',n,shown(e,n),'|',txt(e,n))
        nums=[int(txt(e,'Num%d'%k)) for k in range(3)];assert sum(nums)==5,nums
        print('LK focus Rejouer',part(e,'ReplayButton').has_keyboard_focus())
        e.call_method('OnCredits',());yield 3;assert shown(e,'CreditsLayer') and 'Niagara Examples Pack — Epic Games (Fab)' in txt(e,'CreditsText')
        e.call_method('OnCloseCredits',());yield 3;assert not shown(e,'CreditsLayer')
        print('LK PASS NIGHT25')
def check():
    if time.monotonic()-start>150:
        print('LK FAIL timeout');end();return
    world=ed.get_game_world()
    if not world:return
    gm=u.GameplayStatics.get_game_mode(world);gs=u.GameplayStatics.get_game_state(world)
    if 'gen' not in st:
        if not gm or not gs or (SC!='menu' and not gs.get_editor_property('Ready')):return
        st['gen']=run(world,gm,gs);st['wait']=20
    if st['wait']>0:st['wait']-=1;return
    try:st['wait']=next(st['gen'])
    except StopIteration:end()
def tick(dt):
    try:check()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle=u.register_slate_post_tick_callback(tick)
