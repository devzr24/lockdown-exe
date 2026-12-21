import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from radio import strcall
S_='/Game/Data/S_Group.S_Group'
# GM.UpdateArrived : en Exploration, l'objectif designe le groupe qui reste a envoyer
def parts2(g,var):
    b=paste(g,'BreakStruct','StructType="'+S_+'"');put(b,'S_Group',sv(g,var))
    return {str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
def status2(g,var,i):return calc(g,'EqualEqual_ByteByte',A=parts2(g,var)['Status'],B=str(i))
g=graph(gm,'UpdateArrived')
if any(n.get_node_title()=='Set ObjectiveText' for n in g.list_all_nodes()):
    print('LK deja la')
else:
    notif=next(n for n in g.list_all_nodes() if n.get_node_title()=='NotifyStateChanged')
    a1=status2(g,'Group',3);a2=status2(g,'SecondGroup',3)
    only1=both(g,gval(g,'ExploMode'),both(g,a1,not_(g,a2)))
    only2=both(g,gval(g,'ExploMode'),both(g,a2,not_(g,a1)))
    cur=src(call(g,'/Script/Engine.KismetTextLibrary:Conv_TextToString'),'ReturnValue')
    n_cur=cur[0];put(n_cur,'InText',sv(g,'ObjectiveText'))
    s=calc(g,'SelectString',A='Envoyez G1 : il attend en B3. Visez son panneau et pressez E.',B=cur,bPickA=only2)
    s=calc(g,'SelectString',A='Envoyez G2 : il attend en B5. Visez son panneau et pressez E.',B=s,bPickA=only1)
    t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',s)
    before(g,notif,[ss(g,'ObjectiveText',src(t,'ReturnValue'))])
assert B.compile_blueprint(gm);save(gm);print('LK step18a OK')
u.SystemLibrary.quit_editor()
