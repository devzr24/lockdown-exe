import unreal as u,os
o=open(os.path.join(os.environ['TEMP'],'pawn20.txt'),'w',encoding='utf-8')
B=u.BlueprintEditorLibrary
sys=__import__('sys');sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import graph
for p in ('BP_ExitPanel','BP_Pickup','BP_DoorLever','BP_RescuePoint'):
    b=u.load_asset('/Game/Blueprints/'+p);o.write(p+' VARS '+str([str(s) for s in B.list_member_variable_names(b,False)])+' G '+str([str(x) for x in B.list_graph_names(b)])+'\n')
fp=u.load_asset('/Game/Blueprints/BP_FPPawn')
for gn in ('PointerPress','EventGraph'):
    g=graph(fp,gn);o.write(gn+': '+' | '.join('%s'%n.get_node_title() for n in g.list_all_nodes())+'\n')
o.close();u.SystemLibrary.quit_editor()
