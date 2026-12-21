import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# GS : miroir d'etat ExploActive (faux par defaut), pose par le GameMode ; le HUD le lit pour choisir compteur ou lignes G1/G2
add(gs,'ExploActive',B.get_basic_type_by_name('bool'))
save(gs);print('LK step13c OK',[str(s) for s in B.list_member_variable_names(gs,False) if 'Explo' in str(s)])
u.SystemLibrary.quit_editor()
