import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rescue_rules import *
for name in ['MapContents','ZoneViewPanel','DoorTestRow','MapPanel','ZoneViewTitle','EnergyHint']:
 v=u.find_object(w,'WidgetTree.'+name)
 print('LK',name,str(v.get_class().get_name()),str([a.get_name() for a in v.get_all_children()]) if isinstance(v,u.PanelWidget) else str(v.get_text()))
for name in ['AdvanceNight','ResolveGroup','RequestMove','SetDoorLocked','StartRescue']:
 print('LK',name,[(n.get_name(),n.get_node_title()) for n in graph(gm,name).list_all_nodes() if n.find_execute_pin().is_valid()])

