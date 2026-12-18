import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
from structure import desc,json
d=json.loads(desc(w))
tree=u.find_object(w,'WidgetTree')
for name in ['RadioPanel','SurvivorsPanel','ClockReadout','RadioTitle','SurvivorsTitle']:
    v=u.find_object(w,'WidgetTree.'+name)
    if not v:continue
    print('LK '+str(v)+' '+str(v.get_parent()))
    if isinstance(v,u.PanelWidget):print('LK '+str(v.get_all_children()))
print('LK widgettree '+str([x for x in dir(tree) if 'widget' in x or 'construct' in x]))
print('LK '+str([x for x in dir(u) if 'Enumeration' in x or 'EnumFactory' in x]))

