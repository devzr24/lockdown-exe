import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from radio import strcall
Bt=B.get_basic_type_by_name
if not B.find_graph(gm,'ToggleCameras'):
    assert graph(gm).add_member_variable('CamWanted',Bt('bool'),'false')
    f=func(gm,'ToggleCameras');RET=f.add_graph_output_parameter('On',Bt('bool'))
    save(gm)
g=graph(gm,'ToggleCameras');e=entry(g)
res=next(n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_FunctionResult')
for n in list(g.list_all_nodes()):
    if n not in (e,res):g.remove_nodes([n])
inp(res,'execute').break_pin_links()
anyon=lambda:anyof(g,[sv(g,cam(z)) for z in zones])
s1=gset(g,'CamWanted',not_(g,anyon()))
calls=[]
for z in zones:
    c=selfcall(g,'Watch'+z);put(c,'Wanted',gval(g,'CamWanted'));calls.append(c)
go(g,e,[s1]+calls+[res])
put(res,'On',anyon())
layout(g,e);save(gm);print('LK togglecam ok')
u.SystemLibrary.quit_editor()
