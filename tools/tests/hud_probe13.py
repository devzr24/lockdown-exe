import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from lib import *
out=open(os.path.join(os.environ['TEMP'],'lockdown_s4','hud_probe13.txt'),'w',encoding='utf-8')
def W(s):
    out.write(str(s)+'\n')
h=u.load_asset('/Game/UI/WBP_Hud')
W('VARS '+str([str(s) for s in B.list_member_variable_names(h,False)]))
for gn in [str(x) for x in B.list_graph_names(h)]:
    g=graph(h,gn)
    if not g:
        continue
    ns=[n.get_node_title() for n in g.list_all_nodes()]
    W('GRAPH %s n=%d %s'%(gn,len(ns),ns[:60]))
gsv=[str(s) for s in B.list_member_variable_names(gs,False)]
W('GS has ExploMode: %s ; ArrivedCount: %s ; ExitPowered: %s'%('ExploMode' in gsv,'ArrivedCount' in gsv,'ExitPowered' in gsv))
W('GS vars with Explo/Arrived: %s'%[v for v in gsv if 'xplo' in v or 'rrived' in v or 'Saved' in v])
out.close();u.SystemLibrary.quit_editor()
