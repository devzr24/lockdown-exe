import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
g=graph(gm,'SetPlayerZone');print('LK gm nodes',[n.get_node_title() for n in g.list_all_nodes()][:5])
print('LK entry',pins(entry(g)))
gg=graph(pc);print('LK pc nodes',[(n.get_node_title(),n.get_class().get_name()) for n in gg.list_all_nodes()])
print('LK gm default pawn',u.get_default_object(gm.generated_class()).get_editor_property('default_pawn_class'))
print('LK pc vars',[str(x) for x in B.list_member_variable_names(pc,False)])
# test input node paste
tg=graph(pc)
for kind,props in [('InputAxisEvent','InputAxisName="MoveForward"'),('InputAction','InputActionName="Interact"'),('DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C\'"')]:
    try:
        n=paste(tg,kind,props);print('LK',kind,pins(n))
    except Exception as e:print('LK fail',kind,e)
