import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
AL='/Game/LOCKDOWN/Audio/Alarms/SW_Alarm.SW_Alarm'
def swap(b,gn,keyword,vol,pitch):
    g=graph(b,gn);n_=0
    for n in g.list_all_nodes():
        p=inp(n,'Sound')
        if p.is_valid() and keyword in str(p.get_pin_value()):
            val(n,'Sound',AL);val(n,'VolumeMultiplier',vol);val(n,'PitchMultiplier',pitch);n_+=1
    print('LK',b.get_name(),gn,n_);save(b)
swap(u.load_asset('/Game/Blueprints/BP_Survivor'),'Refresh','SW_Siren',0.3,0.9)
swap(u.load_asset('/Game/UI/WBP_End'),'Refresh','SW_Siren',0.5,0.6)
swap(u.load_asset('/Game/UI/WBP_Main3D'),'RefreshState','SW_Siren',0.5,0.7)
u.SystemLibrary.quit_editor()
