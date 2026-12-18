import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
g=graph(gm,'RequestDoorToggle')
for n in g.list_all_nodes():
    for p in n.list_input_pins():
        d=str(p.get_default_value())
        if len(d)>12:print('LK',n.get_name(),str(p.get_pin_name()),d[:120])
u.SystemLibrary.quit_editor()
