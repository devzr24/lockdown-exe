import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from morale import *
def norm(n):return n.get_node_title().replace(' ','').lower()
g=graph(gm,'StartRescue')
up=next(x for x in g.list_all_nodes() if norm(x)=='updatecorruption')
prev=inp(up,'execute').list_connected_pins()[0];nxt=out(up,'then').list_connected_pins()
inp(up,'execute').break_pin_links();out(up,'then').break_pin_links()
for p in nxt:link(prev,p)
init=next(x for x in g.list_all_nodes() if norm(x)=='initmorale')
after=out(init,'then').list_connected_pins();out(init,'then').break_pin_links()
link(out(init,'then'),inp(up,'execute'))
for p in after:link(out(up,'then'),p)
save(gm);print('LK FIXED')
