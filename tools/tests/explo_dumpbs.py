import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
g=graph(gm,'BeginShift')
def desc(p,d=0):
    for q in p.list_connected_pins():
        n=q.get_owning_node();print('LK '+'  '*d+n.get_node_title(),'<-',q.get_pin_name())
        if d<3:
            for ip in n.get_all_pins() if hasattr(n,'get_all_pins') else []:pass
sd=next(n for n in g.list_all_nodes() if n.get_node_title()=='SetDoorLocked')
br=inp(sd,'execute').list_connected_pins()[0].get_owning_node()
print('LK branch',br.get_node_title())
c=inp(br,'Condition').list_connected_pins()[0].get_owning_node();print('LK cond node',c.get_node_title())
for nm in ('A','B'):
    pp=inp(c,nm).list_connected_pins();print('LK ',nm,[x.get_owning_node().get_node_title() for x in pp])
    for x in pp:
        o=x.get_owning_node()
        for k in ('A','B','self'):
            try:print('LK   ',o.get_node_title(),k,[y.get_owning_node().get_node_title() for y in inp(o,k).list_connected_pins()])
            except Exception as e:pass
print('LK params',[str(p.get_pin_name()) for p in out(entry(g),'then').get_owning_node().get_all_pins()] if hasattr(entry(g),'get_all_pins') else '')
u.SystemLibrary.quit_editor()
