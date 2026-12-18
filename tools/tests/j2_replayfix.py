import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
g=graph(gm,'Replay')
sn=next(n for n in g.list_all_nodes() if n.get_name()=='K2Node_CallFunction_3')
inp(sn,'InString').break_pin_links()
fp=calc(g,'EqualEqual_ByteByte',A=sv(g,'ControlMode'),B='1')
put(sn,'InString',calc(g,'SelectString',A='/Game/Maps/L_Night1_3D',B='/Game/Maps/L_Night1',bPickA=fp))
g.remove_nodes([n for n in g.list_all_nodes() if n.get_name() in ('K2Node_CallFunction_2',) or ('GetCurrentLevelName' in str(n.get_node_title()))])
save(gm);print('LK replay fixed3')
u.SystemLibrary.quit_editor()
