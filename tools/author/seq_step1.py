# GS_Lockdown : etat publie des sequences jouables (prologue, epilogue). Aucune decision ici.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from ui import add
for n,t in (('SeqState','int'),('SeqSubtitle','string'),('SeqObjective','string'),('SeqFade','bool'),('RescuedCount','int')):
    add(gs,n,B.get_basic_type_by_name(t))
save(gs)
assert {'SeqState','SeqSubtitle','SeqObjective','SeqFade','RescuedCount'}<=set(map(str,B.list_member_variable_names(gs)))
print('LK PASS seq_step1');u.SystemLibrary.quit_editor()
