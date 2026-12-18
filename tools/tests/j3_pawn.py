import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
fp=u.load_asset('/Game/Blueprints/BP_FPPawn');lv=u.load_asset('/Game/Blueprints/BP_DoorLever')
print('LK pawn vars',[str(x) for x in B.list_member_variable_names(fp,False)])
print('LK lever vars',[str(x) for x in B.list_member_variable_names(lv,False)])
for bp,names in ((fp,('PointerPress','PointerRelease')),(lv,('Interact',))):
    for nm in names:
        g=graph(bp,nm)
        print('LK ==',nm)
        for n in g.list_all_nodes():
            ins=[]
            print('LK ',n.get_name(),'|',n.get_node_title())
u.SystemLibrary.quit_editor()
