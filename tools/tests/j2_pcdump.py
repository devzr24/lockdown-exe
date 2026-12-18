import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
g=graph(pc)
for n in g.list_all_nodes():
    ex=n.find_execute_pin()
    prev=[q.get_owning_node().get_name() for q in ex.list_connected_pins()] if ex.is_valid() else []
    print('LK',n.get_name(),str(n.get_node_title()),'<-',prev)
u.SystemLibrary.quit_editor()
