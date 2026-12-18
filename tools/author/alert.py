import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
g=graph(gm,'SimulationStep');start=entry(g)
notice=next(n for n in g.list_all_nodes() if n.get_node_title().replace(' ','').lower()=='notifystatechanged')
first=branch(g,calc(g,'EqualEqual_IntInt',A=sv(g,'B3Infection'),B='1'))
seq(notice,first);alarm=relay(g);val(alarm,'PitchMultiplier','1.35');seq(first,alarm)
layout(g,start)
save(gm)
print('LK '+str(u.get_default_object(gm.generated_class()).get_editor_property('game_state_class')))

