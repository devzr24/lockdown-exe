import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
fp=u.load_asset('/Game/Blueprints/BP_FPPawn')
g=graph(fp)
for n in g.list_all_nodes():
    print('LK',n.get_name(),n.get_class().get_name(),str(n.get_node_title()),[(str(p.get_pin_name())) for p in n.list_output_pins()][:6])
for nm in ('ToggleTyping','ForwardKey'):
    gg=graph(fp,nm);print('LK ==',nm)
    for n in gg.list_all_nodes():print('LK',n.get_name(),str(n.get_node_title()))
u.SystemLibrary.quit_editor()
