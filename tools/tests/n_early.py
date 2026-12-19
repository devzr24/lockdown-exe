import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
g=graph(gm,'CheckEarlyEnd')
nodes={n.get_name():n for n in g.list_all_nodes()}
if any(n.get_node_title()=='NOT Boolean' and False for n in nodes.values()):pass
br=nodes['K2Node_IfThenElse_0'];old=nodes['K2Node_CommutativeAssociativeBinaryOperator_4']
if 'n_early_done' in [n.get_name() for n in nodes.values()]:raise SystemExit
b1=nodes['K2Node_BreakStruct_b9d8bd0065'];b2=nodes['K2Node_BreakStruct_c5b371b51a']
def sp(n):
    return (n,[str(p.get_pin_name()) for p in n.list_output_pins() if str(p.get_pin_name()).startswith('Status')][0])
dead1=calc(g,'EqualEqual_ByteByte',A=sp(b1),B='2')
dead2=calc(g,'EqualEqual_ByteByte',A=sp(b2),B='2')
alldead=calc(g,'BooleanAND',A=dead1,B=dead2)
sig=calc(g,'GreaterEqual_IntInt',A=sv(g,'RelayCount'),B=sv(g,'RequiredSignals'))
extra=calc(g,'BooleanOR',A=alldead,B=sig)
new=calc(g,'BooleanAND',A=src(old,'ReturnValue'),B=extra)
inp(br,'Condition').break_pin_links();put(br,'Condition',new)
layout(g,entry(g))
assert B.compile_blueprint(gm);save(gm);print('LK n_early done')
u.SystemLibrary.quit_editor()
