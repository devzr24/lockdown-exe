import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
from rules import *
from ui import *
import unreal as u
w=u.load_asset('/Game/UI/WBP_Main3D');gm=bp('GM')
g=graph(w,'RefreshState')
conv=None
for n in g.list_all_nodes():
    if n.get_node_title()=='To Text (String)':
        s=inp(n,'InString').list_connected_pins()
        if s and s[0].get_owning_node().get_node_title()=='SelectString' and str(inp(s[0].get_owning_node(),'B').get_pin_value())=='RADIO':conv=n
assert conv,'conv radio introuvable'
def gmv(k):
    n=getv(g,k,gm);put(n,'self',gval(g,'Rules'));return src(n,k)
titlesel=inp(conv,'InString').list_connected_pins()[0].get_owning_node()
innerpin=inp(titlesel,'A').list_connected_pins()[0];inp(titlesel,'A').break_pin_links()
explo_txt=calc(g,'SelectString',A='RADIO · SAS B4 EN SERVICE',B='RADIO · SAS B4 HORS TENSION',bPickA=sv(g,'ExitPowered'))
new_inner=calc(g,'SelectString',A=explo_txt,B=innerpin,bPickA=gmv('ExploMode'))
put(titlesel,'A',new_inner)
assert B.compile_blueprint(w);save(w);print('LK radio title patched')
u.SystemLibrary.quit_editor()
