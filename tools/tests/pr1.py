import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import lib
from lib import *
w3=u.load_asset('/Game/UI/WBP_Main3D')
print('LK gsvars',[str(x) for x in B.list_member_variable_names(gs,False)])
print('LK graphs',[str(x) for x in [n for n in dir(B) if 'graph' in n]])
g=G.get_graph_editor_by_name(w3,'RefreshStory')
print('LK rs nodes',len(g.list_all_nodes()))
g2=G.get_graph_editor_by_name(w3,'EventGraph')
print('LK eg',[n.get_node_title() for n in g2.list_all_nodes()][:30])
tree=u.find_object(w3,'WidgetTree')
for n in ('Top3D','RightColumn','Briefing','RadioPanel','RadioContents','CallColumn'):
    x=u.find_object(tree,n)
    if x and hasattr(x,'get_children_count'):print('LK',n,x.get_class().get_name(),[x.get_child_at(i).get_name() for i in range(x.get_children_count())])
    else:print('LK',n,x)
u.SystemLibrary.quit_editor()
