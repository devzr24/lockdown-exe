import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
cdo=u.get_default_object(gm.generated_class())
print('LK avant',cdo.get_editor_property('BalanceRow'))
cdo.set_editor_property('BalanceRow','Night1_Explo')
gm.modify();save(gm)
print('LK apres',cdo.get_editor_property('BalanceRow'))
u.SystemLibrary.quit_editor()
