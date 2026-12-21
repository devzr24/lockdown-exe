import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# GM.PowerExit : a la mise en service du sas, le sous-titre radio remplace le conseil de fouille
g=graph(gm,'PowerExit')
if any(n.get_node_title()=='Set RadioMessage' for n in g.list_all_nodes()):
    print('LK deja la')
else:
    first=next(n for n in g.list_all_nodes() if n.get_node_title()=='Set ExitPowered')
    m=calc(g,'SelectString',A='Sas B4 en service. Visez le panneau de G1 (B3) ou de G2 (B5), puis pressez E.',B=sv(g,'RadioMessage'),bPickA=gval(g,'ExploMode'))
    before(g,first,[ss(g,'RadioMessage',m)])
assert B.compile_blueprint(gm);save(gm);print('LK step17c OK')
u.SystemLibrary.quit_editor()
