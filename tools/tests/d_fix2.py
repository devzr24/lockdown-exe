import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# 1. mur : le bandeau du haut double l'objectif du HUD
w=u.load_asset('/Game/UI/WBP_Main3D')
sb=u.find_object(w,'WidgetTree.StatusBanner');print('LK banner',sb,sb.get_editor_property('visibility') if sb else None)
sb.set_editor_property('visibility',u.SlateVisibility.COLLAPSED)
assert B.compile_blueprint(w);save(w)
# 2. bilan : titre et compteurs selon les survivants (statut != Mort), pas selon les evacues
e=u.load_asset('/Game/UI/WBP_End');g=graph(e,'Refresh')
nodes={n.get_name():n for n in g.list_all_nodes()}
def status_pin(brk):return next(str(p.get_pin_name()) for p in brk.list_output_pins() if str(p.get_pin_name()).startswith('Status'))
done=False
for brk,eq,sel in (('K2Node_BreakStruct_6cb65c11eb','K2Node_PromotableOperator_0','K2Node_CallFunction_2'),('K2Node_BreakStruct_8f8e62ae70','K2Node_PromotableOperator_1','K2Node_CallFunction_3')):
    b=nodes[brk];s=nodes[sel]
    ne=calc(g,'NotEqual_ByteByte',A=src(b,status_pin(b)),B='2')
    inp(s,'bPickA').break_pin_links();put(s,'bPickA',ne)
    print('LK select',sel,'A',inp(s,'A').get_pin_value(),'B',inp(s,'B').get_pin_value())
pre=nodes['K2Node_CallFunction_4'];val(pre,'Prefix','Survivants : ')
print('LK prefix',inp(pre,'Prefix').get_pin_value())
layout(g,entry(g))
assert B.compile_blueprint(e);save(e);print('LK d_fix2 done')
u.SystemLibrary.quit_editor()
