import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
b=u.load_asset('/Game/Blueprints/BP_Door');g=graph(b,'Refresh')
for n in g.list_all_nodes():
    ex=n.find_execute_pin()
    print('LK',n.get_name(),str(n.get_node_title()),'<-',[q.get_owning_node().get_name()+'.'+str(q.get_pin_name()) for q in ex.list_connected_pins()] if ex.is_valid() else '', [ (str(p.get_pin_name()),str(p.get_pin_value())) for p in n.list_input_pins() if str(p.get_pin_name()) in('Sound','TargetPos','A','B')])
u.SystemLibrary.quit_editor()
