import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
import unreal as u
w=u.load_asset('/Game/UI/WBP_Main3D');g=graph(w,'RefreshState');k=0
for n in g.list_all_nodes():
    for p in n.list_input_pins():
        if 'guidez les groupes' in str(p.get_pin_value()):
            assert p.set_pin_value('RADIO · RELÈVE ARRIVÉE');k+=1
print('LK patched',k);assert k==1
save(w);print('LK saved');u.SystemLibrary.quit_editor()
