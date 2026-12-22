# GI_Lockdown.PrologueSeen (le sentier n'est joue qu'une fois par session) ; GM : StartPrologue, SequenceEvent etendu, ClearSubtitle, BeginShift clot le prologue.
# SeqState : 1 foret (porte fermee), 2 interphone valide, 3 briefing, puis 0 des BeginShift.
import os,sys
sys.path.insert(0,os.environ["LOCK_AUTHOR"])
from menu25 import *
from ui import add
from radio import strcall
T_=B.get_basic_type_by_name;gi=u.load_asset('/Game/Blueprints/GI_Lockdown')
add(gi,'PrologueSeen',T_('bool'));save(gi)
add(gm,'SeqSubtitleSeconds',T_('real'));add(gm,'SeqRadioDone',T_('bool'))
for n in ('StartPrologue','ClearSubtitle'):
    if not B.find_graph(gm,n):func(gm,n)
save(gm)
def eqi(g,a,b):return calc(g,'EqualEqual_IntInt',A=a,B=b)
def cast_gi(g):
    k=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%gi.generated_class().get_path_name());put(k,'Object',src(call(g,'/Script/Engine.GameplayStatics:GetGameInstance'),'ReturnValue'))
    return k,src(k,next(str(p.get_pin_name()) for p in k.list_output_pins() if str(p.get_pin_name()).startswith('As')))
def radio_(g):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(n,'Sound','/Game/LOCKDOWN/Audio/UI/SW_Radio_Static.SW_Radio_Static');return n
# 1. ClearSubtitle : ne touche pas l'epilogue
g,e=fresh('ClearSubtitle');b=branch(g,calc(g,'Less_IntInt',A=sv(g,'SeqState'),B='4'));seq(e,b);go(g,b,[ss(g,'SeqSubtitle',''),notify(g)]);layout(g,e)
# 2. StartPrologue : appele une fois par le PlayerController quand les ecrans existent. Foret si un repere existe et si elle n'a pas ete jouee ; sinon briefing direct.
g,e=fresh('StartPrologue')
ok=branch(g,both(g,sv(g,'Ready'),both(g,not_(g,sv(g,'ShiftStarted')),eqi(g,sv(g,'SeqState'),'0'))));seq(e,ok)
mk=call(g,'/Script/Engine.GameplayStatics:GetActorOfClass');val(mk,'ActorClass','/Game/Blueprints/BP_PrologueStart.BP_PrologueStart_C')
k,g_i=cast_gi(g);go(g,ok,[mk,k]);seen=getv(g,'PrologueSeen',gi);put(seen,'self',g_i)
va=call(g,'/Script/Engine.KismetSystemLibrary:IsValid');put(va,'Object',src(mk,'ReturnValue'))
w=branch(g,both(g,both(g,gval(g,'ExploMode'),src(va,'ReturnValue')),not_(g,src(seen,'PrologueSeen'))));seq(k,w)
go(g,w,[ss(g,'SeqState','3'),notify(g)],'else')
def act(f_):n=call(g,'/Script/Engine.Actor:'+f_);put(n,'self',src(mk,'ReturnValue'));return src(n,'ReturnValue')
mv=call(g,'/Script/Engine.Actor:K2_SetActorLocationAndRotation');put(mv,'self',src(call(g,'/Script/Engine.GameplayStatics:GetPlayerPawn'),'ReturnValue'));put(mv,'NewLocation',act('K2_GetActorLocation'));put(mv,'NewRotation',act('K2_GetActorRotation'));val(mv,'bTeleport','true')
rt=call(g,'/Script/Engine.Controller:SetControlRotation');put(rt,'self',src(call(g,'/Script/Engine.GameplayStatics:GetPlayerController'),'ReturnValue'));put(rt,'NewRotation',act('K2_GetActorRotation'))
go(g,w,[mv,rt,gset(g,'SeqRadioDone','false'),ss(g,'SeqSubtitle',''),ss(g,'SeqObjective','Suivre le sentier jusqu’à l’entrée B1'),ss(g,'SeqState','1'),notify(g)]);layout(g,e)
# 3. SequenceEvent : foret, interphone, poste
g=graph(gm,'SequenceEvent')
if not any(n.get_node_title()=='Set SeqRadioDone' for n in g.list_all_nodes()):
    e=entry(g);last=e.find_then_pin().list_connected_pins()[0].get_owning_node();nm=lambda s:strcall(g,'EqualEqual_StrStr',A=src(e,'Name'),B=s)
    say=lambda t:[ss(g,'SeqSubtitle',t),radio_(g),timer(g,'ClearSubtitle',gval(g,'SeqSubtitleSeconds')),notify(g)]
    r=branch(g,both(g,nm('RadioForet'),both(g,eqi(g,sv(g,'SeqState'),'1'),not_(g,gval(g,'SeqRadioDone')))));seq(last,r,'else')
    go(g,r,[gset(g,'SeqRadioDone','true')]+say('Vous m’entendez ? On est cinq dans l’aile. Le sas B4 est hors tension.'))
    i=branch(g,both(g,nm('Interphone'),eqi(g,sv(g,'SeqState'),'1')));seq(r,i,'else')
    go(g,i,[ss(g,'SeqState','2'),ss(g,'SeqObjective','Entrer et rejoindre le poste')]+say('Vous êtes à B1 ? Entrez. Le poste est au bout du couloir.'))
    p=branch(g,both(g,nm('Poste'),eqi(g,sv(g,'SeqState'),'2')));seq(i,p,'else')
    k,g_i=cast_gi(g);sn=setv(g,'PrologueSeen',gi);put(sn,'self',g_i);put(sn,'PrologueSeen','true')
    go(g,p,[ss(g,'SeqState','3'),ss(g,'SeqObjective',''),ss(g,'SeqSubtitle',''),k,sn,notify(g)]);layout(g,e)
# 4. BeginShift clot le prologue, meme appele directement
g=graph(gm,'BeginShift')
if not any(n.get_node_title()=='Set SeqState' for n in g.list_all_nodes()):
    before(g,by(g,'Set ShiftStarted'),[ss(g,'SeqState','0'),ss(g,'SeqObjective',''),ss(g,'SeqSubtitle','')]);layout(g,entry(g))
save(gm);u.get_default_object(gm.generated_class()).set_editor_property('SeqSubtitleSeconds',7.0);assert A.save_loaded_asset(gm,False)
print('LK PASS seq_step11');u.SystemLibrary.quit_editor()
