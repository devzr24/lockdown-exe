import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
w3=u.load_asset('/Game/UI/WBP_Main3D')
for b in (gm,):
  for gn in B.list_graph_names(b) if hasattr(B,'list_graph_names') else []:
    g=G.get_graph_editor_by_name(b,str(gn))
    for n in g.list_all_nodes():
        if n.get_node_title().startswith('Set Outcome'):
            p=n.find_input_pin('Outcome');print('LK',gn,n.get_name(),p.get_pin_type_display_string(),p.get_pin_value())
g=G.get_graph_editor_by_name(w3,'RefreshState')
for n in g.list_all_nodes():
    t=n.get_node_title()
    if 'NightOutcome' in t or 'Outcome' in t or 'Select' in t:print('LK rs',t)
print('LK pins',[(str(p.get_pin_name()),p.get_pin_type_display_string()) for p in gs.generated_class().get_default_object().__class__.__mro__[:0]] )
u.SystemLibrary.quit_editor()
