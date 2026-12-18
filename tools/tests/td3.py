import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
for gn in ('RequestDoorToggle','DoorToggleAllowed','CanToggle'):
    g=graph(gm,gn);print('LK ==',gn)
    for n in g.list_all_nodes():
        ins=[]
        for p in n.list_input_pins():
            d=str(p.get_default_value()) if hasattr(p,'get_default_value') else ''
            c=[str(q.get_owning_node().get_name())+'.'+str(q.get_pin_name()) for q in p.list_connected_pins()]
            if c or (d and d!='None'):ins.append((str(p.get_pin_name()),d[:40],c))
        print('LK',n.get_name(),str(n.get_node_title()),ins)
u.SystemLibrary.quit_editor()
