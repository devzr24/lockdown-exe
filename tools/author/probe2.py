import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
print('LK widget '+str(B.list_member_variable_names(w,False)))
g=graph(gm)
r=new(g,'Utilities|GetDataTableRow');print('LK row '+str(pins(r)))
val(r,'DataTable','/Game/Data/DT_Balance.DT_Balance');print('LK row2 '+str(pins(r)))
gg=getter(g,gs);print('LK getter '+str(pins(gg)))
for graph_, ctx in [(g,[out(r,'OutRow')]),(graph(w),[out(getter(graph(w),gs),'ReturnValue')]),(graph(gs),[])]:
    opts=graph_.list_available_nodes(ctx)
    print('LK actions '+str([str(o) for o in opts if any(k in str(o).lower() for k in ['s_balance','statechanged','state changed','dispatcher','breaks_'])][:80]))
print('LK clock '+str(pins(call(g,'/Script/Engine.KismetSystemLibrary:K2_SetTimer'))))

