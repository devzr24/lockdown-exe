import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
g=graph(gm,'CheckEarlyEnd')
for n in g.list_all_nodes():
    if n.get_name() in ('K2Node_BreakStruct_b9d8bd0065','K2Node_PromotableOperator_0'):
        print('LK',n.get_name(),[str(p.get_pin_name()) for p in n.list_output_pins()],[str(p.get_pin_name()) for p in n.list_input_pins()])
u.SystemLibrary.quit_editor()
