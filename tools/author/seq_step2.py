# GM_Lockdown : epilogue jouable. ChooseEnding -> StartEpilogue ; la zone de la cour -> SequenceEvent -> FinishEpilogue.
# SeqState : 0 aucune, 4 marche vers la cour, 5 arrivee, 6 termine. NightEnd : heure reelle de fin, lue par le bilan.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from ui import add
from radio import strcall
T_=B.get_basic_type_by_name
for n in ('NightEnd','SeqFadeSeconds','SeqArriveSeconds'):add(gm,n,T_('real'))
for n in ('StartEpilogue','PlaceForEpilogue','SequenceEvent','FinishEpilogue'):
    if not B.find_graph(gm,n):
        f=func(gm,n)
        if n=='SequenceEvent':f.add_graph_input_parameter('Name',T_('string'),'')
save(gm)
def saved(g,var):
    b=paste(g,'BreakStruct','StructType="/Game/Data/S_Group.S_Group"');put(b,'S_Group',sv(g,var))
    p={str(x.get_pin_name()).split('_')[0]:src(b,str(x.get_pin_name())) for x in b.list_output_pins()}
    return calc(g,'SelectInt',A=p['Size'],B='0',bPickA=calc(g,'EqualEqual_ByteByte',A=p['Status'],B='3'))
def eqi(g,a,b):return calc(g,'EqualEqual_IntInt',A=a,B=b)
def radio_(g):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(n,'Sound','/Game/LOCKDOWN/Audio/UI/SW_Radio_Static.SW_Radio_Static');return n
# 1. StartEpilogue : le compte est celui du bilan (tailles des groupes au statut 3)
g,e=fresh('StartEpilogue')
cnt=ss(g,'RescuedCount',calc(g,'Add_IntInt',A=saved(g,'Group'),B=saved(g,'SecondGroup')));seq(e,cnt)
ok=branch(g,both(g,both(g,calc(g,'EqualEqual_ByteByte',A=sv(g,'ControlMode'),B='1'),calc(g,'Greater_IntInt',A=sv(g,'RescuedCount'),B='0')),calc(g,'Less_IntInt',A=sv(g,'SeqState'),B='4')));seq(cnt,ok)
far=branch(g,calc(g,'NotEqual_IntInt',A=sv(g,'PlayerZoneId'),B='3'))
go(g,ok,[ss(g,'SeqState','4'),ss(g,'ExitDoorLocked','false'),ss(g,'SeqSubtitle',''),ss(g,'SeqObjective','Rejoindre la cour par B4'),far])
go(g,far,[ss(g,'SeqFade','true'),timer(g,'PlaceForEpilogue',gval(g,'SeqFadeSeconds'))]);layout(g,e)
# 2. PlaceForEpilogue : pendant le noir, cote interieur du sas (acteur repere TargetPoint)
g,e=fresh('PlaceForEpilogue')
mk=call(g,'/Script/Engine.GameplayStatics:GetActorOfClass');val(mk,'ActorClass','/Script/Engine.TargetPoint')
def act(fn_):n=call(g,'/Script/Engine.Actor:'+fn_);put(n,'self',src(mk,'ReturnValue'));return src(n,'ReturnValue')
pw=src(call(g,'/Script/Engine.GameplayStatics:GetPlayerPawn'),'ReturnValue');ctl=src(call(g,'/Script/Engine.GameplayStatics:GetPlayerController'),'ReturnValue')
mv=call(g,'/Script/Engine.Actor:K2_SetActorLocationAndRotation');put(mv,'self',pw);put(mv,'NewLocation',act('K2_GetActorLocation'));put(mv,'NewRotation',act('K2_GetActorRotation'));val(mv,'bTeleport','true')
rt=call(g,'/Script/Engine.Controller:SetControlRotation');put(rt,'self',ctl);put(rt,'NewRotation',act('K2_GetActorRotation'))
va=call(g,'/Script/Engine.KismetSystemLibrary:IsValid');put(va,'Object',src(mk,'ReturnValue'));vb=branch(g,src(va,'ReturnValue'))
go(g,e,[mk,vb]);un=ss(g,'SeqFade','false');go(g,vb,[mv,rt,un,notify(g)]);seq(vb,un,'else');layout(g,e)
# 3. SequenceEvent : la cour, une seule fois (l'etat change aussitot), jamais pendant le fondu
g,e=fresh('SequenceEvent')
b1=branch(g,both(g,both(g,strcall(g,'EqualEqual_StrStr',A=src(e,'Name'),B='CourB4'),eqi(g,sv(g,'SeqState'),'4')),not_(g,sv(g,'SeqFade'))));seq(e,b1)
R='B4, ici la relève. '
line=calc(g,'SelectString',A=R+'Deux personnes prises en charge.',B=R+'Les survivants sont avec nous.',bPickA=eqi(g,sv(g,'RescuedCount'),'2'))
line=calc(g,'SelectString',A=R+'Trois personnes prises en charge.',B=line,bPickA=eqi(g,sv(g,'RescuedCount'),'3'))
line=calc(g,'SelectString',A=R+'Les cinq sont avec nous.',B=line,bPickA=eqi(g,sv(g,'RescuedCount'),'5'))
go(g,b1,[ss(g,'SeqState','5'),ss(g,'SeqObjective',''),ss(g,'SeqSubtitle',line),radio_(g),timer(g,'FinishEpilogue',gval(g,'SeqArriveSeconds')),notify(g)]);layout(g,e)
# 4. FinishEpilogue : rend la main au bilan
g,e=fresh('FinishEpilogue');b=branch(g,eqi(g,sv(g,'SeqState'),'5'));seq(e,b)
go(g,b,[ss(g,'SeqState','6'),ss(g,'SeqSubtitle',''),notify(g)]);layout(g,e)
# 5. ChooseEnding : l'epilogue demarre avant que le bilan soit notifie
g=graph(gm,'ChooseEnding')
if not any(n.get_node_title()=='StartEpilogue' for n in g.list_all_nodes()):
    ns=[n for n in g.list_all_nodes() if n.get_node_title()=='NotifyStateChanged'];assert len(ns)==2
    for n in ns:before(g,n,[selfcall(g,'StartEpilogue')])
    layout(g,entry(g))
# 6. Dawn : heure de fin
g=graph(gm,'Dawn')
if not any(n.get_node_title()=='Set NightEnd' for n in g.list_all_nodes()):
    before(g,by(g,'BillCameras'),[gset(g,'NightEnd',clock(g))]);layout(g,entry(g))
save(gm)
d=u.get_default_object(gm.generated_class())
for k,v in (('SeqFadeSeconds',.5),('SeqArriveSeconds',2.5)):d.set_editor_property(k,v)
assert A.save_loaded_asset(gm,False)
print('LK PASS seq_step2',d.get_editor_property('SeqArriveSeconds'));u.SystemLibrary.quit_editor()
