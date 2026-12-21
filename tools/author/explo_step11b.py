import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# Pawn : au relachement, prevenir le GM (commande manuelle du sas = action maintenue)
fp=u.load_asset('/Game/Blueprints/BP_FPPawn');g=graph(fp,'PointerRelease')
if any(n.get_node_title()=='ReleaseManualExit' for n in g.list_all_nodes()):print('LK deja fait')
else:
    br=next(n for n in g.list_all_nodes() if n.get_node_title()=='Branch')
    r=getter(g,gm)
    cs=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%gm.generated_class().get_path_name())
    link(out(r,'ReturnValue'),inp(cs,'Object'))
    asn=[str(p.get_pin_name()) for p in cs.list_output_pins() if str(p.get_pin_name()).startswith('As')][0]
    rc=call(g,yfunc(gm,'ReleaseManualExit'));put(rc,'self',src(cs,asn))
    before(g,br,[r,cs,rc])
ok=B.compile_blueprint(fp);print('LK compile',ok);assert ok;save(fp);print('LK step11b OK');u.SystemLibrary.quit_editor()
