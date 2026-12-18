import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from ui import widgetmember,ui
# 1. le pion ne transmet plus ses clics a l'ecran mural
pawn=u.load_asset('/Game/Blueprints/BP_FPPawn')
g=G.get_graph_editor_by_name(pawn,'PointerPress')
pp=[n for n in g.list_all_nodes() if n.get_node_title()=='PressPointerKey'][0]
p=inp(pp,'execute');print('LK pp links',[q.get_owning_node().get_name() for q in p.list_connected_pins()]);p.break_pin_links()
assert B.compile_blueprint(pawn);save(pawn)
# 2. l'ecran mural masque ses commandes
w=u.load_asset('/Game/UI/WBP_Main3D')
g=graph(w)
cons=g.find_event_node('Construct');print('LK construct',cons)
tail=cons
while tail.find_then_pin().list_connected_pins():tail=tail.find_then_pin().list_connected_pins()[0].get_owning_node()
steps=[ui(g,'Widget','SetVisibility',widgetmember(g,n),InVisibility='Collapsed') for n in ('TransmitMove','TransmitSecond','ConsoleInput','ReplayNight','DoorB3B4')]
go(g,tail,steps);layout(g,cons)
assert B.compile_blueprint(w);save(w);print('LK wall1 done')
u.SystemLibrary.quit_editor()
