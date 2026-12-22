# Infectes mobiles, etape 2 : GM.InfectedChase decide si un infecte poursuit (nuit active, meme zone, distance, lampe, protection, abri du poste) ; vitesses et distances dans GM. A lancer sur une copie. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from actors import Bt
from radio import strcall
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
assert 'ChaseSpeed' not in set(map(str,B.list_member_variable_names(gm,False))),'deja applique'
g=graph(gm)
for n,v in(('SpotDistance','350.0'),('SpotLampDistance','400.0'),('LoseDistance','750.0'),('ChaseSpeed','230.0'),('WanderSpeed','70.0'),('SafePostDistance','250.0')):assert g.add_member_variable(n,Bt('real'),v),n
f=func(gm,'InfectedChase')
for n,t,v in(('ZoneId','string',''),('Distance','real','99999.0'),('Chasing','bool','false')):f.add_graph_input_parameter(n,Bt(t),v)
f.add_graph_output_parameter('Chase',Bt('bool'));assert B.compile_blueprint(gm)
g=graph(gm,'InfectedChase');e=entry(g);r=next(n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_FunctionResult')
AND=lambda *c:__import__('functools').reduce(lambda a,b:both(g,a,b),c)
pawn=src(call(g,'/Script/Engine.GameplayStatics:GetPlayerPawn'),'ReturnValue');at=call(g,'/Script/Engine.Actor:K2_GetActorLocation');put(at,'self',pawn)
poste=calc(g,'Vector_Distance2D',V1=src(at,'ReturnValue'),V2=calc(g,'MakeVector',X=gval(g,'CatchPointX'),Y=gval(g,'CatchPointY')))
lim=calc(g,'SelectFloat',A=gval(g,'SpotLampDistance'),B=gval(g,'SpotDistance'),bPickA=sv(g,'LampOn'));lim=calc(g,'SelectFloat',A=gval(g,'LoseDistance'),B=lim,bPickA=src(e,'Chasing'))
zone=strcall(g,'EqualEqual_StrStr',A=src(e,'ZoneId'),B=strcall(g,'Concat_StrStr',A='B',B=strcall(g,'Conv_IntToString',InInt=sv(g,'PlayerZoneId'))))
ok=AND(gval(g,'ExploMode'),sv(g,'ShiftStarted'),not_(g,sv(g,'Finished')),calc(g,'EqualEqual_IntInt',A=sv(g,'SeqState'),B='0'),not_(g,sv(g,'Caught')),calc(g,'GreaterEqual_DoubleDouble',A=clock(g),B=gval(g,'CatchSafeUntil')),
 zone,calc(g,'Less_DoubleDouble',A=src(e,'Distance'),B=lim),calc(g,'Greater_DoubleDouble',A=poste,B=gval(g,'SafePostDistance')))
q=inp(r,'execute')
if not q.list_connected_pins():link(out(e,'then'),q)
put(r,'Chase',ok);layout(g,e);assert B.compile_blueprint(gm);save(gm);print('LK PASS mob_step2');u.SystemLibrary.quit_editor()
