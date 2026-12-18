import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from radio import strcall
b=u.load_asset('/Game/Blueprints/BP_DoorLever')
g=graph(b,'Interact')
cc=[n for n in g.list_all_nodes() if n.get_node_title()=='Append' or 'Concat' in str(n.get_node_title())]
print('LK nodes',[str(n.get_node_title()) for n in cc])
tn=[n for n in g.list_all_nodes() if n.get_node_title()=='To Text (String)'][-1]
con=[p for p in tn.list_input_pins() if str(p.get_pin_name())=='InString'][0].list_connected_pins()[0].get_owning_node()
rm=sv(g,'RadioMessage')
lf=strcall(g,'Left',SourceString=rm,Count=34)
put(con,'B',strcall(g,'Concat_StrStr',A=' : REFUSÉ - ',B=lf))
save(b);print('LK ok')
u.SystemLibrary.quit_editor()
