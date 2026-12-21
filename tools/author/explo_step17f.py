import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# WBP_End.Refresh : fin directe (EvacDirect) -> intitule et epilogue propres a l'evacuation
wb=u.load_asset('/Game/UI/WBP_End');g=graph(wb,'Refresh')
if any(n.get_class().get_name()=='K2Node_CallFunction' and 'SelectString' in n.get_node_title() and inp(n,'A').get_pin_value().startswith('Évacuation · ') for n in g.list_all_nodes()):
    print('LK deja la')
else:
    for var,txt in (('Outcome','Évacuation · les 5 survivants sont en sécurité'),('Epilogue','Les cinq survivants ont rejoint le sas de B4 avant l’aube. La relève les prend en charge.')):
        gv=next(n for n in g.list_all_nodes() if n.get_node_title()=='Get '+var)
        pin=out(gv,var);cons=pin.list_connected_pins();pin.break_pin_links()
        sel=calc(g,'SelectString',A=txt,B=src(gv,var),bPickA=sv(g,'EvacDirect'))
        for c in cons:link(out(sel[0],'ReturnValue'),c)
assert B.compile_blueprint(wb);save(wb);print('LK step17f OK')
u.SystemLibrary.quit_editor()
