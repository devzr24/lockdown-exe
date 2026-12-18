import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from console_rules import *
g=G.get_graph_editor(B.add_function_override(w,'OnPreviewKeyDown'))
e=entry(g);ret=by(g,'Return Node');e.find_then_pin().break_pin_links()
key=call(g,'/Script/Engine.KismetInputLibrary:GetKey');wire(e,'InKeyEvent',key,'Input')
match=call(g,'/Script/Engine.KismetInputLibrary:EqualEqual_KeyKey');wire(key,'ReturnValue',match,'A');val(match,'B','(KeyName="Escape")')
print('LK key',inp(match,'B').get_pin_value())
b=seq(e,branch(g,src(match,'ReturnValue')))
n=selfcall(g,'RequestQuit');put(n,'self',gval(g,'Rules'));seq(b,n);seq(n,ret)
other=g.add_return_node();seq(b,other,'else')
for node,fn in [(ret,'Handled'),(other,'Unhandled')]:wire(call(g,'/Script/UMG.WidgetBlueprintLibrary:'+fn),'ReturnValue',node,'ReturnValue')
layout(g,e);save(w);print('LK escape ready')

