# GM.UpdateFocusPrompt : « E · Appeler » sur l'interphone, seulement tant que l'appel n'est pas valide.
import os,sys
sys.path.insert(0,os.environ["LOCK_AUTHOR"])
from menu25 import *
b=u.load_asset('/Game/Blueprints/BP_Intercom');g=graph(gm,'UpdateFocusPrompt');N=g.list_all_nodes()
if not any('BP_Intercom' in n.get_node_title() for n in N):
    last=next(n for n in N if 'Cast To BP_DoorLever' in n.get_node_title());pf=out(last,'CastFailed');tg=pf.list_connected_pins();pf.break_pin_links();e=entry(g)
    cs=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%b.generated_class().get_path_name());put(cs,'Object',src(e,'Target'));link(pf,inp(cs,'execute'))
    f=selfcall(g,'SetFocusState');put(f,'Text',calc(g,'SelectString',A='E · Appeler',B='',bPickA=calc(g,'EqualEqual_IntInt',A=sv(g,'SeqState'),B='1')));seq(cs,f)
    for t in tg:link(out(cs,'CastFailed'),t)
    layout(g,e)
save(gm);print('LK PASS seq_step13');u.SystemLibrary.quit_editor()
