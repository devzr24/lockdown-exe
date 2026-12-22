# PIE : infectes mobiles. C=marche (treize presents, 40 s : chacun marche, reste dans sa salle, hors des murs et meubles), C=suite (reperage sans et avec lampe, poursuite, abri du poste, abandon, vitesse, capture d'un joueur immobile), C=fuite (joueur a pied poursuivi dans chaque salle : il s'echappe), C=garde (prologue, caches, pause, epilogue, reglages Night1 : aucun mouvement). Lecture seule.
import unreal as u,time,os,math,traceback
G=u.GameplayStatics;level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.UnrealEditorSubsystem);SY=u.get_default_object(u.SystemLibrary);C=os.environ.get('C','marche')
assert level.load_level('/Game/Maps/L_Night1_3D');level.editor_request_begin_play();start=time.monotonic();st={'bad':[]}
def end():level.editor_request_end_play();u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def ck(ok,w):
    print('LK ok  ' if ok else 'LK BAD',w)
    if not ok:st['bad'].append(w)
SALLE=dict(B1=(0,0),B2=(1200,0),B3=(2400,0),B4=(2400,1200),B5=(1200,1200),B6=(0,1200))
def run(world,gm,gs):
    P=gs.get_editor_property;M=gm.get_editor_property;now=lambda:G.get_time_seconds(world);pawn=G.get_player_pawn(world,0)
    I={a.get_actor_label().replace('Infecte_',''):a for a in G.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/BP_Infecte.BP_Infecte_C'))};Q=lambda n,v:I[n].get_editor_property(v)
    pos=lambda n:I[n].get_actor_location();pl=lambda:pawn.get_actor_location();dist=lambda n:math.hypot(pos(n).x-pl().x,pos(n).y-pl().y);vis=lambda n:not I[n].get_editor_property('hidden')
    def wait(s):
        t=now()
        while now()-t<s:yield 0
    def at(x,y):pawn.set_actor_location(u.Vector(x,y,92),False,True)
    DB=lambda n,v:SY.call_method('SetDoublePropertyByName',(gm,n,v))
    def inf(x,L=range(1,7)):
        for k in L:SY.call_method('SetIntPropertyByName',(gs,'B%dInfection'%k,x))
        gs.call_method('NotifyStateChanged',())
    def dedans(n):x,y=SALLE[Q(n,'ZoneId')];p=pos(n);return x+129<=p.x<=x+1071 and y+129<=p.y<=y+1071
    def mur(n):   # corps de 20 cm de rayon, de 30 a 150 cm du sol, contre tout ce qui arrete la vue
        p=pos(n);r=u.SystemLibrary.capsule_trace_single(world,u.Vector(p.x,p.y,90),u.Vector(p.x,p.y,90.5),20,60,u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],u.DrawDebugTrace.NONE,True)
        return r.to_tuple()[9].get_actor_label() if r and r.to_tuple()[9] else ('?' if r else '')
    DB('SpreadProbability',0.0)
    if C=='garde':
        a={n:pos(n) for n in I};yield from wait(3);ck(all((pos(n)-a[n]).length()<1 for n in I if not vis(n) or Q(n,'Explo')),'avant la nuit : les caches ne bougent pas');ck(not any(vis(n) for n in I if Q(n,'Explo')),'avant la nuit : les cinq nouveaux sont caches')
    gm.call_method('BeginShift',(False,));yield from wait(.5)
    print('LK debut de nuit, visibles',sorted(n for n in I if vis(n)),'infections',[P('B%dInfection'%k) for k in range(1,7)])
    if C=='marche':
        ck(len(I)==13 and sum(map(vis,I))==5,'treize infectes, cinq visibles au debut');inf(3);at(420,430);yield 5;ck(all(map(vis,I)),'tous presents a l infection 3');T={n:0. for n in I};last={n:pos(n) for n in I};bad={};hors=set();G.set_global_time_dilation(world,1.5);t=now();vmax=0;tl=now()
        while now()-t<40:
            dt=now()-tl;tl=now()
            for n in I:
                p=pos(n);d=(p-last[n]).length();T[n]+=d;last[n]=p
                if dt>.004:vmax=max(vmax,d/dt)
                if not dedans(n):hors.add(n)
                m=mur(n)
                if m:bad.setdefault(n,{}).setdefault(m,[round(p.x),round(p.y),0]);bad[n][m][2]+=1
            yield 0
        print('LK chemin en 40 s',{n:round(v) for n,v in sorted(T.items())},'vitesse max',round(vmax));ck(min(T.values())>350,'chacun a marche au moins 3,5 m');ck(max(math.hypot(pos(n).x-Q(n,'Maison').x,pos(n).y-Q(n,'Maison').y) for n in I)<520,'reste autour de son point')
        G.set_global_time_dilation(world,1.0)   # les jambes marchent vraiment : le pied avance et recule sous le corps, et se pose
        for n,vm in(('B6_Entree',70),('B2_Zombie',70),('B6_Entree',250)):
            m=I[n].get_component_by_class(u.SkeletalMeshComponent);m.set_editor_property('visibility_based_anim_tick_option',u.VisibilityBasedAnimTickOption.ALWAYS_TICK_POSE_AND_REFRESH_BONES);DB('WanderSpeed',float(vm));R=[];t=now()
            while now()-t<14 and len(R)<260:
                if Q(n,'Vit')>.85*vm:f=m.get_socket_location('foot_l');p=pos(n);w=I[n].get_actor_forward_vector();R.append((now(),(f.x-p.x)*w.x+(f.y-p.y)*w.y,f.z,f))
                yield 0
            am=max(r[1] for r in R)-min(r[1] for r in R);k=[(b[3]-a_[3]).length()/(b[0]-a_[0]) for a_,b in zip(R,R[1:]) if 0<b[0]-a_[0]<.05];k.sort();zb=sorted(r[2] for r in R)[len(R)*3//10];ap=sorted((b[1]-a_[1])/(b[0]-a_[0]) for a_,b in zip(R,R[1:]) if 0<b[0]-a_[0]<.05 and b[2]<=zb and a_[2]<=zb);print('LK appui, vitesse du pied sous le corps',[round(ap[len(ap)*i//10]) for i in(1,3,5,7,9)]);print('LK pied',n,'a',vm,'cm/s : amplitude',round(am),'cm, hauteur',round(max(r[2] for r in R)-min(r[2] for r in R)),'cm, vitesse au sol la plus basse',round(k[len(k)//10]),'cm/s sur',len(R),'images')
            ap=-ap[len(ap)//2];ck(.65*vm<ap<1.35*vm,'%s a %d cm/s : le pied pose suit le sol (%d cm/s)'%(n,vm,ap))
            ck(am>25,'%s : les jambes marchent (%d cm)'%(n,am))
        ck(not hors,'personne ne quitte sa salle %s'%sorted(hors));ck(not bad,'personne dans un mur ou un meuble %s'%bad);ck(P('CaughtCount')==0,'aucune capture au poste');ck(vmax<130,'pas de saut')
    if C=='suite':
        inf(0);inf(1,[2]);n='B2_Foyer';h=Q(n,'Maison');gm.call_method('TakeLamp',());yield from wait(.3)
        for lampe,d,veut in((0,600,False),(0,420,False),(1,380,True),(0,380,False),(0,300,True)):
            at(420,430);yield from wait(3.2)
            if P('LampOn')!=bool(lampe):gm.call_method('ToggleLamp',())
            p=pos(n);at(max(1330,p.x-d),p.y);D=dist(n);yield from wait(.35);ck(Q(n,'Chasse')==veut,'lampe %s, a %d cm : poursuite %s'%(bool(lampe),D,Q(n,'Chasse')))
        at(420,430);yield from wait(.4);ck(not Q(n,'Chasse'),'joueur sorti de la salle : poursuite abandonnee');yield from wait(4)
        gm.call_method('ToggleLamp',()) if not P('LampOn') else None;p=pos(n);at(p.x-380,p.y-20);yield from wait(.5);a=pos(n);t=now();yield from wait(.4);v=(pos(n)-a).length()/(now()-t);d=dist(n);ck(200<v<275,'vitesse de poursuite %d cm/s'%v)
        t=now();ch=I[n].get_component_by_class(u.AudioComponent).get_editor_property('volume_multiplier')
        while not P('Caught') and now()-t<4:yield 0
        ck(P('Caught') and P('CaughtCount')==1,'joueur immobile : attrape en %.1f s de plus'%(now()-t));yield from wait(2.4);ck(not P('Caught') and not Q(n,'Chasse'),'reprise au poste : poursuite finie')
        yield from wait(6.5);inf(3,[1]);yield from wait(6);ck(P('CaughtCount')==1 and not Q('B1','Chasse'),'abri du poste : l infecte de B1 ne vient pas')
        b=pos('B1');at(b.x-250 if b.x>500 else b.x+250,b.y+40);yield from wait(.4);print('LK B1 a',round(dist('B1')),'poursuit',Q('B1','Chasse'));at(420,430);t=now();yield from wait(5);ck(not Q('B1','Chasse') and P('CaughtCount')==1,'retour au poste : B1 abandonne')
    if C=='fuite':
        if os.environ.get('VIT'):DB('ChaseSpeed',float(os.environ['VIT']))   # essai d'une autre vitesse, en memoire
        PORTE=dict(B1=[(600,600),(1340,600)],B2=[(1500,600),(2300,600),(2520,600)],B3=[(2700,600),(2280,600)],B4=[(2850,1700),(2500,1800),(2280,1800)],B5=[(1500,1800),(1080,1800)],B6=[(900,1800),(1330,1800)]);R={}
        for z,ch in PORTE.items():
            
            for n in[k for k in I if Q(k,'ZoneId')==z]:
                for k,a in I.items():SY.call_method('SetIntPropertyByName',(a,'Seuil',0 if k==n else 9))   # un seul infecte a la fois, sans toucher a l infection ni aux survivants
                gs.call_method('NotifyStateChanged',());at(420,430);yield from wait(1.5);DB('CatchSafeUntil',0.0);c=P('CaughtCount');p=pos(n);E=[(1500,600),(1060,600)] if z=='B2' and p.x>1800 else ch;x,y=E[0];d=math.hypot(x-p.x,y-p.y);k=min(1,260/max(d,1));at(p.x+(x-p.x)*k,p.y+(y-p.y)*k);yield from wait(.5);vu=Q(n,'Chasse');t=now();ok=True   # repere a 2,6 m, une demi-seconde de surprise
                for x,y in E:
                    while True:
                        q=pl();v=u.Vector(x-q.x,y-q.y,0)
                        if v.length()<50 or P('Caught') or now()-t>10:break
                        v.normalize();pawn.add_movement_input(v,1.0);yield 0
                R[n]=(vu,P('CaughtCount')==c and P('PlayerZoneId')!=int(z[1]),round(now()-t,1),P('PlayerZoneId'));yield from wait(.3)
                while P('Caught'):yield 0
        print('LK fuites (repere, echappe, s, zone)',R);ck(not P('Finished'),'la nuit est toujours en cours');ck(sum(v[0] for v in R.values())==13,'reperes : %d sur 13'%sum(v[0] for v in R.values()));ck(sum(v[1] for v in R.values())==13,'echappes a pied, sans courir : %d sur 13'%sum(v[1] for v in R.values()))
    if C=='garde':
        def fixe(w,s=2):
            a={n:pos(n) for n in I};yield from wait(s);m=max((pos(n)-a[n]).length() for n in I);ck(m<1,'%s : aucun mouvement (%.1f cm)'%(w,m))
        c=[n for n in I if not vis(n)];a={n:pos(n) for n in c};yield from wait(3);ck(c and all((pos(n)-a[n]).length()<1 for n in c),'caches : %d immobiles'%len(c))
        inf(3);yield from wait(1);a={n:pos(n) for n in I};G.set_game_paused(world,True);t=time.monotonic()
        while time.monotonic()-t<1:yield 0
        ck(all((pos(n)-a[n]).length()<1 for n in I),'pause : aucun mouvement');G.set_game_paused(world,False);yield 3
        SB=lambda o,n,v:SY.call_method('SetBoolPropertyByName',(o,n,v))
        SB(gm,'ExploMode',False);SB(gs,'ExploActive',False);gs.call_method('NotifyStateChanged',());yield 5;ck(sum(map(vis,I))==8 and not any(vis(n) for n in I if Q(n,'Explo')),'reglages Night1 : les huit d origine seulement');yield from fixe('reglages Night1')
        SB(gm,'ExploMode',True);SB(gs,'ExploActive',True);SY.call_method('SetIntPropertyByName',(gs,'SeqState',4));gs.call_method('NotifyStateChanged',());yield 5;ck(not any(map(vis,I)),'epilogue : tous caches');yield from fixe('epilogue')
def tick(dt):
    try:
        if time.monotonic()-start>100:raise RuntimeError('timeout')
        w=ed.get_game_world()
        if not w:return
        gm,gs=G.get_game_mode(w),G.get_game_state(w)
        if not gs or not gs.get_editor_property('Ready'):return
        if 'g' not in st:st.update(g=run(w,gm,gs),n=30)
        if st['n']>0:st['n']-=1;return
        st['n']=next(st['g'])or 0;return
    except StopIteration:print('LK','PASS' if not st['bad'] else 'FAIL','mobiles',C,st['bad'])
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '))
    end()
u.EditorPythonScripting.set_keep_python_script_alive(True);h=u.register_slate_post_tick_callback(tick)
