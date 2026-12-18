import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
w3=u.load_asset('/Game/UI/WBP_Main3D')
names=['EventGraph','RefreshState','RefreshGroups','PlayClick','UpdateAmbience','StopAmbience','PlayRadioNoise','RefreshStory','ApplyCorruptionVisuals','FxStep','StartFx','DisplayCall']
for gn in names:
    try:g=graph(w3,gn)
    except Exception:continue
    if not g:continue
    for n in g.list_all_nodes():
        for p in n.list_input_pins():
            v=str(p.get_pin_value())
            if 'Audio' in v or 'SFX' in v:
                ex=n.find_execute_pin();prev=[q.get_owning_node().get_node_title() for q in ex.list_connected_pins()] if ex.is_valid() else []
                print('LK',gn,n.get_name(),str(n.get_node_title()),v.split('/')[-1],'<-',[str(x) for x in prev][:2],[ (str(q.get_pin_name()),str(q.get_pin_value())) for q in n.list_input_pins() if str(q.get_pin_name()) in('VolumeMultiplier','PitchMultiplier')])
u.SystemLibrary.quit_editor()
