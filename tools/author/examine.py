import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from ui import *
for n in graph(w).list_all_nodes():
    if 'Delegate' in n.get_class().get_name() or 'Event' in n.get_class().get_name() or 'Exit' in n.get_node_title():
        print('LK',n.get_name(),n.get_node_title(),[str(p.get_pin_name()) for p in n.list_all_pins()])

