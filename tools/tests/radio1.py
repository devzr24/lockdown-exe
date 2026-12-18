import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from paste import paste
import lib
rh=u.load_asset('/Game/Blueprints/BP_RadioHandset')
S='/Game/Data/S_Group.S_Group'
g=G.get_graph_editor_by_name(rh,'Refresh')
sels=[n for n in g.list_all_nodes() if n.get_node_title()=='SelectString' and 'GUIDER' in str(n.find_input_pin('B').get_pin_value())]
print('LK sels',[n.get_name() for n in sels]);assert len(sels)==1
sel=sels[0]
def morale_of(var):
    b=paste(g,'BreakStruct','StructType="'+S+'"');put(b,'S_Group',sv(g,var))
    return src(b,next(str(p.get_pin_name()) for p in b.list_output_pins() if str(p.get_pin_name()).startswith('Morale')))
isg1=call(g,'/Script/Engine.KismetStringLibrary:EqualEqual_StriStri');put(isg1,'A',src(getv(g,'GroupId'),'GroupId'));val(isg1,'B','G1')
m=calc(g,'SelectFloat',A=morale_of('Group'),B=morale_of('SecondGroup'),bPickA=src(isg1,'ReturnValue'))
bs=call(g,'/Script/Engine.KismetStringLibrary:BuildString_Int');put(bs,'InInt',calc(g,'Round',A=m));val(bs,'Prefix','E : GUIDER VERS B4 · CHANCE ');val(bs,'Suffix',' %')
put(sel,'B',src(bs,'ReturnValue'))
assert B.compile_blueprint(rh);save(rh);print('LK radio1 done')
u.SystemLibrary.quit_editor()
