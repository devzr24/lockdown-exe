import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from wing_rules import *
B=u.BlueprintEditorLibrary
# WBP_Hud : l'ancienne barre ManualBar/ManualLabel (etape 15) est remplacee par la carte du sas : ses nœuds SetVisibility passent a Collapsed
w=u.load_asset('/Game/UI/WBP_Hud');g=graph(w,'Refresh');n_=0
for n in g.list_all_nodes():
    if n.get_node_title()!='SetVisibility':continue
    p=inp(n,'self')
    if not p.list_connected_pins():continue
    if p.list_connected_pins()[0].get_owning_node().get_node_title() in ('Get ManualBar','Get ManualLabel'):
        val(n,'InVisibility','Collapsed');n_+=1
print('LK nodes',n_)
assert n_==4
assert B.compile_blueprint(w);save(w);print('LK step21d OK')
u.SystemLibrary.quit_editor()
