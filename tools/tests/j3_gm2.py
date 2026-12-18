import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
for nm in ('RequestMove','RequestDoorToggle','WatchB1','TransmitMove','TransmitSecond','BeginShift','SetCamera','Terminal'):
    try:
        g=graph(gm,nm)
        e=entry(g)
        print('LK',nm,'in',[str(p.get_pin_name()) for p in e.list_output_pins()])
        rn=[n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_FunctionResult']
        print('LK',nm,'out',[[str(p.get_pin_name()) for p in r.list_input_pins()] for r in rn][:1])
    except Exception as ex:print('LK',nm,'ERR',str(ex)[:80])
u.SystemLibrary.quit_editor()
