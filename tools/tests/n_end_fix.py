import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from rules import *
W=u.load_asset('/Game/UI/WBP_End');g=graph(W,'Refresh')
N={n.get_name():n for n in g.list_all_nodes()}
def sp(n,pre):return (n,[str(p.get_pin_name()) for p in n.list_output_pins() if str(p.get_pin_name()).startswith(pre)][0])
b1=N['K2Node_BreakStruct_6cb65c11eb'];b2=N['K2Node_BreakStruct_8f8e62ae70']
e1=calc(g,'SelectInt',A=sp(b1,'Size'),B='0',bPickA=src(N['K2Node_PromotableOperator_0'],'ReturnValue'))
e2=calc(g,'SelectInt',A=sp(b2,'Size'),B='0',bPickA=src(N['K2Node_PromotableOperator_1'],'ReturnValue'))
evac=calc(g,'Add_IntInt',A=e1,B=e2)
aile=calc(g,'Subtract_IntInt',A=src(N['K2Node_PromotableOperator_2'],'ReturnValue'),B=evac)
SL='/Script/Engine.KismetStringLibrary:'
s1=call(g,SL+'BuildString_Int');val(s1,'Prefix','À B4 : ');val(s1,'Suffix',' · Dans l’aile : ');put(s1,'InInt',evac)
s2=call(g,SL+'Conv_IntToString');put(s2,'InInt',aile)
cat=call(g,SL+'Concat_StrStr');put(cat,'A',src(s1,'ReturnValue'));put(cat,'B',src(s2,'ReturnValue'))
t=N['K2Node_CallFunction_6'];inp(t,'InString').break_pin_links();put(t,'InString',src(cat,'ReturnValue'))
miss=calc(g,'SelectString',A='ÉVACUATION MANQUÉE',B='ÉVACUATION',bPickA=calc(g,'EqualEqual_IntInt',A=evac,B='0'))
c25=N['K2Node_CallFunction_25'];inp(c25,'B').break_pin_links();put(c25,'B',miss)
assert B.compile_blueprint(W) and A.save_loaded_asset(W,False);print('LK n_end_fix done')
u.SystemLibrary.quit_editor()
