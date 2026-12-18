import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from console_rules import *
add(gs,'ReduceEffects',B.get_basic_type_by_name('bool'));save(gs)
if not B.find_graph(gm,'ToggleReduceEffects'):func(gm,'ToggleReduceEffects');save(gm)
g,e=fresh('ToggleReduceEffects')
new_=not_(g,sv(g,'ReduceEffects'))
go(g,e,[ss(g,'ReduceEffects',new_),reply(g,strcall(g,'Concat_StrStr',A='Effets réduits : ',B=choice(g,new_,'oui','non'))) if False else reply(g,'Effets modifiés. Tapez effets pour revenir.'),notify(g),sound(g,'1.2')]);layout(g,e)
save(gm)
g=graph(gm,'Terminal')
unk=next(n for n in g.list_all_nodes() if n.get_node_title()=='Set ConsoleReply' and 'inconnue' in str(inp(n,'ConsoleReply').get_pin_value()))
pin=inp(unk,'execute');prev=pin.list_connected_pins()[0]
line=gval(g,'CommandLine')
b=branch(g,eq(g,line,'effets'))
pin.break_pin_links();link(prev,inp(b,'execute'))
seq(b,selfcall(g,'ToggleReduceEffects'));link(out(b,'else'),pin)
layout(g,entry(g));save(gm);print('LK FX READY')
