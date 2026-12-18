import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
g=graph(gm)
r=new(g,'Utilities|GetDataTableRow');val(r,'DataTable','/Game/Data/DT_Balance.DT_Balance')
for ge,ctx in [(g,[out(r,'ReturnValue')]),(graph(w),[out(getter(graph(w),gs),'ReturnValue')]),(graph(gs),[])]:
    print('LK action '+str([str(x) for x in ge.list_available_nodes(ctx) if any(k in str(x).lower().replace('_','') for k in ['sbalance','onstatechanged','createwidget','createevent','selfreference'])][:45]))
print('LK vars '+str([s for s in B.list_member_variable_names(w,True) if s in ['DoorCaption','ZoneB3','EnergyHint','EnergyGauge','DoorB2B3']]))
for b in [gs,gm,pc]:
    print('LK active '+str([(n.get_name(),n.get_node_title()) for n in graph(b).list_all_nodes()]))
print('LK gmCDO '+str(u.get_default_object(gm.generated_class()).get_editor_property('game_state_class')))

