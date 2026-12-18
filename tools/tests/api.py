import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
for nm,b in (('GM',gm),('GS',gs)):
    print('LK',nm,'vars',[str(x) for x in B.list_member_variable_names(b,False)])
    fs=[]
    for gname in ('BeginShift','ChooseCall','AnswerCall','TransmitOrder','SetDoorLocked','ReplayNight','StartNight'):
        pass
    gr=[str(x.get_name()) for x in b.get_editor_property('function_graphs')] if hasattr(b,'get_editor_property') else []
    print('LK',nm,'funcs',gr)
    print('LK',nm,'disp',[str(x) for x in B.list_event_dispatchers(b)])
u.SystemLibrary.quit_editor()
