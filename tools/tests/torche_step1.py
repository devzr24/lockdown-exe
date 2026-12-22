# Lampe a ramasser, etape 1 : GS.HasLamp, GM.TakeLamp ; ToggleLamp exige la lampe ; objectif du couloir ; GI.HasLamp garde la lampe dans la session (Rejouer). Couloir jamais propose (hors Exploration, sans repere, BeginShift direct) : lampe donnee. A lancer sur une copie. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from actors import Bt
from ui import add
gi=u.load_asset('/Game/Blueprints/GI_Lockdown')
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
assert 'HasLamp' not in map(str,B.list_member_variable_names(gs,False)),'deja applique'
assert graph(gs).add_member_variable('HasLamp',Bt('bool'),'false');assert B.compile_blueprint(gs);save(gs)
add(gi,'HasLamp',Bt('bool'));save(gi)
def cast_gi(g):
    k=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%gi.generated_class().get_path_name());put(k,'Object',src(call(g,'/Script/Engine.GameplayStatics:GetGameInstance'),'ReturnValue'))
    return k,src(k,next(str(p.get_pin_name()) for p in k.list_output_pins() if str(p.get_pin_name()).startswith('As')))
clic=lambda g:'/Game/LOCKDOWN/Audio/UI/SW_UI_Click.SW_UI_Click'
def son(g,p):
    s=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(s,'Sound',clic(g));val(s,'VolumeMultiplier','0.8')
    val(s,'PitchMultiplier',p)
    return s
# 1. TakeLamp : une seule fois ; en etat 2, l'objectif suivant
func(gm,'TakeLamp');assert B.compile_blueprint(gm);g=graph(gm,'TakeLamp');e=entry(g)
b=seq(e,branch(g,both(g,sv(g,'Ready'),not_(g,sv(g,'HasLamp')))))
o=calc(g,'SelectString',A='Rejoindre le poste',B=sv(g,'SeqObjective'),bPickA=calc(g,'EqualEqual_IntInt',A=sv(g,'SeqState'),B='2'))
k,g_i=cast_gi(g);sg=setv(g,'HasLamp',gi);put(sg,'self',g_i);put(sg,'HasLamp','true')
go(g,b,[ss(g,'HasLamp','true'),ss(g,'SeqObjective',o),ss(g,'SeqSubtitle',calc(g,'SelectString',A='F · Allumer la lampe',B=sv(g,'SeqSubtitle'),bPickA=calc(g,'EqualEqual_IntInt',A=sv(g,'SeqState'),B='2'))),timer(g,'ClearSubtitle',gval(g,'SeqSubtitleSeconds')),notify(g),son(g,'0.8'),k,sg]);layout(g,e)
# 2. ToggleLamp : meme regle, plus HasLamp
g=graph(gm,'ToggleLamp');e=entry(g);br=e.find_then_pin().list_connected_pins()[0].get_owning_node();c=inp(br,'Condition');s0=c.list_connected_pins()[0];c.break_pin_links();o_=call(g,K+'BooleanAND');link(s0,inp(o_,'A'));put(o_,'B',sv(g,'HasLamp'));put(br,'Condition',src(o_,'ReturnValue'));layout(g,e)
# 3. objectif apres l'interphone
g=graph(gm,'SequenceEvent');n=[x for x in g.list_all_nodes() if x.get_node_title()=='Set SeqObjective' and 'Entrer et rejoindre' in str(inp(x,'SeqObjective').get_pin_value())];assert len(n)==1,len(n)
val(n[0],'SeqObjective','Prendre la lampe sur le banc, puis rejoindre le poste')
# 4. depart sans sentier : lampe deja prise dans la session, ou couloir jamais propose (sentier jamais joue)
g=graph(gm,'StartPrologue');n=next(x for x in g.list_all_nodes() if x.get_node_title()=='Set SeqState' and str(inp(x,'SeqState').get_pin_value())=='3')
sn=next(x for x in g.list_all_nodes() if x.get_node_title()=='Get PrologueSeen');gi_=inp(sn,'self').list_connected_pins()[0];hl=getv(g,'HasLamp',gi);link(gi_,inp(hl,'self'))
before(g,n,[ss(g,'HasLamp',calc(g,'BooleanOR',A=src(hl,'HasLamp'),B=not_(g,src(sn,'PrologueSeen'))))]);layout(g,entry(g))
# 5. BeginShift sans passer par le briefing (essais) : lampe donnee, avant la remise a zero de SeqState ; puis l'etat est garde pour « Rejouer »
g=graph(gm,'BeginShift');w=next(x for x in g.list_all_nodes() if x.get_node_title()=='Set SeqState')
before(g,w,[ss(g,'HasLamp',calc(g,'BooleanOR',A=sv(g,'HasLamp'),B=calc(g,'NotEqual_IntInt',A=sv(g,'SeqState'),B='3')))])
n=by(g,'Set PrologueSeen');gi_=inp(n,'self').list_connected_pins()[0];t=n.find_then_pin();z=t.list_connected_pins()[0];t.break_pin_links()
k=setv(g,'HasLamp',gi);link(gi_,inp(k,'self'));put(k,'HasLamp',sv(g,'HasLamp'));seq(n,k);link(k.find_then_pin(),z);layout(g,entry(g))
x=entry(g);L_=[]
while x:
    L_.append(x.get_node_title().replace('\n',' '));p=x.find_then_pin();c=p.list_connected_pins() if p and p.is_valid() else [];x=c[0].get_owning_node() if c else None
print('LK BeginShift',L_[:14])
assert B.compile_blueprint(gm);save(gm);print('LK PASS torche_step1');u.SystemLibrary.quit_editor()
