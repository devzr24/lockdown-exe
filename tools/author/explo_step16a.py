import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# GS.EvacDirect (faux par defaut) ; GM.UpdateArrived le pose avant d'appeler Dawn pour la fin directe 5 sur 5
if not any(str(s)=='EvacDirect' for s in B.list_member_variable_names(gs,False)):
    add(gs,'EvacDirect',B.get_basic_type_by_name('bool'))
save(gs)
g=graph(gm,'UpdateArrived')
if any(n.get_node_title()=='Set EvacDirect' for n in g.list_all_nodes()):
    print('LK deja la')
else:
    dawn=next(n for n in g.list_all_nodes() if n.get_node_title()=='Dawn')
    before(g,dawn,[ss(g,'EvacDirect','true')])
assert B.compile_blueprint(gm);save(gm);print('LK step16a OK')
u.SystemLibrary.quit_editor()
