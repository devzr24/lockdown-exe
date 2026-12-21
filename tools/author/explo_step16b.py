import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# WBP_End.Refresh : ligne Stats3 = "Evacuation avant l'aube" si GS.EvacDirect, sinon texte d'aube inchange
wb=u.load_asset('/Game/UI/WBP_End')
g=graph(wb,'Refresh')
old=next(n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_CallFunction' and 'SelectString' in n.get_node_title() and inp(n,'A').get_pin_value()=='Aube atteinte : oui')
if any(n.get_class().get_name()=='K2Node_CallFunction' and 'SelectString' in n.get_node_title() and inp(n,'A').get_pin_value().startswith('Évacuation avant') for n in g.list_all_nodes()):
    print('LK deja la')
else:
    consumers=out(old,'ReturnValue').list_connected_pins()
    out(old,'ReturnValue').break_pin_links()
    new_=calc(g,'SelectString',A='Évacuation avant l’aube : oui',B=src(old,'ReturnValue'),bPickA=sv(g,'EvacDirect'))
    for c in consumers:link(out(new_[0],'ReturnValue'),c)
assert B.compile_blueprint(wb);save(wb);print('LK step16b OK')
u.SystemLibrary.quit_editor()
