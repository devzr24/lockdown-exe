# BeginShift ecrit PrologueSeen, meme appele directement : apres une nuit commencee, « Rejouer » ne repasse pas par le sentier. Si le cast echoue, la nuit demarre quand meme.
import os,sys
sys.path.insert(0,os.environ["LOCK_AUTHOR"])
from menu25 import *
gi=u.load_asset('/Game/Blueprints/GI_Lockdown')
g=graph(gm,'BeginShift')
if not any('PrologueSeen' in str(n.get_node_title()) for n in g.list_all_nodes()):
    k=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%gi.generated_class().get_path_name());put(k,'Object',src(call(g,'/Script/Engine.GameplayStatics:GetGameInstance'),'ReturnValue'))
    as_=src(k,next(str(p.get_pin_name()) for p in k.list_output_pins() if str(p.get_pin_name()).startswith('As')))
    sn=setv(g,'PrologueSeen',gi);put(sn,'self',as_);put(sn,'PrologueSeen','true')
    t=by(g,'Set ShiftStarted');before(g,t,[k,sn])
    f=next(p for p in k.list_output_pins() if 'CastFailed' in str(p.get_pin_name()));e=next(p for p in t.list_input_pins() if str(p.get_pin_name())=='execute')
    link(f,e);layout(g,entry(g))
save(gm);print('LK PASS seq_step15');u.SystemLibrary.quit_editor()
