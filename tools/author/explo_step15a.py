import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# GS : ManualExitTotal (duree totale de la commande manuelle, copie de GM.ManualExitSeconds, lue dans DT_Balance)
add(gs,'ExploActive',B.get_basic_type_by_name('bool'))
add(gs,'ManualExitTotal',B.get_basic_type_by_name('real'))
save(gs)
# GM.HideWall : copie ManualExitSeconds vers GS.ManualExitTotal (la fonction n'est appelee qu'en ExploMode)
g=graph(gm,'HideWall')
if any(n.get_node_title()=='Set ManualExitTotal' for n in g.list_all_nodes()):
    print('LK deja la')
else:
    first=entry(g).find_then_pin().list_connected_pins()[0].get_owning_node()
    before(g,first,[ss(g,'ManualExitTotal',gval(g,'ManualExitSeconds'))])
assert B.compile_blueprint(gm);save(gm);print('LK step15a OK',[str(s) for s in B.list_member_variable_names(gs,False) if 'Manual' in str(s)])
u.SystemLibrary.quit_editor()
