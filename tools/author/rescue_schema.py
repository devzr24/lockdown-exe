import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from ui import *
basic=B.get_basic_type_by_name
for name,t in [('Group',B.get_struct_type(u.load_asset('/Game/Data/S_Group'))),('Finished',basic('bool')),('Outcome',basic('text')),('RadioMessage',basic('text')),('ExitDoorLocked',basic('bool')),('Remaining',basic('int'))]:add(gs,name,t)
save(gs)
for name in ['RadioEnergyCost','NightLengthSeconds','NightStart','ExitUnlockAt']:add(gm,name,basic('real'))
for name,params in [('RequestMove',[('GroupId','name'),('Destination','name')]),('ResolveGroup',[]),('StartRescue',[]),('Dawn',[]),('Replay',[]),('SetExitDoorLocked',[('Wanted','bool')]),('ExpireExitDoor',[]),('SettleNight',[])]:
    if not B.find_graph(gm,name):
        f=func(gm,name)
        for param,t in params:f.add_graph_input_parameter(param,basic(t),'')
save(gm)
print('LK ready')

