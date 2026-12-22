# Lampe torche, etape 1 : GS.LampOn, GM.ToggleLamp (la regle : partie prete, pas pendant une capture ni au bilan). A lancer sur une copie. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from actors import Bt
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
assert 'LampOn' not in map(str,B.list_member_variable_names(gs,False)),'deja applique'
assert graph(gs).add_member_variable('LampOn',Bt('bool'),'false');assert B.compile_blueprint(gs);save(gs)
func(gm,'ToggleLamp');assert B.compile_blueprint(gm);g=graph(gm,'ToggleLamp');e=entry(g)
fini=calc(g,'BooleanOR',A=calc(g,'GreaterEqual_IntInt',A=sv(g,'SeqState'),B='6'),B=both(g,sv(g,'Finished'),calc(g,'EqualEqual_IntInt',A=sv(g,'SeqState'),B='0')))
b=seq(e,branch(g,both(g,both(g,sv(g,'Ready'),not_(g,sv(g,'Caught'))),not_(g,fini))))
s=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(s,'Sound','/Game/LOCKDOWN/Audio/UI/SW_UI_Click.SW_UI_Click');put(s,'PitchMultiplier',calc(g,'SelectFloat',A='1.25',B='1.0',bPickA=sv(g,'LampOn')));val(s,'VolumeMultiplier','0.8')
go(g,b,[ss(g,'LampOn',not_(g,sv(g,'LampOn'))),notify(g),s]);layout(g,e);assert B.compile_blueprint(gm);save(gm);print('LK PASS lampe_step1');u.SystemLibrary.quit_editor()
