import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
g=graph(gm,'Terminal')
names={n.get_name():n for n in g.list_all_nodes()}
for k in ('K2Node_CallFunction_15','K2Node_CallFunction_23'):
    n=names[k];o=out(n,'ReturnValue');cons=list(o.list_connected_pins())
    assert cons
    r=call(g,'/Script/Engine.KismetStringLibrary:Replace');val(r,'From',' et ');val(r,'To',' ')
    o.break_pin_links();link(o,inp(r,'SourceString'))
    for c in cons:link(out(r,'ReturnValue'),c)
    p=n.get_node_pos() if hasattr(n,'get_node_pos') else (0,0)
def sett(gn,node,txt):
    gg=graph(gm,gn);x=next(m for m in gg.list_all_nodes() if m.get_name()==node)
    assert inp(x,'ConsoleReply').set_pin_value(txt)
sett('Terminal','K2Node_VariableSet_4','Commande inconnue. Exemples : etat, verrouiller B2 et B3, deverrouiller B2 et B3.')
sett('RunDoorCommand','K2Node_VariableSet_7','Porte inconnue. Exemple valide : verrouiller B2 et B3 (ou B2-B3, ou B2 B3).')
sett('StartRescue','K2Node_VariableSet_0','etat   /   verrouiller B2 et B3   /   deverrouiller B2 et B3')
save(gm);print('LK term saved')
u.SystemLibrary.quit_editor()
