import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
g=graph(gm,'SetPhase')
for n in g.list_all_nodes():
    if n.get_node_title()=='SelectString':
        print('LK sel',n.get_name(),{str(p.get_pin_name()):str(p.get_pin_value()) for p in n.list_input_pins()})
u.SystemLibrary.quit_editor()
