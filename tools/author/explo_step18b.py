import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# GM.UpdateArrived : le sous-titre « n sur 5 en securite » n'apparait qu'une fois un groupe arrive (n > 0)
g=graph(gm,'UpdateArrived')
sel=next(n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_CallFunction' and 'SelectString' in n.get_node_title() and inp(n,'bPickA').list_connected_pins() and inp(n,'bPickA').list_connected_pins()[0].get_owning_node().get_node_title()=='Get ExploMode')
pin=inp(sel,'bPickA');old=pin.list_connected_pins()[0]
if old.get_owning_node().get_node_title()=='AND Boolean':
    print('LK deja la')
else:
    pin.break_pin_links()
    cond=both(g,src(old.get_owning_node(),str(old.get_pin_name())),calc(g,'Greater_IntInt',A=sv(g,'ArrivedCount'),B='0'))
    put(sel,'bPickA',cond)
assert B.compile_blueprint(gm);save(gm);print('LK step18b OK')
u.SystemLibrary.quit_editor()
