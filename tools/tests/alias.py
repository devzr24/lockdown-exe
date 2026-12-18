import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
g=graph(gm,'Terminal')
names={n.get_name():n for n in g.list_all_nodes()}
n=names['K2Node_CallFunction_5'];o=out(n,'ReturnValue');cons=list(o.list_connected_pins());assert cons
o.break_pin_links();prev=n
for a,b in (('ferme ','verrouiller '),('ouvre ','deverrouiller ')):
    r=call(g,'/Script/Engine.KismetStringLibrary:Replace');val(r,'From',a);val(r,'To',b)
    link(out(prev,'ReturnValue'),inp(r,'SourceString'));prev=r
for c in cons:link(out(prev,'ReturnValue'),c)
def sett(gn,node,txt):
    gg=graph(gm,gn);x=next(m for m in gg.list_all_nodes() if m.get_name()==node)
    assert inp(x,'ConsoleReply').set_pin_value(txt)
sett('Terminal','K2Node_VariableSet_4','Commande inconnue. Exemples : etat, verrouiller B2 et B3, deverrouiller B2 et B3 (ou : ferme B2 B3, ouvre B2 B3).')
save(gm);print('LK alias saved')
u.SystemLibrary.quit_editor()
