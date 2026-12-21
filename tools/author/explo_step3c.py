import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
# ================= BP_ExitPanel : deux modes (PAY, MANUAL), meme classe
b=newbp('BP_ExitPanel');c=Ctx(b)
n=0
for pth in sorted(A.list_assets('/Game/LOCKDOWN/Environment/Props/Switchboard',True,False)):
    m=u.load_asset(pth)
    if isinstance(m,u.StaticMesh):
        k=c.comp(u.StaticMeshComponent,'P%d'%n);n+=1;k.set_editor_property('static_mesh',m);k.set_editor_property('relative_scale3d',V(0.3,0.3,0.3));k.set_collision_profile_name('NoCollision')
hit=c.comp(u.BoxComponent,'Hit');hit.set_editor_property('box_extent',V(32,10,38));hit.set_editor_property('relative_location',V(0,-4,0))
hit.set_collision_enabled(u.CollisionEnabled.QUERY_ONLY);hit.set_collision_response_to_all_channels(u.CollisionResponseType.ECR_IGNORE);hit.set_collision_response_to_channel(u.CollisionChannel.ECC_VISIBILITY,u.CollisionResponseType.ECR_BLOCK)
txtcomp(c,'Label',V(0,-14,-48),u.Rotator(0,0,-90),4.5,u.Color(235,235,235,255))
lt=c.comp(u.PointLightComponent,'Voyant');lt.set_editor_property('relative_location',V(0,-30,25));lt.set_editor_property('intensity',350.0);lt.set_editor_property('attenuation_radius',260.0);lt.set_editor_property('cast_shadows',False);lt.set_editor_property('light_color',u.Color(255,60,40,255))
basics(b);g=graph(b)
assert g.add_member_variable('Mode',Bt('string'),'PAY');B.set_blueprint_variable_instance_editable(b,'Mode',True)
for nm in ('Refresh','Interact'):func(b,nm)
save(b)
g=graph(b,'Refresh');clean(g);e=entry(g)
cat=lambda a,x:strcall(g,'Concat_StrStr',A=a,B=x)
istr=lambda v:strcall(g,'Conv_IntToString',InInt=calc(g,'Round',A=v))
def rules(name):
    n=getv(g,name,gm);put(n,'self',gval(g,'Rules'));return src(n,name)
powered=sv(g,'ExitPowered');running=calc(g,'Greater_DoubleDouble',A=sv(g,'ManualExitRemaining'),B='0')
ispay=strcall(g,'EqualEqual_StrStr',A=gval(g,'Mode'),B='PAY')
pay_txt=calc(g,'SelectString',A='SAS B4 · EN SERVICE',B=cat('SAS B4 · HORS TENSION · E : ALIMENTER (-',cat(istr(rules('RestoreExitCost')),')')),bPickA=powered)
man_idle=cat('E : COMMANDE MANUELLE (',cat(istr(rules('ManualExitSeconds')),' s · gratuite)'))
man_run=cat('COMMANDE MANUELLE · ',cat(istr(sv(g,'ManualExitRemaining')),' s · E : ANNULER'))
man_txt=calc(g,'SelectString',A='SAS B4 · EN SERVICE',B=calc(g,'SelectString',A=man_run,B=man_idle,bPickA=running),bPickA=powered)
txt=calc(g,'SelectString',A=pay_txt,B=man_txt,bPickA=ispay)
s1=settext(g,'Label',txt);seq(e,s1)
b1=branch(g,powered);seq(s1,b1)
go(g,b1,[lightcolor(g,'Voyant',('0.2','1.0','0.35'))])
b2=branch(g,running);seq(b1,b2,'else')
go(g,b2,[lightcolor(g,'Voyant',('1.0','0.6','0.1'))]);go(g,b2,[lightcolor(g,'Voyant',('1.0','0.15','0.1'))],'else')
layout(g,e)
g=graph(b,'Interact');clean(g);e=entry(g)
bm=branch(g,strcall(g,'EqualEqual_StrStr',A=gval(g,'Mode'),B='PAY'));seq(e,bm)
rq=call(g,yfunc(gm,'RestoreExit'));put(rq,'self',gval(g,'Rules'));seq(bm,rq)
d1=branch(g,calc(g,'NotEqual_IntInt',A=src(rq,'Result'),B='1'));seq(rq,d1)
go(g,d1,[snd(g,'/Game/LOCKDOWN/Audio/UI/SW_UI_Denied.SW_UI_Denied')])
mq=call(g,yfunc(gm,'BeginManualExit'));put(mq,'self',gval(g,'Rules'));seq(bm,mq,'else')
d2=branch(g,calc(g,'EqualEqual_IntInt',A=src(mq,'Result'),B='0'));seq(mq,d2)
go(g,d2,[snd(g,'/Game/LOCKDOWN/Audio/UI/SW_UI_Denied.SW_UI_Denied')])
go(g,d2,[snd(g,'/Game/LOCKDOWN/Audio/Doors/SW_Lever_Pull.SW_Lever_Pull',0.8)],'else')
layout(g,e);save(b)
eventgraph(b,'panel');print('LK BP_ExitPanel done')
# ================= BP_FPPawn : maillon de visee apres BP_Pickup
fp=u.load_asset('/Game/Blueprints/BP_FPPawn');g=graph(fp,'PointerPress')
casts=[n for n in g.list_all_nodes() if n.get_node_title().startswith('Cast To BP_')]
if not any('BP_ExitPanel' in n.get_node_title() for n in casts):
    last=next(n for n in casts if 'BP_Pickup' in n.get_node_title())
    cast1=next(n for n in casts if 'BP_DoorLever' in n.get_node_title())
    objpin=inp(cast1,'Object').list_connected_pins()[0]
    pf=out(last,'CastFailed');targets=pf.list_connected_pins();pf.break_pin_links()
    cs=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%b.generated_class().get_path_name())
    link(objpin,inp(cs,'Object'));link(pf,inp(cs,'execute'))
    ia=call(g,yfunc(b,'Interact'));asn=[str(p.get_pin_name()) for p in cs.list_output_pins() if str(p.get_pin_name()).startswith('As')][0]
    put(ia,'self',src(cs,asn));seq(cs,ia);seq(ia,gset(g,'LeverHandled','true'))
    for t in targets:link(out(cs,'CastFailed'),t)
assert B.compile_blueprint(fp);save(fp);print('LK pawn ok',[n.get_node_title() for n in g.list_all_nodes() if n.get_node_title().startswith('Cast To')])
# ================= niveau : deux panneaux et le levier B3 de la porte B2-B3
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
for a in list(ea.get_all_level_actors()):
    if a.get_actor_label() in ('Panneau_Sas_Payer','Panneau_Sas_Manuel','Levier_B2-B3_cote_B3'):ea.destroy_actor(a)
cls=u.load_class(None,'/Game/Blueprints/BP_ExitPanel.BP_ExitPanel_C')
for label,mode,x in (('Panneau_Sas_Payer','PAY',2745),('Panneau_Sas_Manuel','MANUAL',2830)):
    a=ea.spawn_actor_from_class(cls,V(x,1160,140));a.set_actor_label(label);a.set_actor_rotation(u.Rotator(0,0,0),False);a.set_editor_property('Mode',mode);a.set_folder_path('Objets')
src_l=next(a for a in ea.get_all_level_actors() if a.get_actor_label()=='Levier_B2-B3')
lc=src_l.get_actor_location();lr=src_l.get_actor_rotation()
print('LK levier B2-B3',lc,lr,'DoorId',src_l.get_editor_property('DoorId'),'DoorName',src_l.get_editor_property('DoorName'))
nl=ea.spawn_actor_from_class(src_l.get_class(),V(4800-lc.x,lc.y,lc.z));nl.set_actor_label('Levier_B2-B3_cote_B3');nl.set_actor_rotation(u.Rotator(lr.roll,lr.pitch,lr.yaw+180),False)
nl.set_editor_property('DoorId',src_l.get_editor_property('DoorId'));nl.set_editor_property('DoorName',src_l.get_editor_property('DoorName'));nl.set_folder_path('Objets')
print('LK levier B3 en',nl.get_actor_location(),nl.get_actor_rotation())
ls.save_current_level();print('LK step3c placed')
u.SystemLibrary.quit_editor()
