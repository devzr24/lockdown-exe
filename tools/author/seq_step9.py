# WBP_End : focus sur « Rejouer » juste apres l'ouverture. Demande dans l'image ou le bilan redevient visible, il etait perdu.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
T=Tree('WBP_End');w=T.w
if not B.find_graph(w,'FocusReplay'):func(w,'FocusReplay')
assert B.compile_blueprint(w)
g=graph(w,'FocusReplay');clean(g);e=entry(g);seq(e,focus(g,'ReplayButton'));layout(g,e)
g=graph(w,'Refresh')
if not any(n.get_node_title().startswith('Set Timer') for n in g.list_all_nodes()):
    n=next(n for n in g.list_all_nodes() if n.get_node_title()=='SetKeyboardFocus')
    t=call(g,'/Script/Engine.KismetSystemLibrary:K2_SetTimer');put(t,'Object',selfpin(g));val(t,'FunctionName','FocusReplay');val(t,'Time','0.05')
    nx=n.find_then_pin().list_connected_pins()[0].get_owning_node();before(g,nx,[t]);layout(g,entry(g))
T.save();print('LK PASS seq_step9');u.SystemLibrary.quit_editor()
