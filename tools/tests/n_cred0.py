import unreal as u
w=u.load_asset('/Game/UI/WBP_End')
tree=u.find_object(w,'WidgetTree')
for ww in w.get_editor_property('widget_tree').get_all_widgets() if hasattr(w.get_editor_property('widget_tree'),'get_all_widgets') else []:
    if isinstance(ww,u.TextBlock):print('LK tb',ww.get_name(),repr(str(ww.get_text()))[:200])
g=u.BlueprintEditorLibrary
import re
# recherche du litteral dans les graphes
for gr in ('Refresh','RefreshState','EventGraph','Construct'):
    try:
        gg=g.find_graph(w,gr)
        if gg:
            for n in gg.list_all_nodes():
                for p in n.get_all_pins() if hasattr(n,'get_all_pins') else []:
                    pass
    except Exception as e:print('LK err',gr,e)
# pins litteraux
from itertools import chain
print('LK graphs',[str(x) for x in g.list_graphs(w)] if hasattr(g,'list_graphs') else 'n/a')
u.SystemLibrary.quit_editor()
