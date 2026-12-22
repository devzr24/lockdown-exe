# Invite de paiement, etape 1 : GS.FocusHigh, vrai quand la platine payante est visee (ecrit par GM.UpdateFocusPrompt avant SetFocusState). A lancer sur une copie. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from actors import Bt
from radio import strcall
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
assert 'FocusHigh' not in map(str,B.list_member_variable_names(gs,False)),'deja applique'
assert graph(gs).add_member_variable('FocusHigh',Bt('bool'),'false');assert B.compile_blueprint(gs);save(gs)
g=graph(gm,'UpdateFocusPrompt');e=entry(g);t=e.find_then_pin();z=t.list_connected_pins()[0];t.break_pin_links();s=ss(g,'FocusHigh','false');seq(e,s);link(s.find_then_pin(),z)
c=next(n for n in g.list_all_nodes() if 'Cast To BP_ExitPanel' in n.get_node_title());f=c.find_then_pin().list_connected_pins()[0].get_owning_node()
q=next(n for n in g.list_all_nodes() if n.get_node_title()=='Get Mode');before(g,f,[ss(g,'FocusHigh',both(g,strcall(g,'EqualEqual_StrStr',A=src(q,'Mode'),B='PAY'),not_(g,sv(g,'ExitPowered'))))])
layout(g,e);assert B.compile_blueprint(gm);save(gm);print('LK PASS sas_step3');u.SystemLibrary.quit_editor()
