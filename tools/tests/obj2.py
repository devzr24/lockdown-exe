import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
g=graph(gm,'SetPhase')
new={'K2Node_CallFunction_0':'Aube · la nuit se termine','K2Node_CallFunction_1':'Visez un levier · E pour verrouiller (10 u)','K2Node_CallFunction_2':'B4 ouverte · E sur un talkie pour guider G1 ou G2'}
for n in g.list_all_nodes():
    if n.get_name() in new and n.get_node_title()=='SelectString':val(n,'A',new[n.get_name()])
save(gm)
print('LK obj2',[str(n.find_input_pin('A').get_pin_value()) for n in g.list_all_nodes() if n.get_node_title()=='SelectString'])
u.SystemLibrary.quit_editor()
