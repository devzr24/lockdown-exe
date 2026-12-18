import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
for gn in ('Terminal','RunDoorCommand','StartRescue'):
    g=graph(gm,gn)
    for n in g.list_all_nodes():
        for p in n.list_input_pins():
            v=str(p.get_pin_value())
            if any(k in v for k in ('inconnue','verrouiller','  ')) or (v in ('-',' ','  ')):print('LK',gn,n.get_name(),n.get_node_title(),str(p.get_pin_name()),repr(v))
u.SystemLibrary.quit_editor()
