import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
g=graph(gm,'Replay')
for n in g.list_all_nodes():
    print('LK',n.get_name(),str(n.get_node_title()),[(str(p.get_pin_name()),[q.get_owning_node().get_name() for q in p.list_connected_pins()]) for p in n.list_input_pins() if p.list_connected_pins()])
u.SystemLibrary.quit_editor()
