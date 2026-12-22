# BP_SeqZone : volume qui signale une etape au GameMode (EventName). Il ne decide rien.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
z=newbp('BP_SeqZone');c=Ctx(z);bx=c.comp(u.BoxComponent,'Zone')
bx.set_editor_property('box_extent',V(100,100,150));bx.set_collision_profile_name('OverlapAllDynamic')
assert graph(z).add_member_variable('EventName',Bt('string'),'');B.set_blueprint_variable_instance_editable(z,'EventName',True);save(z)
g=graph(z)
for n in list(g.list_all_nodes()):
    if n.get_class().get_name()!='K2Node_Event':g.remove_nodes([n])
ov=g.find_event_node('ReceiveActorBeginOverlap') or B.add_event_override(z,'ReceiveActorBeginOverlap',(0,0))
k=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/BP_FPPawn.BP_FPPawn_C\'"');put(k,'Object',src(ov,'OtherActor'))
r=getter(g,gm);s=call(g,yfunc(gm,'SequenceEvent'));put(s,'self',src(r,'ReturnValue'));put(s,'Name',gval(g,'EventName'))
go(g,ov,[k,r,s]);layout(g,ov);save(z);print('LK PASS seq_step3');u.SystemLibrary.quit_editor()
