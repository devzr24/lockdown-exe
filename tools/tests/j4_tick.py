import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
n=0;bad=[]
for p in A.list_assets('/Game',True,False):
    if '/Characters/' in p or '/Megakit' in p or '/Props/' in p:continue
    a=u.load_asset(p)
    if isinstance(a,(u.Blueprint,u.WidgetBlueprint)):
        n+=1
        try:
            g=graph(a)
            if g:
                for nd in g.list_all_nodes():
                    if nd.get_class().get_name()=='K2Node_Event' and nd.get_node_title()=='Event Tick' and nd.find_then_pin().list_connected_pins():bad.append(p)
        except Exception as ex:print('LK skip',p)
print('LK scanned',n,'tick events',bad)
u.SystemLibrary.quit_editor()
