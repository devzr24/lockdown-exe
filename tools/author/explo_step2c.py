import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
B.set_blueprint_variable_instance_editable(gm,'BalanceRow',True)
save(gm);print('LK BalanceRow editable');u.SystemLibrary.quit_editor()
