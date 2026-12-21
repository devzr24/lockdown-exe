import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# GM.HideWall : pose GS.ExploActive = vrai (la fonction n'est appelee qu'en ExploMode)
g=graph(gm,'HideWall')
if any(n.get_node_title()=='Set ExploActive' for n in g.list_all_nodes()):
    print('LK deja la')
else:
    e=entry(g)
    first=e.find_then_pin().list_connected_pins()[0].get_owning_node()
    before(g,first,[ss(g,'ExploActive','true')])
assert B.compile_blueprint(gm);save(gm);print('LK step13d OK')
u.SystemLibrary.quit_editor()
