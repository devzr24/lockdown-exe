import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from console_rules import *
g=G.get_graph_editor(B.add_function_override(w,'OnPreviewKeyDown'))
for n in g.list_all_nodes():print('LK',n.get_node_title(),pins(n))
for f in ['/Script/Engine.KismetInputLibrary:GetKey','/Script/Engine.KismetInputLibrary:EqualEqual_KeyKey','/Script/UMG.WidgetBlueprintLibrary:Handled','/Script/UMG.WidgetBlueprintLibrary:Unhandled']:
 print('LK',f,pins(call(g,f)))

