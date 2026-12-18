import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from groupdata import native,fn,exp,P,c
from wing_rules import *
import lib
# C1a : un ordre radio refuse par le moral ne coute rien (remboursement avant le message de refus)
for gname,txt in (('OrderG1','refuse'),('OrderG2','refuse')):
    g=graph(gm,gname)
    if any(x.get_node_title()=='Set Energy' and 'refund' in x.get_name() for x in g.list_all_nodes()):continue
    ref=[n for n in g.list_all_nodes() if n.get_name()=='K2Node_VariableSet_6']
    print('LK',gname,'refuse nodes',[n.get_name() for n in ref])
    assert len(ref)==1
    add=ss(g,'Energy',calc(g,'FMin',A=calc(g,'Add_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'RadioEnergyCost')),B=sv(g,'InitialEnergy')))
    before(g,ref[0],[add]);layout(g,entry(g))
save(gm)
# C1b : levier deja verrouille = sans effet (son de refus, pas de nouvelle facturation)
lv=u.load_asset('/Game/Blueprints/BP_DoorLever')
g=G.get_graph_editor_by_name(lv,'Interact')
if not any(x.get_node_title()=='IsLocked' and 'guard' in x.get_name() for x in g.list_all_nodes()):
    tog=next(n for n in g.list_all_nodes() if n.get_node_title()=='RequestDoorToggle')
    p=inp(tog,'execute');a=p.list_connected_pins()[0];p.break_pin_links()
    il=call(g,lib.assetpath(lv)+':IsLocked')
    put(il,'self',src(paste(g,'Self',''),'self'))
    print('LK IsLocked pins',[str(q.get_pin_name()) for q in il.list_output_pins()]);rv=[str(q.get_pin_name()) for q in il.list_output_pins() if str(q.get_pin_name())!='then'][0]
    b=branch(g,src(il,rv));link(a,inp(il,'execute'));seq(il,b)
    snd=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(snd,'Sound','/Game/LOCKDOWN/Audio/Doors/SW_Lever_Denied.SW_Lever_Denied')
    seq(b,snd);seq(b,tog,'else')
save(lv)
print('LK C1 done',[x.get_node_title() for x in g.list_all_nodes()][:12])
u.SystemLibrary.quit_editor()
