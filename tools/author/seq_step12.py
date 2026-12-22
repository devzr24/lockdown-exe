# BP_FPPawn.PointerPress : BP_Intercom apres BP_ChoiceSwitch.
import os,sys
sys.path.insert(0,os.environ["LOCK_AUTHOR"])
from actors import *
b=u.load_asset('/Game/Blueprints/BP_Intercom');fp=u.load_asset('/Game/Blueprints/BP_FPPawn');g=graph(fp,'PointerPress')
casts=[n for n in g.list_all_nodes() if n.get_node_title().startswith('Cast To BP_')]
if not any('BP_Intercom' in n.get_node_title() for n in casts):
    last=next(n for n in casts if 'BP_ChoiceSwitch' in n.get_node_title());first=next(n for n in casts if 'BP_DoorLever' in n.get_node_title())
    obj=inp(first,'Object').list_connected_pins()[0];pf=out(last,'CastFailed');tg=pf.list_connected_pins();pf.break_pin_links()
    cs=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%b.generated_class().get_path_name());link(obj,inp(cs,'Object'));link(pf,inp(cs,'execute'))
    ia=call(g,yfunc(b,'Interact'));put(ia,'self',src(cs,[str(p.get_pin_name()) for p in cs.list_output_pins() if str(p.get_pin_name()).startswith('As')][0]));seq(cs,ia);seq(ia,gset(g,'LeverHandled','true'))
    for t in tg:link(out(cs,'CastFailed'),t)
save(fp);print('LK PASS seq_step12');u.SystemLibrary.quit_editor()
