import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
for gn in ('OrderG2',):
    g=graph(gm,gn)
    def dump(n,d=0,seen=set()):
        for p in n.list_input_pins():
            for q in p.list_connected_pins():
                o=q.get_owning_node();print('LK',' '*d,n.get_name(),n.get_node_title(),'<-',str(p.get_pin_name()),o.get_name(),o.get_node_title(),str(q.get_pin_name()),'def' ,str(p.get_default_value()) if hasattr(p,'get_default_value') else '')
                if d<8 and not o.find_then_pin():dump(o,d+1)
    ite=[n for n in g.list_all_nodes() if n.get_name()=='K2Node_IfThenElse_4'][0]
    dump(ite)
    for n in g.list_all_nodes():
        if n.get_name() in('K2Node_IfThenElse_4','K2Node_VariableSet_3','K2Node_VariableSet_5'):
            for p in n.list_output_pins():
                print('LK OUT',n.get_name(),str(p.get_pin_name()),[q.get_owning_node().get_name() for q in p.list_connected_pins()])
u.SystemLibrary.quit_editor()
