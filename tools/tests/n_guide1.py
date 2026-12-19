import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
Bt=B.get_basic_type_by_name
gg=graph(gs)
assert gg.add_member_variable('GuidedRun',Bt('bool'),'false')
save(gs)
g=graph(gm,'BeginShift');e=entry(g)
print('LK entry pins',[str(p.get_pin_name()) for p in e.list_output_pins()])
first=[q for q in out(e,'then').list_connected_pins()][0].get_owning_node()
print('LK first',first.get_name(),first.get_node_title())
n=ss(g,'GuidedRun',src(e,'Guided'))
out(e,'then').break_pin_links()
link(out(e,'then'),inp(n,'execute'))
link(out(n,'then'),inp(first,'execute'))
layout(g,e)
save(gm);print('LK n_guide1 done')
u.SystemLibrary.quit_editor()
