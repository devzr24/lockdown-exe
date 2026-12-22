# Attaque, etape 2 : BP_Infecte mesure sa distance au joueur (minuteur 0,1 s, sans Tick) et la signale au GameMode. Il ne decide rien. A lancer sur une copie, apres att_step1. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
b=u.load_asset('/Game/Blueprints/BP_Infecte');assert 'Guetter' not in map(str,B.list_graph_names(b)),'deja applique'
func(b,'Guetter');assert B.compile_blueprint(b);g=graph(b,'Guetter');e=entry(g)
p=src(call(g,'/Script/Engine.GameplayStatics:GetPlayerPawn'),'ReturnValue');ok=calc(g,'BooleanAND',A=gval(g,'Present'),B=src((lambda n:(put(n,'Object',p),n)[1])(call(g,SYS+'IsValid')),'ReturnValue'))
def xy(owner=None):
    n=call(g,'/Script/Engine.Actor:K2_GetActorLocation')
    if owner:put(n,'self',owner)
    return src(n,'ReturnValue')
br=seq(e,branch(g,ok))
def say(dist):
    n=call(g,yfunc(gm,'ReportInfected'));put(n,'self',gval(g,'Rules'));put(n,'Who',selfpin(g));put(n,'Distance',dist);return n
seq(br,say(calc(g,'Vector_Distance2D',V1=xy(),V2=xy(p))));seq(br,say('99999.0'),'else');layout(g,e);assert B.compile_blueprint(b)
g=graph(b);last=next(n for n in g.list_all_nodes() if n.get_node_title()=='Refresh' and inp(n,'execute').list_connected_pins()[0].get_owning_node().get_node_title().startswith('Bind Event'))
seq(last,timer(g,'Guetter','0.1',True));assert B.compile_blueprint(b);save(b);print('LK PASS att_step2');u.SystemLibrary.quit_editor()
