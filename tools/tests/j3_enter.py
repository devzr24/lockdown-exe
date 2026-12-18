import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from ui import widgetmember,ui
P_='/Script/UMG.'
w=u.load_asset('/Game/UI/WBP_Intro')
if not B.find_graph(w,'FocusStart'):
    func(w,'FocusStart');save(w)
g=graph(w,'FocusStart');clean(g);e=entry(g)
n=ui(g,'Widget','SetKeyboardFocus',widgetmember(g,'StartGuided'))
go(g,e,[n]);layout(g,e);save(w)
# PC : appeler FocusStart apres EnterUiMode
g=graph(pc,'ShowScreens')
for n_ in g.list_all_nodes():print('LK node',n_.get_name(),n_.get_node_title())
eu=next(n for n in g.list_all_nodes() if 'EnterUiMode' in n.get_node_title() or 'Enter Ui Mode' in n.get_node_title())
cr=[n for n in g.list_all_nodes() if n.get_node_title().startswith('Create')]
print('LK creates',[c_.get_name() for c_ in cr])
intro=None
for c_ in cr:
    if 'WBP_Intro' in str(c_.find_pin('WidgetType').get_default_value() if hasattr(c_,'find_pin') else ''):intro=c_
if intro is None:intro=cr[-1]
cs=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%w.generated_class().get_path_name());put(cs,'Object',src(intro,'ReturnValue'))
print('LK cast pins',[str(p.get_pin_name()) for p in cs.list_output_pins()])
fs=call(g,yfunc(w,'FocusStart'));put(fs,'self',src(cs,[str(p.get_pin_name()) for p in cs.list_output_pins() if str(p.get_pin_name()).startswith('As')][0]))
then=out(eu,'then').list_connected_pins()
print('LK then',len(then))
seq(eu,cs);seq(cs,fs);loc(cs,3000,-500);loc(fs,3300,-500)
save(pc);print('LK enter ok')
u.SystemLibrary.quit_editor()
