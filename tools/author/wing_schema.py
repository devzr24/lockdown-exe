import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rescue_rules import *
edges=['12','15','23','34','36','45','56']
extra=[x for x in edges if x not in ['23','34']]
zones='123456'
def doorvar(x):return {'23':'DoorLocked','34':'ExitDoorLocked'}.get(x,'LockedB'+x)
def cam(z):return 'CameraB'+z
def inf(z):return 'B'+z+'Infection'
def stage():
    for owner,typ,names in [(gs,'int',[inf(z) for z in zones if z!='3']),(gs,'bool',[doorvar(x) for x in extra]+[cam(z) for z in zones]),(gm,'real',['CameraEnergyCost','LastBilling']+['Until'+x for x in extra]),(gm,'int',['NextB'+z for z in zones])]:
        for name in names:add(owner,name,B.get_basic_type_by_name(typ))
    save(gs)
    for name in ['BillCameras','CheckPower','StopDevices','UpdateSpread','ApplySpread']+['Expire'+x for x in extra]+['Lock'+x for x in extra]+['Watch'+z for z in zones]+['SpreadB'+z for z in zones]:
        if not B.find_graph(gm,name):
            f=func(gm,name)
            if name.startswith(('Watch','Lock')):f.add_graph_input_parameter('Wanted',B.get_basic_type_by_name('bool'),'false')
    save(gm)
    print('LK schema saved')
if __name__=='__main__':stage()

