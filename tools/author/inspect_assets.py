import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
print('LK cdo '+str(u.get_default_object(gm.generated_class()).get_editor_property('game_state_class')))
for name in ['ZoneB3','DoorCaption','EnergyHint','ZoneB2','EnergyReadout','DoorB2B3','EnergyGauge']:
    wid=u.find_object(w,'WidgetTree.'+name)
    print('LK w '+str(wid))
    if wid:
        try: print('LK prop '+str(wid.get_editor_property('is_variable')))
        except Exception as e:print('LK '+str(e))
world=u.load_asset('/Game/Maps/L_Night1')
for p in ['PersistentLevel.L_Night1','PersistentLevel.LevelScriptBlueprint','PersistentLevel.L_Night1_C','PersistentLevel']:
    obj=u.find_object(world,p);print('LK level '+str(obj))
    if isinstance(obj,u.Blueprint):
        print('LK graph '+str([n.get_node_title() for n in graph(obj).list_all_nodes()]))
print('LK gui '+str([x for x in dir(u) if 'WidgetBlueprint' in x or 'WidgetTree' in x]))

