import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
for nm,b in (('GM',gm),('Lever',u.load_asset('/Game/Blueprints/BP_DoorLever'))):
    names=['EventGraph']+[str(x) for x in ('Interact','Terminal','InitMorale','StartRescue','BeginShift','RequestMove')]
    for gn in names:
        try:g=graph(b,gn)
        except Exception:continue
        if not g:continue
        for n in g.list_all_nodes():
            for p in n.list_input_pins():
                try:
                    v=str(p.get_pin_value()) if hasattr(p,'get_pin_value') else ''
                except Exception:v=''
                if 'minute' in v or n.get_node_title() in('Left',):print('LK',nm,gn,n.get_name(),n.get_node_title(),str(p.get_pin_name()),v[:200])
u.SystemLibrary.quit_editor()
