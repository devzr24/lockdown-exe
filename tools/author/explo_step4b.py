import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
from rescue_rules import group
S_='/Game/Data/S_Group.S_Group'
def snd2d(g,path,pitch=1.0):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(n,'Sound',path);val(n,'PitchMultiplier',pitch);return n
def hint(g,text,secs=5.0):return [ss(g,'HintText',text),notify(g),timer(g,'ClearHint',secs)]
def parts2(g,var):
    b=paste(g,'BreakStruct','StructType="'+S_+'"');put(b,'S_Group',sv(g,var))
    return {str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
def changed2(g,var,status):
    d=parts2(g,var);d['Status']='NewEnumerator'+str(status);return ss(g,var,group(g,d))
def status2(g,var,i):return calc(g,'EqualEqual_ByteByte',A=parts2(g,var)['Status'],B=str(i))
# ---- 1. GM : PowerExit ouvre aussi la porte logique de RequestMove (ExitOpenSeconds = 0)
g=graph(gm,'PowerExit')
if not any(n.get_node_title()=='Set ExitOpenSeconds' for n in g.list_all_nodes()):
    first=next(n for n in g.list_all_nodes() if n.get_node_title()=='Set ExitPowered')
    pre=inp(first,'execute').list_connected_pins()[0];inp(first,'execute').break_pin_links()
    a=gset(g,'ExitOpenSeconds','0');link(pre,inp(a,'execute'));link(out(a,'then'),inp(first,'execute'))
    print('LK PowerExit: ExitOpenSeconds=0')
# ---- 2. GM : UpdateArrived
if not B.find_graph(gm,'UpdateArrived'):func(gm,'UpdateArrived')
g,e=fresh('UpdateArrived')
n1=calc(g,'SelectInt',A=parts2(g,'Group')['Size'],B='0',bPickA=status2(g,'Group',3))
n2=calc(g,'SelectInt',A=parts2(g,'SecondGroup')['Size'],B='0',bPickA=status2(g,'SecondGroup',3))
go(g,e,[ss(g,'ArrivedCount',calc(g,'Add_IntInt',A=n1,B=n2)),notify(g)]);layout(g,e)
save(gm);assert B.compile_blueprint(gm);save(gm)
# ResolveGroup : mise a jour apres ResolveG2 (idempotent)
g=graph(gm,'ResolveGroup')
if not any(n.get_node_title()=='UpdateArrived' for n in g.list_all_nodes()):
    r2=next(n for n in g.list_all_nodes() if n.get_node_title()=='ResolveG2')
    nxt=out(r2,'then').list_connected_pins()[0];out(r2,'then').break_pin_links()
    ua=selfcall(g,'UpdateArrived');link(out(r2,'then'),inp(ua,'execute'));link(out(ua,'then'),nxt);print('LK ResolveGroup: UpdateArrived')
save(gm)
# ---- 3. GM : RequestLocalSend(GroupId:string)->Result  0 refuse,1 envoye,2 deja traite,3 sas ferme
if not B.find_graph(gm,'RequestLocalSend'):
    f=func(gm,'RequestLocalSend');f.add_graph_input_parameter('GroupId',Bt('string'),'');f.add_graph_output_parameter('Result',Bt('int'));save(gm)
g=graph(gm,'RequestLocalSend');e=entry(g)
res=next(n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_FunctionResult')
for n in list(g.list_all_nodes()):
    if n not in (e,res):g.remove_nodes([n])
inp(res,'execute').break_pin_links()
fin=lambda n:link(out(n,'then'),inp(res,'execute'))
s0=seq(e,gset(g,'ExitResult','0'))
ok=branch(g,both(g,both(g,gval(g,'ExploMode'),sv(g,'Ready')),not_(g,sv(g,'Finished'))));seq(s0,ok)
link(out(ok,'else'),inp(res,'execute'))
pick=branch(g,strcall(g,'EqualEqual_StrStr',A=src(e,'GroupId'),B='G1'));seq(ok,pick)
for var,wait,lab,frm in (('Group','G1Waiting','G1','then'),('SecondGroup','G2Waiting','G2','else')):
    el=branch(g,both(g,status2(g,var,0),not_(g,sv(g,wait))));seq(pick,el,frm)
    d=go(g,el,[gset(g,'ExitResult','2')]+hint(g,lab+' · Déjà pris en charge.'),'else');fin(d)
    op=branch(g,both(g,sv(g,'ExitPowered'),not_(g,sv(g,'ExitDoorLocked'))));seq(el,op)
    cl=go(g,op,[gset(g,'ExitResult','3'),ss(g,'RadioMessage',lab+' · Sas B4 fermé : attente.')]+hint(g,'Le sas B4 est fermé. Remets-le en service, puis reviens.'),'else');fin(cl)
    sd=go(g,op,[changed2(g,var,1),ss(g,wait,'true'),ss(g,'RadioMessage',lab+' · Reçu, on se dirige vers le sas.')]+hint(g,lab+' · En route vers le sas.')+[snd2d(g,'/Game/Audio/SFX_DoorRelay.SFX_DoorRelay',1.1),selfcall(g,'ResolveGroup'),selfcall(g,'UpdateArrived'),gset(g,'ExitResult','1')])
    fin(sd)
put(res,'Result',gval(g,'ExitResult'));layout(g,e);save(gm)
assert B.compile_blueprint(gm);save(gm);print('LK GM compile ok')
# ---- 4. BP_RescuePoint (GroupId) et BP_ExitCounter
def make_panel(name,txt_loc,size,color):
    b=newbp(name);c=Ctx(b)
    n=0
    for pth in sorted(A.list_assets('/Game/LOCKDOWN/Environment/Props/Switchboard',True,False)):
        m=u.load_asset(pth)
        if isinstance(m,u.StaticMesh):
            k=c.comp(u.StaticMeshComponent,'P%d'%n);n+=1;k.set_editor_property('static_mesh',m);k.set_editor_property('relative_scale3d',V(0.16,0.16,0.16));k.set_collision_profile_name('NoCollision')
    hit=c.comp(u.BoxComponent,'Hit');hit.set_editor_property('box_extent',V(30,10,34));hit.set_editor_property('relative_location',V(0,-4,0))
    hit.set_collision_enabled(u.CollisionEnabled.QUERY_ONLY);hit.set_collision_response_to_all_channels(u.CollisionResponseType.ECR_IGNORE);hit.set_collision_response_to_channel(u.CollisionChannel.ECC_VISIBILITY,u.CollisionResponseType.ECR_BLOCK)
    txtcomp(c,'Label',txt_loc,u.Rotator(0,0,-90),size,color)
    lt=c.comp(u.PointLightComponent,'Voyant');lt.set_editor_property('relative_location',V(0,-30,25));lt.set_editor_property('intensity',300.0);lt.set_editor_property('attenuation_radius',240.0);lt.set_editor_property('cast_shadows',False);lt.set_editor_property('light_color',u.Color(255,60,40,255))
    basics(b);return b
cat=lambda g,a,x:strcall(g,'Concat_StrStr',A=a,B=x)
rp=make_panel('BP_RescuePoint',V(0,-14,-27),5.5,u.Color(255,255,200,255))
assert graph(rp).add_member_variable('GroupId',Bt('string'),'G1');B.set_blueprint_variable_instance_editable(rp,'GroupId',True)
for nm in ('Refresh','Interact'):func(rp,nm)
save(rp)
g=graph(rp,'Refresh');clean(g);e=entry(g)
txt=calc(g,'SelectString',A=cat(g,gval(g,'GroupId'),' · E : ENVOYER VERS LE SAS'),B=cat(g,gval(g,'GroupId'),' · SAS B4 HORS TENSION'),bPickA=sv(g,'ExitPowered'))
s1=settext(g,'Label',txt);seq(e,s1)
b1=branch(g,sv(g,'ExitPowered'));seq(s1,b1)
go(g,b1,[lightcolor(g,'Voyant',('0.2','1.0','0.35'))]);go(g,b1,[lightcolor(g,'Voyant',('1.0','0.15','0.1'))],'else');layout(g,e)
g=graph(rp,'Interact');clean(g);e=entry(g)
rq=call(g,yfunc(gm,'RequestLocalSend'));put(rq,'self',gval(g,'Rules'));put(rq,'GroupId',gval(g,'GroupId'));seq(e,rq)
d1=branch(g,calc(g,'NotEqual_IntInt',A=src(rq,'Result'),B='1'));seq(rq,d1)
go(g,d1,[snd(g,'/Game/LOCKDOWN/Audio/UI/SW_UI_Denied.SW_UI_Denied')]);go(g,d1,[snd(g,'/Game/LOCKDOWN/Audio/Doors/SW_Lever_Pull.SW_Lever_Pull',0.8)],'else')
layout(g,e);save(rp);eventgraph(rp,'rescue')
ec=make_panel('BP_ExitCounter',V(0,-14,-27),9.0,u.Color(120,255,150,255))
func(ec,'Refresh');save(ec)
g=graph(ec,'Refresh');clean(g);e=entry(g)
txt=cat(g,'SAUVÉS · ',cat(g,strcall(g,'Conv_IntToString',InInt=sv(g,'ArrivedCount')),' / 5'))
s1=settext(g,'Label',txt);seq(e,s1);layout(g,e);save(ec);eventgraph(ec,'counter')
for b_ in (rp,ec):assert B.compile_blueprint(b_);save(b_)
print('LK BP_RescuePoint, BP_ExitCounter ok')
# ---- 5. pawn : maillon BP_RescuePoint apres BP_ExitPanel
fp=u.load_asset('/Game/Blueprints/BP_FPPawn');g=graph(fp,'PointerPress')
casts=[n for n in g.list_all_nodes() if n.get_node_title().startswith('Cast To BP_')]
if not any('BP_RescuePoint' in n.get_node_title() for n in casts):
    last=next(n for n in casts if 'BP_ExitPanel' in n.get_node_title())
    cast1=next(n for n in casts if 'BP_DoorLever' in n.get_node_title())
    objpin=inp(cast1,'Object').list_connected_pins()[0]
    pf=out(last,'CastFailed');targets=pf.list_connected_pins();pf.break_pin_links()
    cs=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%rp.generated_class().get_path_name())
    link(objpin,inp(cs,'Object'));link(pf,inp(cs,'execute'))
    ia=call(g,yfunc(rp,'Interact'));asn=[str(p.get_pin_name()) for p in cs.list_output_pins() if str(p.get_pin_name()).startswith('As')][0]
    put(ia,'self',src(cs,asn));seq(cs,ia);seq(ia,gset(g,'LeverHandled','true'))
    for t in targets:link(out(cs,'CastFailed'),t)
assert B.compile_blueprint(fp);save(fp);print('LK pawn ok')
# ---- 6. niveau
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
for a in list(ea.get_all_level_actors()):
    if a.get_actor_label() in ('Ordre_G1_B3','Ordre_G2_B5','Compteur_B4'):ea.destroy_actor(a)
def put_actor(path,label,loc,yaw,**props):
    a=ea.spawn_actor_from_class(u.load_class(None,path),V(*loc));a.set_actor_label(label);a.set_actor_rotation(u.Rotator(0,0,yaw),False)
    for k,v in props.items():a.set_editor_property(k,v)
    a.set_folder_path('Objets');print('LK place',label,a.get_actor_location());return a
put_actor('/Game/Blueprints/BP_RescuePoint.BP_RescuePoint_C','Ordre_G1_B3',(3140,680,115),0,GroupId='G1')
put_actor('/Game/Blueprints/BP_RescuePoint.BP_RescuePoint_C','Ordre_G2_B5',(1830,1980,115),0,GroupId='G2')
put_actor('/Game/Blueprints/BP_ExitCounter.BP_ExitCounter_C','Compteur_B4',(3490,1700,180),90)
ls.save_current_level();print('LK step4b OK')
u.SystemLibrary.quit_editor()
