import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from mail_ui import *
g=graph(w,'OnPreviewKeyDown')
match=next(n for n in g.list_all_nodes() if inp(n,'B').is_valid())
val(match,'B','Escape')
edit=widget('ConsoleInput');style=edit.get_editor_property('widget_style')
for key in ['foreground_color','focused_foreground_color']:
    color=u.SlateColor();color.set_editor_property('specified_color',u.LinearColor(0.01,0.025,0.02,1))
    style.set_editor_property(key,color)
edit.set_editor_property('widget_style',style)
save(w);print('LK corrected',inp(match,'B').get_pin_value())
