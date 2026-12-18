import os,sys,csv,io
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
dt=u.load_asset('/Game/Data/DT_Balance');r=list(csv.reader(io.StringIO(dt.export_to_csv_string())))
print('LK DT hold',r[1][r[0].index('DoorHoldSeconds')],'exit',r[1][r[0].index('ExitOpenSeconds')])
g=graph(gm,'BillCameras');print('LK bill nodes',[n.get_node_title() for n in g.list_all_nodes() if 'Branch' in n.get_node_title() or 'ControlMode' in n.get_node_title()])
lv=u.load_asset('/Game/Blueprints/BP_DoorLever');g=graph(lv,'Interact');l=next(x for x in g.list_all_nodes() if x.get_node_title()=='Left');print('LK left',l.find_input_pin('Count').get_pin_value())
g=graph(gm,'StartRescue');n=next(x for x in g.list_all_nodes() if x.get_name()=='K2Node_VariableSet_8');print('LK msg',str(n.find_input_pin('RadioMessage').get_pin_value())[-190:])
bk=u.load_asset('/Game/Blueprints/BP_Breaker');g=graph(bk,'Refresh')
for x in g.list_all_nodes():
    for p in x.list_input_pins():
        v=str(p.get_pin_value()) if True else ''
        if 'ACTIVES' in v or 'RÉSERVÉ' in v or 'SANS' in v:print('LK brk',v[:120])
u.SystemLibrary.quit_editor()
