# Effets reduits conserves d'une carte a l'autre : GI_Lockdown.ReduceEffects, copie par le GameMode
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
P_='/Game/Blueprints/GI_Lockdown'
if not A.does_asset_exist(P_):
    f=u.BlueprintFactory();f.set_editor_property('parent_class',u.GameInstance)
    gi=u.AssetToolsHelpers.get_asset_tools().create_asset('GI_Lockdown','/Game/Blueprints',u.Blueprint,f)
else:gi=u.load_asset(P_)
if 'ReduceEffects' not in map(str,B.list_member_variable_names(gi,False)):
    assert graph(gi).add_member_variable('ReduceEffects',B.get_basic_type_by_name('bool'),'')
assert B.compile_blueprint(gi);save(gi)
def cast_gi(g):
    n=call(g,'/Script/Engine.GameplayStatics:GetGameInstance')
    k=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s.GI_Lockdown_C\'"'%P_)
    wire(n,'ReturnValue',k,'Object');return k,next(str(p.get_pin_name()) for p in k.list_output_pins() if str(p.get_pin_name()).startswith('As'))
# ToggleReduceEffects : apres le GS, recopier vers le GameInstance
g=graph(gm,'ToggleReduceEffects')
reply=next(n for n in g.list_all_nodes() if n.get_node_title()=='Set ConsoleReply')
assert not any(n.get_class().get_name()=='K2Node_DynamicCast' for n in g.list_all_nodes())
k,pin=cast_gi(g)
put_=setv(g,'ReduceEffects',gi);put(put_,'self',src(k,pin));put(put_,'ReduceEffects',sv(g,'ReduceEffects'))
before(g,reply,[k,put_])
# BeginPlay : reprendre la valeur avant le premier NotifyStateChanged
g=graph(gm)
ready=next(n for n in g.list_all_nodes() if n.get_node_title()=='Set Ready')
k,pin=cast_gi(g)
got=getv(g,'ReduceEffects',gi);put(got,'self',src(k,pin))
before(g,ready,[k,ss(g,'ReduceEffects',src(got,'ReduceEffects'))])
assert B.compile_blueprint(gm);save(gm);print('LK s25b OK')
u.SystemLibrary.quit_editor()
