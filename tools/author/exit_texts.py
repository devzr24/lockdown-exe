import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
def settext(fn,node,pin,txt):
    g=G.get_graph_editor_by_name(gm,fn);n=next(x for x in g.list_all_nodes() if x.get_name()==node)
    p=n.find_input_pin(pin);assert p.is_valid() and p.set_pin_value(txt),(fn,node)
settext('StartRescue','K2Node_VariableSet_8','RadioMessage',"Deux groupes attendent. B4 s'ouvre à l'arrivée de la relève, dans environ une minute. Tenez les portes ; le moral indique les chances de suivre un ordre.")
settext('GroupLossCheck','K2Node_VariableSet_4','Epilogue',"SILENCE RADIO · Aucun groupe n'a rejoint la sortie. Au prochain essai, verrouillez les portes pour retarder l'infection jusqu'à l'arrivée de la relève.")
save(gm);print('LK TEXTS OK')
