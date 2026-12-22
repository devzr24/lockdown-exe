# WBP_End.Refresh : attend la fin de l'epilogue (SeqState 4 ou 5) ; « Aube atteinte » lit GM.NightEnd, pas l'heure d'ouverture.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
T=Tree('WBP_End');w=T.w;g=graph(w,'Refresh');N={n.get_name():n for n in g.list_all_nodes()}
br=N['K2Node_IfThenElse_0'];assert br==entry(g).find_then_pin().list_connected_pins()[0].get_owning_node()
if not any(n.get_node_title()=='Get SeqState' for n in g.list_all_nodes()):
    p=inp(br,'Condition');o=p.list_connected_pins()[0];old=src(o.get_owning_node(),str(o.get_pin_name()));p.break_pin_links()
    put(br,'Condition',both(g,old,not_(g,calc(g,'InRange_IntInt',Value=sv(g,'SeqState'),Min='4',Max='5'))))
    t=N['K2Node_CallFunction_82'];assert t.get_node_title()=='GetTimeSeconds'
    q=out(t,'ReturnValue').list_connected_pins()[0];gmn=N['K2Node_CallFunction_81'];end=of(g,gm,'NightEnd',src(gmn,'ReturnValue'))
    q.break_pin_links();link(out(*end),q);g.remove_nodes([t]);layout(g,entry(g))
T.save();print('LK PASS seq_step8');u.SystemLibrary.quit_editor()
