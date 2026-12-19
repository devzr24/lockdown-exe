import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from paste import paste
Bt=B.get_basic_type_by_name
fp=u.load_asset('/Game/Blueprints/BP_FPPawn')
if not B.find_graph(fp,'AnswerCall'):
    f=func(fp,'AnswerCall');f.add_graph_input_parameter('Choice',Bt('int'),'')
B.compile_blueprint(fp)
g=graph(fp,'AnswerCall');clean(g);e=entry(g)
gg=call(g,'/Script/Engine.GameplayStatics:GetGameMode')
cast=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%gm.generated_class().get_path_name())
put(cast,'Object',src(gg,'ReturnValue'))
print('LK cast out',[str(p.get_pin_name()) for p in cast.list_output_pins()])
asg=next(p for p in cast.list_output_pins() if str(p.get_pin_name()).startswith('As'))
ac=call(g,yfunc(gm,'ApplyChoice'));link(asg,inp(ac,'self'));put(ac,'Choice',src(e,'Choice'))
seq(e,cast);link(cast.find_then_pin() if hasattr(cast,'find_then_pin') else out(cast,'then'),inp(ac,'execute'))
layout(g,e)
assert B.compile_blueprint(fp)
eg=graph(fp)
for key,n in (('One',1),('Two',2),('Three',3)):
    if any(('InputKey' in x.get_class().get_name()) and key in str(x.get_node_title()) for x in eg.list_all_nodes()):continue
    ev=paste(eg,'InputKey','InputKey=%s'%key)
    c=call(eg,yfunc(fp,'AnswerCall'));val(c,'Choice',str(n));link(out(ev,'Pressed'),inp(c,'execute'))
    ev.set_node_pos((0,1800+300*n));c.set_node_pos((400,1800+300*n))
assert B.compile_blueprint(fp);save(fp);print('LK d_keys done')
u.SystemLibrary.quit_editor()
