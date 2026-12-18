import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
D='/Game/LOCKDOWN/Audio/Doors/'
# ---- levier
b=u.load_asset('/Game/Blueprints/BP_DoorLever');g=graph(b,'Interact');n_=0
for n in g.list_all_nodes():
    if 'PlaySoundAtLocation' in str(n.get_node_title()) or 'Play Sound at Location' in str(n.get_node_title()):
        v=str(inp(n,'Sound').get_pin_value())
        if 'SW_UI_Click' in v:val(n,'Sound',D+'SW_Lever_Pull.SW_Lever_Pull');n_+=1
        elif 'SW_UI_Denied' in v:val(n,'Sound',D+'SW_Lever_Denied.SW_Lever_Denied');n_+=1
print('LK lever sounds',n_);save(b)
# ---- porte
b=u.load_asset('/Game/Blueprints/BP_Door');g=graph(b,'Refresh')
sets=[n for n in g.list_all_nodes() if str(n.get_node_title())=='Set TargetPos'];print('LK sets',len(sets))
def snd(path):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySoundAtLocation');val(n,'Sound',path)
    put(n,'Location',src(call(g,'/Script/Engine.Actor:K2_GetActorLocation'),'ReturnValue'));return n
for n in sets:
    tv=str(inp(n,'TargetPos').get_pin_value());closing=(tv in('0','0.0','0.000000'))
    prev=inp(n,'execute').list_connected_pins()[0]
    br=branch(g,calc(g,'NotEqual_DoubleDouble',A=gval(g,'TargetPos'),B='0' if closing else gval(g,'OpenDist')) if closing else calc(g,'Less_DoubleDouble',A=gval(g,'TargetPos'),B=gval(g,'OpenDist')))
    s=snd(D+('SW_Door_Close.SW_Door_Close' if closing else 'SW_Door_Open.SW_Door_Open'))
    inp(n,'execute').break_pin_links()
    link(prev,inp(br,'execute'));link(br.find_then_pin(),inp(s,'execute'));link(s.find_then_pin(),inp(n,'execute'));link(out(br,'else'),inp(n,'execute'))
    loc(br,-300,0)
save(b);print('LK door sounds')
u.SystemLibrary.quit_editor()
