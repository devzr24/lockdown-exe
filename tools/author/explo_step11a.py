import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# GM : ReleaseManualExit — appelee au relachement de la touche ; annule seulement si une commande manuelle est en cours
if not B.find_graph(gm,'ReleaseManualExit'):func(gm,'ReleaseManualExit')
save(gm)
g,e=fresh('ReleaseManualExit')
b0=branch(g,calc(g,'Greater_DoubleDouble',A=sv(g,'ManualExitRemaining'),B='0'))
seq(e,b0);go(g,b0,[selfcall(g,'CancelManualExit')]);layout(g,e)
assert B.compile_blueprint(gm);save(gm);print('LK step11a OK');u.SystemLibrary.quit_editor()
