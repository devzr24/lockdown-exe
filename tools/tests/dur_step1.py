# Difficulte : une capture coute aussi CatchEnergyLoss unites de reserve (jamais sous zero) et la poursuite passe de 230 a 250 cm/s. Texte de WBP_Sequence accorde. A lancer sur une copie. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from actors import Bt
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
assert 'CatchEnergyLoss' not in set(map(str,B.list_member_variable_names(gm,False))),'deja applique'
assert graph(gm).add_member_variable('CatchEnergyLoss',Bt('real'),'10.0') and B.compile_blueprint(gm)
g=graph(gm,'CatchPlayer');n=[n for n in g.list_all_nodes() if n.get_node_title()=='NotifyStateChanged'];assert len(n)==1
before(g,n[0],[ss(g,'Energy',calc(g,'FMax',A=calc(g,'Subtract_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'CatchEnergyLoss')),B='0')),selfcall(g,'CheckPower')])
layout(g,entry(g));assert B.compile_blueprint(gm)
d=u.get_default_object(gm.generated_class());d.set_editor_property('ChaseSpeed',250.0);save(gm);assert d.get_editor_property('ChaseSpeed')==250 and d.get_editor_property('CatchEnergyLoss')==10
T=Tree('WBP_Sequence');T.get('CapturePerte').set_text('Reprise au poste B1 · 30 s et 10 unités perdues');assert B.compile_blueprint(T.w);T.save()
print('LK PASS dur_step1');u.SystemLibrary.quit_editor()
