import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from ui import textint
import lib
lv=u.load_asset('/Game/Blueprints/BP_DoorLever')
Bt=B.get_basic_type_by_name
eg=G.get_graph_editor_by_name(lv,'EventGraph')
if 'LockedAt' not in [str(x) for x in B.list_member_variable_names(lv,False)]:assert eg.add_member_variable('LockedAt',Bt('real'),'')
assert B.compile_blueprint(lv)
def rules(g):
    n=getv(g,'Rules');return src(n,'Rules')
def gmvar(g,name):
    n=getv(g,name,gm);put(n,'self',rules(g));return src(n,name)
def bstr(g,v,prefix,suffix):
    n=call(g,'/Script/Engine.KismetStringLibrary:BuildString_Int');put(n,'InInt',v);val(n,'Prefix',prefix);val(n,'Suffix',suffix);return src(n,'ReturnValue')
# Interact : memorise l'instant du verrou
g=G.get_graph_editor_by_name(lv,'Interact')
if not any(x.get_node_title()=='Set LockedAt' for x in g.list_all_nodes()):
    snd=[n for n in g.list_all_nodes() if n.get_node_title()=='PlaySoundAtLocation'][0]
    node=[n for n in g.list_all_nodes() if n.get_node_title()=='PlaySoundAtLocation' and 'SW_Lever_Pull' in str(n.find_input_pin('Sound').get_pin_value())][0]
    st=setv(g,'LockedAt');put(st,'LockedAt',clock(g))
    before(g,node,[st]);layout(g,entry(g))
# Refresh : plaque dynamique
g=G.get_graph_editor_by_name(lv,'Refresh')
sel=[n for n in g.list_all_nodes() if n.get_node_title()=='SelectString'][0]
left=calc(g,'Max',A='0',B=calc(g,'FCeil',A=calc(g,'Subtract_DoubleDouble',A=gmvar(g,'DoorHoldSeconds'),B=calc(g,'Subtract_DoubleDouble',A=clock(g),B=src(getv(g,'LockedAt'),'LockedAt')))))
put(sel,'A',bstr(g,left,' : VERROUILLÉE · ',' s'))
put(sel,'B',bstr(g,calc(g,'Round',A=gmvar(g,'DoorEnergyCost')),' · E : verrouiller · ',' u'))
assert B.compile_blueprint(lv);save(lv);print('LK lever1 done')
u.SystemLibrary.quit_editor()
