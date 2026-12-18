import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from ui import *
g=graph(w)
ev=next(n for n in g.list_all_nodes() if n.get_node_title()=='ExitDoorOrder')
req=next(n for n in g.list_all_nodes() if n.get_node_title()=='SetExitDoorLocked')
inp(req,'Wanted').break_pin_links()
wire(ev,'bIsChecked',req,'Wanted')
save(w)
for n in graph(pc).list_all_nodes():
    if inp(n,'InWidgetToFocus').is_valid():inp(n,'InWidgetToFocus').break_pin_links()
save(pc)
print('LK saved')

