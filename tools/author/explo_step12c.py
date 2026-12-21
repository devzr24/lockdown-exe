import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# GM.BeginShift : en ExploMode, appelle HideWall avant le message de depart
g=graph(gm,'BeginShift')
if any(n.get_node_title()=='HideWall' for n in g.list_all_nodes()):print('LK deja la')
else:
    eb=[n for n in g.list_all_nodes() if n.get_node_title()=='Branch' and any(p.get_owning_node().get_node_title()=='Get ExploMode' for p in inp(n,'Condition').list_connected_pins())]
    assert len(eb)==1,len(eb)
    t=out(eb[0],'then').list_connected_pins()[0].get_owning_node();print('LK cible',t.get_node_title())
    before(g,t,[selfcall(g,'HideWall')])
assert B.compile_blueprint(gm);save(gm);print('LK step12c OK')
u.SystemLibrary.quit_editor()
