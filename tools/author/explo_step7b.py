import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
g=graph(gm,'BeginShift')
e=entry(g);print('LK entry pins',[str(p.get_pin_name()) for p in e.pins] if hasattr(e,'pins') else '')
sd=next(n for n in g.list_all_nodes() if n.get_node_title()=='SetDoorLocked')
br=inp(sd,'execute').list_connected_pins()[0].get_owning_node()
cond=inp(br,'Condition').list_connected_pins()[0].get_owning_node()
link(out(e,'Guided'),inp(cond,'A'))
print('LK A lie',[p.get_owning_node().get_node_title() for p in inp(cond,'A').list_connected_pins()])
save(gm);assert B.compile_blueprint(gm);save(gm);print('LK step7b OK')
u.SystemLibrary.quit_editor()
