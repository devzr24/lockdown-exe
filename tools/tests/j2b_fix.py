import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
b=u.load_asset('/Game/Blueprints/BP_Door');g=graph(b,'Refresh')
N={n.get_name():n for n in g.list_all_nodes()}
val(N['K2Node_CallFunction_6'],'Sound','/Game/LOCKDOWN/Audio/Doors/SW_Door_Open.SW_Door_Open')
op=N['K2Node_PromotableOperator_1'];pb=inp(op,'B');pb.break_pin_links()
link(out(getv(g,'OpenDist'),'OpenDist'),pb)
save(b);print('LK fixed')
u.SystemLibrary.quit_editor()
