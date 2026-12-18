import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
g=graph(gm,'Terminal')
n=g.list_all_nodes()[3];p=inp(n,'From');print('LK dir',[x for x in dir(p) if not x.startswith('_')])
for n in g.list_all_nodes():
    t=str(n.get_node_title())
    if t in('Replace','StartsWith','RightChop','Equal Exactly (String)'):
        print('LK',n.get_name(),t,{str(p.get_pin_name()):str(p.get_pin_value()) for p in n.list_input_pins() if str(p.get_pin_name()) not in('self','execute','SourceString')})
u.SystemLibrary.quit_editor()
