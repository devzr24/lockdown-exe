import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
for nm,b in (('GM',gm),('GS',gs),('PC',pc)):
    print('LK',nm,'vars',[str(x) for x in B.list_member_variable_names(b,False)])
    print('LK',nm,'funcs',[str(x.get_name()) if hasattr(x,'get_name') else str(x) for x in B.list_function_names(b)] if hasattr(B,'list_function_names') else 'n/a')
u.SystemLibrary.quit_editor()
