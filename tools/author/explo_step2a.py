import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from radio import strcall
Bt=B.get_basic_type_by_name
def addv(b,n,t,d):
    if n not in map(str,B.list_member_variable_names(b,False)):assert graph(b).add_member_variable(n,Bt(t),d)
# --- variables
addv(gs,'HintText','string','');save(gs)
for n,t,d in [('BalanceRow','string','Night1'),('PickupResult','int','0')]:addv(gm,n,t,d)
save(gm)
# --- InitExplo : relit ExploMode, MaxEnergy, RestoreExitCost, ManualExitSeconds dans la ligne BalanceRow
if not B.find_graph(gm,'InitExplo'):func(gm,'InitExplo');save(gm)
g,e=fresh('InitExplo')
r=new(g,'Utilities|GetDataTableRow');val(r,'DataTable','/Game/Data/DT_Balance.DT_Balance');put(r,'RowName',strcall(g,'Conv_StringToName',InString=gval(g,'BalanceRow')))
br=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(r,'ReturnValue',br,'S_Balance')
fields={str(p.get_pin_name()).split('_')[0]:src(br,str(p.get_pin_name())) for p in br.list_output_pins()}
keys=['ExploMode','MaxEnergy','RestoreExitCost','ManualExitSeconds']
assert all(k in fields for k in keys),list(fields)
go(g,e,[r]+[gset(g,k,fields[k]) for k in keys]);layout(g,e);save(gm)
# appel au depart, avant InitMorale (dans StartRescue)
g=graph(gm,'StartRescue')
def norm(n):return n.get_node_title().replace(' ','').lower()
t=next(x for x in g.list_all_nodes() if norm(x)=='initmorale')
if not any(norm(x)=='initexplo' for x in g.list_all_nodes()):before(g,t,[selfcall(g,'InitExplo')])
save(gm)
# --- ClearHint : efface le message (minuteur de 5 s)
if not B.find_graph(gm,'ClearHint'):func(gm,'ClearHint');save(gm)
g,e=fresh('ClearHint');go(g,e,[ss(g,'HintText',''),notify(g)]);layout(g,e);save(gm)
# --- RequestPickup(SlotId, Amount) -> Result : 0 refuse, 1 pris, 2 reserve pleine
if not B.find_graph(gm,'RequestPickup'):
    f=func(gm,'RequestPickup');f.add_graph_input_parameter('SlotId',Bt('string'),'');f.add_graph_input_parameter('Amount',Bt('real'),'0');f.add_graph_output_parameter('Result',Bt('int'));save(gm)
g=graph(gm,'RequestPickup');e=entry(g)
res=next(n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_FunctionResult')
for n in list(g.list_all_nodes()):
    if n not in (e,res):g.remove_nodes([n])
inp(res,'execute').break_pin_links()
slot=lambda:src(e,'SlotId');amt=lambda:src(e,'Amount')
tag=lambda:strcall(g,'Concat_StrStr',A=slot(),B=';')
s0=seq(e,gset(g,'PickupResult','0'))
b1=seq(s0,branch(g,both(g,both(g,gval(g,'ExploMode'),sv(g,'Ready')),not_(g,sv(g,'Finished')))))
link(out(b1,'else'),inp(res,'execute'))
b2=seq(b1,branch(g,strcall(g,'Contains',SearchIn=sv(g,'LootTaken'),Substring=tag())),'then')
link(out(b2,'then'),inp(res,'execute'))
b3=seq(b2,branch(g,calc(g,'GreaterEqual_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'MaxEnergy'))),'else')
full=go(g,b3,[ss(g,'HintText','Réserve pleine. Dépense de l\'énergie puis reviens.'),gset(g,'PickupResult','2'),notify(g),timer(g,'ClearHint',5.0)])
link(out(full,'then'),inp(res,'execute'))
newe=calc(g,'FMin',A=calc(g,'Add_DoubleDouble',A=sv(g,'Energy'),B=amt()),B=gval(g,'MaxEnergy'))
cat=lambda a,b:strcall(g,'Concat_StrStr',A=a,B=b)
gain=calc(g,'Subtract_DoubleDouble',A=newe,B=sv(g,'Energy'))
msg=cat('Batterie : +',cat(strcall(g,'Conv_IntToString',InInt=calc(g,'Round',A=gain)),cat('. Réserve ',cat(strcall(g,'Conv_IntToString',InInt=calc(g,'Round',A=newe)),'/100.'))))
ok=go(g,b3,[ss(g,'HintText',msg),ss(g,'Energy',newe),ss(g,'LootTaken',cat(sv(g,'LootTaken'),tag())),gset(g,'PickupResult','1'),notify(g),timer(g,'ClearHint',5.0)],'else')
link(out(ok,'then'),inp(res,'execute'))
put(res,'Result',gval(g,'PickupResult'))
layout(g,e);save(gm);print('LK step2a OK')
print('LK GM funcs RequestPickup/InitExplo ok')
u.SystemLibrary.quit_editor()
