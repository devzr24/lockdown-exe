# Course, etape 1 : regles. GM.SetRunWanted (demande du joueur) et GM.RunTick (0,1 s, seulement pendant l'effort et la recuperation) decident ; GS publie Running, Winded et Stamina. Endurance la nuit seulement, sans limite au prologue et a l'epilogue. Courir fait reperer de plus loin (InfectedChase). A lancer sur une copie, apres mob_step2. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from actors import Bt
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
have=lambda b:set(map(str,B.list_member_variable_names(b,False)));assert 'Stamina' not in have(gs) and 'RunSpeed' not in have(gm),'deja applique'
for n,t,v in(('Running','bool','false'),('Winded','bool','false'),('Stamina','real','1.0')):assert graph(gs).add_member_variable(n,Bt(t),v),n
assert B.compile_blueprint(gs);save(gs);g=graph(gm)
for n,t,v in(('WalkSpeed','real','400.0'),('RunSpeed','real','600.0'),('RunSeconds','real','5.0'),('RunRecoverSeconds','real','8.0'),('RunAgainAt','real','0.3'),('RunSpotDistance','real','600.0'),('RunRaw','real','1.0'),('RunWanted','bool','false'),('RunSticky','bool','false'),('RunWinded','bool','false'),('RunNow','bool','false'),('RunActive','bool','false')):assert g.add_member_variable(n,Bt(t),v),n
f=func(gm,'SetRunWanted');f.add_graph_input_parameter('Wanted',Bt('bool'),'false');f.add_graph_input_parameter('Sticky',Bt('bool'),'false');func(gm,'RunTick');assert B.compile_blueprint(gm)
AND=lambda *c:__import__('functools').reduce(lambda a,b:both(g,a,b),c);OR=lambda a,b:calc(g,'BooleanOR',A=a,B=b);D=lambda n,a,b:calc(g,n+'_DoubleDouble',A=a,B=b)
g=graph(gm,'SetRunWanted');e=entry(g);on=branch(g,both(g,src(e,'Wanted'),not_(g,gval(g,'RunActive'))));go(g,e,[gset(g,'RunWanted',src(e,'Wanted')),gset(g,'RunSticky',src(e,'Sticky')),on]);go(g,on,[gset(g,'RunActive','true'),timer(g,'RunTick','0.1',True)]);layout(g,e)
g=graph(gm,'RunTick');e=entry(g)
v=call(g,'/Script/Engine.Actor:GetVelocity');put(v,'self',src(call(g,'/Script/Engine.GameplayStatics:GetPlayerPawn'),'ReturnValue'));bouge=lambda:D('Greater',calc(g,'VSizeXY',A=src(v,'ReturnValue')),'50')
nuit=lambda:calc(g,'EqualEqual_IntInt',A=sv(g,'SeqState'),B='0')
permis=AND(gval(g,'ExploMode'),not_(g,sv(g,'Caught')),calc(g,'NotEqual_IntInt',A=sv(g,'SeqState'),B='3'),OR(not_(g,nuit()),both(g,sv(g,'ShiftStarted'),not_(g,sv(g,'Finished')))))
s1=gset(g,'RunWanted',AND(gval(g,'RunWanted'),permis,not_(g,both(g,gval(g,'RunSticky'),OR(not_(g,bouge()),gval(g,'RunWinded'))))))
pas=calc(g,'SelectFloat',A=D('Divide',calc(g,'SelectFloat',A='-0.1',B='-0.1',bPickA='true'),gval(g,'RunSeconds')),B=D('Divide',calc(g,'SelectFloat',A='0.1',B='0.1',bPickA='true'),gval(g,'RunRecoverSeconds')),bPickA=sv(g,'Running'))
s2=gset(g,'RunRaw',calc(g,'SelectFloat',A=calc(g,'FClamp',Value=D('Add',gval(g,'RunRaw'),pas),Min='0',Max='1'),B='1',bPickA=nuit()))
s3=gset(g,'RunWinded',both(g,nuit(),OR(D('LessEqual',gval(g,'RunRaw'),'0.001'),both(g,gval(g,'RunWinded'),D('Less',gval(g,'RunRaw'),gval(g,'RunAgainAt'))))))
s4=gset(g,'RunNow',AND(gval(g,'RunWanted'),bouge(),not_(g,gval(g,'RunWinded'))))
pub=D('Divide',calc(g,'Conv_IntToDouble',InInt=rnd(g,D('Multiply',gval(g,'RunRaw'),'20'))),'20')   # publiee par paliers de 5 %
chg=branch(g,OR(OR(calc(g,'NotEqual_BoolBool',A=gval(g,'RunNow'),B=sv(g,'Running')),calc(g,'NotEqual_BoolBool',A=gval(g,'RunWinded'),B=sv(g,'Winded'))),D('Greater',calc(g,'Abs',A=D('Subtract',pub,sv(g,'Stamina'))),'0.01')))
fin=branch(g,AND(not_(g,gval(g,'RunWanted')),not_(g,gval(g,'RunNow')),D('GreaterEqual',gval(g,'RunRaw'),'1')))
go(g,e,[s1,s2,s3,s4,chg]);go(g,chg,[ss(g,'Running',gval(g,'RunNow')),ss(g,'Winded',gval(g,'RunWinded')),ss(g,'Stamina',pub),notify(g),fin]);seq(chg,fin,'else');go(g,fin,[gset(g,'RunActive','false'),timer(g,'RunTick')]);layout(g,e)
# courir s'entend : distance de reperage portee a RunSpotDistance au moins
g=graph(gm,'InfectedChase');n=next(n for n in g.list_all_nodes() if n.get_node_title()=='SelectFloat' and inp(n,'A').list_connected_pins()[0].get_owning_node().get_node_title()=='Get SpotLampDistance')
o=out(n,'ReturnValue');d=o.list_connected_pins();assert len(d)==1;o.break_pin_links();link(out(*calc(g,'FMax',A=src(n,'ReturnValue'),B=calc(g,'SelectFloat',A=gval(g,'RunSpotDistance'),B='0',bPickA=sv(g,'Running')))),d[0]);layout(g,entry(g))
assert B.compile_blueprint(gm);save(gm);print('LK PASS run_step1');u.SystemLibrary.quit_editor()
