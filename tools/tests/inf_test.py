# PIE : chaque infecte suit l'infection publiee de sa zone (apparait au seuil, disparait dessous), sans collision ni effet sur les regles. Lecture seule. SON=1 : exige le rale en lecture.
import unreal as u,time,os,traceback
G=u.GameplayStatics;level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={'bad':[]};SY=u.get_default_object(u.SystemLibrary)
def end():level.editor_request_end_play();u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def ck(ok,w):
    print('LK ok  ' if ok else 'LK BAD',w)
    if not ok:st['bad'].append(w)
def run(world,gm,gs):
    P=gs.get_editor_property;I=G.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_Infecte.BP_Infecte_C'));q=lambda a:(a.get_editor_property('ZoneId'),a.get_editor_property('Seuil'))
    vis=lambda a:not a.get_editor_property('hidden');son=lambda a:a.get_component_by_class(u.AudioComponent).is_playing()
    ck(sorted(map(q,I))==[('B1',3),('B2',1),('B2',1),('B2',1),('B2',3),('B3',1),('B3',3),('B4',0),('B4',3),('B5',1),('B5',3),('B6',0),('B6',3)],'treize infectes poses')
    ck(not any(vis(a) for a in I if a.get_editor_property('Seuil')==3),'au depart, aucun hors du foyer');print('LK avant la nuit',P('B2Infection'),[vis(a) for a in I if q(a)[1]==1]);ck(not any(vis(a) for a in I if a.get_editor_property('Explo')) and sum(map(vis,I))==2,'avant la nuit : les deux du foyer seulement, les cinq nouveaux caches')
    gm.call_method('BeginShift',(False,));yield 10
    f=next(a for a in I if q(a)==('B2',1));print('LK nuit : infections',[P('B%dInfection'%k) for k in range(1,7)]);ck(P('B2Infection')>=1 and vis(f),'foyer B2 visible des le debut de la nuit')
    pr=[c for a in I for c in a.get_components_by_class(u.PrimitiveComponent)];ck(all(c.get_collision_enabled()==u.CollisionEnabled.NO_COLLISION for c in pr),'aucune collision (%d composants)'%len(pr))
    ge=u.BlueprintGraphEditor.get_graph_editor_by_name(u.load_asset('/Game/Blueprints/BP_Infecte'),'EventGraph');nx=lambda n,p='then':[k.get_owning_node() for k in n.find_output_pin(p).list_connected_pins()]
    t=nx(ge.find_event_node('ReceiveTick'));ck(len(t)==1 and t[0].get_node_title()=='Branch' and [k.get_node_title() for k in nx(t[0])]==['Avancer'] and not nx(t[0],'else'),'le Tick ne sert qu au deplacement')
    snap=lambda:(P('Energy'),P('Group').export_text(),P('SecondGroup').export_text(),P('Remaining'),P('ExitDoorLocked'),str(P('HintText')))
    for k in range(1,7):
        v=[P('B%dInfection'%j) for j in range(1,7)];s0=snap();n='B%dInfection'%k;L=[a for a in I if q(a)[0]=='B%d'%k];r=[]
        for x in(0,1,2,3,2,3,0):
            SY.call_method('SetIntPropertyByName',(gs,n,x));gs.call_method('NotifyStateChanged',())
            r.append(all(vis(a)==(x>=q(a)[1]) for a in L) and all(a.get_editor_property('Present')==(x>=q(a)[1]) for a in L))
            if x==3 and os.environ.get('SON'):r.append(all(son(a) for a in L))
        ck(all(r),'B%d apparait au seuil, disparait dessous %s'%(k,r));ck([P('B%dInfection'%j) for j in range(1,7) if j!=k]==[v[j-1] for j in range(1,7) if j!=k] and snap()==s0,'B%d : energie, groupes, temps, sas et autres zones inchanges'%k)
        SY.call_method('SetIntPropertyByName',(gs,n,v[k-1]));gs.call_method('NotifyStateChanged',());yield 2
    ck(vis(f)==(P('B2Infection')>=1),'foyer revenu');pawn=G.get_player_pawn(world,0);p=f.get_actor_location();pawn.set_actor_location(u.Vector(p.x-150,p.y,92),False,False);yield 5;t0=G.get_time_seconds(world)
    while G.get_time_seconds(world)-t0<1.2 and pawn.get_actor_location().x<p.x+60:pawn.add_movement_input(u.Vector(1,0,0),1.0);yield 0
    ck(pawn.get_actor_location().x>p.x+20,'le joueur n est pas bloque par l infecte')
    print('LK','PASS' if not st['bad'] else 'FAIL','infectes',st['bad'])
def tick(dt):
    try:
        if time.monotonic()-start>80:raise RuntimeError('timeout')
        w=ed.get_game_world()
        if not w:return
        gm,gs=G.get_game_mode(w),G.get_game_state(w)
        if not gs or not gs.get_editor_property('Ready'):return
        if 'g' not in st:st.update(g=run(w,gm,gs),n=30)
        if st['n']>0:st['n']-=1;return
        st['n']=next(st['g']);return
    except StopIteration:pass
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    end()
u.EditorPythonScripting.set_keep_python_script_alive(True);h=u.register_slate_post_tick_callback(tick)
