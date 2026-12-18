import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
fp=u.load_asset('/Game/Blueprints/BP_FPPawn')
g=graph(fp,'PointerPress')
cast1=next(n for n in g.list_all_nodes() if n.get_node_title().startswith('Cast To BP_DoorLever'))
objpin=inp(cast1,'Object').list_connected_pins()[0]
pf=out(cast1,'CastFailed');targets=pf.list_connected_pins();print('LK fail targets',[t.get_owning_node().get_node_title() for t in targets])
pf.break_pin_links()
prev=cast1;prevpin='CastFailed'
for cls in ('BP_Breaker','BP_RadioHandset'):
    bp=u.load_asset('/Game/Blueprints/'+cls)
    cs=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%bp.generated_class().get_path_name())
    link(objpin,inp(cs,'Object'))
    link(out(prev,prevpin),inp(cs,'execute'))
    ia=call(g,yfunc(bp,'Interact'));asn=[str(p.get_pin_name()) for p in cs.list_output_pins() if str(p.get_pin_name()).startswith('As')][0]
    put(ia,'self',src(cs,asn));seq(cs,ia);seq(ia,gset(g,'LeverHandled','true'))
    prev=cs;prevpin='CastFailed'
for t in targets:link(out(prev,'CastFailed'),t)
assert B.compile_blueprint(fp);save(fp);print('LK pawncast ok')
u.SystemLibrary.quit_editor()
