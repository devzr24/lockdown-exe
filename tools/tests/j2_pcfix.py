import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
g=graph(pc)
sh=next(n for n in g.list_all_nodes() if n.get_name()=='K2Node_CallFunction_12')
s2=next(n for n in g.list_all_nodes() if n.get_name()=='K2Node_VariableSet_2')
inp(sh,'execute').break_pin_links();seq(s2,sh);loc(sh,2700,-500)
save(pc);print('LK pc relinked')
u.SystemLibrary.quit_editor()
