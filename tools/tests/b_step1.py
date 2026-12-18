import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from groupdata import native,fn,exp,P,c
from wing_rules import *
from rescue_rules import selfcall,not_,both
from paste import paste
Bt=B.get_basic_type_by_name
S='/Game/Data/S_Group.S_Group'
def mkfunc(name,params=()):
    if not B.find_graph(gm,name):
        f=func(gm,name)
        for p,t in params:f.add_graph_input_parameter(p,Bt(t),'')
mkfunc('CheckEarlyEnd');mkfunc('TickChoice');mkfunc('RequestFinalChoice',[('Choice','byte')])
save(gm)
print('LK ChooseEnding entry pins',pins(entry(graph(gm,'ChooseEnding'))))
def status_of(g,var):
    b=paste(g,'BreakStruct','StructType="'+S+'"');put(b,'S_Group',sv(g,var))
    return src(b,next(str(p.get_pin_name()) for p in b.list_output_pins() if str(p.get_pin_name()).startswith('Status')))
# B1 : fin anticipee
g,e=fresh('CheckEarlyEnd')
def busy(s):return anyof(g,[calc(g,'EqualEqual_ByteByte',A=s,B='0'),calc(g,'EqualEqual_ByteByte',A=s,B='1')])
resolved=both(g,not_(g,busy(status_of(g,'Group'))),not_(g,busy(status_of(g,'SecondGroup'))))
guard=branch(g,both(g,both(g,sv(g,'ShiftStarted'),not_(g,sv(g,'Finished'))),resolved));seq(e,guard)
go(g,guard,[selfcall(g,'Dawn')]);layout(g,e)
g=graph(gm,'ResolveGroup')
if not any(x.get_node_title()=='CheckEarlyEnd' for x in g.list_all_nodes()):
    last=next(x for x in g.list_all_nodes() if x.get_node_title()=='GroupLossCheck')
    seq(last,selfcall(g,'CheckEarlyEnd'));layout(g,entry(g))
# GroupLossCheck : phase Ended + annulation de OpenExit avant 'Set Finished'
g=graph(gm,'GroupLossCheck')
if not any(x.get_node_title()=='SetPhase' for x in g.list_all_nodes()):
    sp=selfcall(g,'SetPhase');val(sp,'NewPhase','4')
    before(g,by(g,'Set Finished'),[timer(g,'OpenExit'),sp]);layout(g,entry(g))
# B2 : TickChoice, RequestFinalChoice
g,e=fresh('TickChoice')
guard=branch(g,sv(g,'ChoiceOpen'));seq(e,guard)
dec=ss(g,'ChoiceRemaining',calc(g,'Subtract_IntInt',A=sv(g,'ChoiceRemaining'),B='1'));seq(guard,dec)
b2=branch(g,calc(g,'LessEqual_IntInt',A=sv(g,'ChoiceRemaining'),B='0'));seq(dec,b2)
rf=selfcall(g,'RequestFinalChoice');val(rf,'Choice','1');seq(b2,rf)
seq(b2,notify(g),'else');layout(g,e)
g,e=fresh('RequestFinalChoice')
ok=both(g,sv(g,'ChoiceOpen'),calc(g,'NotEqual_ByteByte',A=src(e,'Choice'),B='0'))
guard=branch(g,ok);seq(e,guard)
ce=selfcall(g,'ChooseEnding');put(ce,'Sacrifice',calc(g,'EqualEqual_ByteByte',A=src(e,'Choice'),B='2'));seq(guard,ce)
layout(g,e)
# ChooseEnding : comptabilite du choix (ferme le choix, arrete le minuteur, note le choix, phase Ended)
g=graph(gm,'ChooseEnding')
if not any(x.get_node_title()=='SetPhase' for x in g.list_all_nodes()):
    e=entry(g)
    sel=calc(g,'Conv_IntToByte',InInt=calc(g,'SelectInt',A='2',B='1',bPickA=src(e,'Sacrifice')))
    sp=selfcall(g,'SetPhase');val(sp,'NewPhase','4')
    node=next(x for x in g.list_all_nodes() if x.get_name()=='K2Node_IfThenElse_1')
    before(g,node,[ss(g,'ChoiceOpen','false'),timer(g,'TickChoice'),ss(g,'FinalChoice',sel),sp]);layout(g,e)
# DawnDecision : ouvre le choix quand les signaux suffisent
g=graph(gm,'DawnDecision')
if not any(x.get_node_title()=='Set ChoiceOpen' for x in g.list_all_nodes()):
    br=next(x for x in g.list_all_nodes() if x.get_name()=='K2Node_IfThenElse_0')
    ep=next(x for x in g.list_all_nodes() if x.get_name()=='K2Node_VariableSet_3')
    print('LK dawn branch->epilogue pin',[str(p.get_pin_name()) for p in br.list_output_pins() if any(q.get_owning_node()==ep for q in p.list_connected_pins())],'epilogue then connected',ep.find_then_pin().list_connected_pins())
    assert not ep.find_then_pin().list_connected_pins()
    go(g,ep,[ss(g,'ChoiceOpen','true'),ss(g,'ChoiceRemaining',calc(g,'Round',A=gval(g,'DawnChoiceSeconds'))),timer(g,'TickChoice','1.0',True)]);layout(g,entry(g))
save(gm)
for n in ('CheckEarlyEnd','TickChoice','RequestFinalChoice','ChooseEnding','DawnDecision','GroupLossCheck','ResolveGroup'):
    print('LK',n,[x.get_node_title() for x in graph(gm,n).list_all_nodes() if x.get_class().get_name() in('K2Node_CallFunction','K2Node_VariableSet','K2Node_IfThenElse')])
print('LK B12 done')
u.SystemLibrary.quit_editor()
