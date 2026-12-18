import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
def add(b,n,t):
    if n not in map(str,B.list_member_variable_names(b,False)):
        assert graph(b).add_member_variable(n,t,'')
real=B.get_basic_type_by_name('real')
for n in ['DoorHoldSeconds','DoorEnergyCost','SpreadProbability','UnlockAt']:add(gm,n,real)
add(gm,'State',B.get_object_reference_type(gs.generated_class()))
for name in ['SetDoorLocked','ExpireDoorIfDue','SimulationStep']:
    if not B.find_graph(gm,name):
        f=func(gm,name)
        if name=='SetDoorLocked':f.add_graph_input_parameter('Wanted',B.get_basic_type_by_name('bool'),'false')
save(gm)
d=u.get_default_object(gm.generated_class());d.set_editor_property('game_state_class',gs.generated_class());d.set_editor_property('player_controller_class',pc.generated_class());assert A.save_loaded_asset(gm,False)
f=func(gs,'NotifyStateChanged') if not B.find_graph(gs,'NotifyStateChanged') else graph(gs,'NotifyStateChanged')
from paste import paste
node=paste(f,'CallDelegate','DelegateReference=(MemberName="OnStateChanged",bSelfContext=True)')
link(f.find_graph_entry_pin(),inp(node,'execute'));loc(node,340,0);save(gs)
for n in ['State','Rules']:
    add(w,n,B.get_object_reference_type((gs if n=='State' else gm).generated_class()))
add(w,'Refreshing',B.get_basic_type_by_name('bool'))
if not B.find_graph(w,'RefreshState'):func(w,'RefreshState')
save(w)

