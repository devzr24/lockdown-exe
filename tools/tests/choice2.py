import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
import lib
# pion : nouvelle branche de cast
pawn=u.load_asset('/Game/Blueprints/BP_FPPawn')
cs=u.load_asset('/Game/Blueprints/BP_ChoiceSwitch')
g=G.get_graph_editor_by_name(pawn,'PointerPress')
if not any('BP_ChoiceSwitch' in n.get_node_title() for n in g.list_all_nodes()):
    cast_r=[n for n in g.list_all_nodes() if n.get_node_title()=='Cast To BP_RadioHandset'][0]
    fail=cast_r.find_output_pin('CastFailed');tgt=fail.list_connected_pins()[0].get_owning_node();fail.break_pin_links()
    cast=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%cs.generated_class().get_path_name())
    # objet : meme source que les autres casts (hit actor)
    old_obj=inp(cast_r,'Object').list_connected_pins()[0];put(cast,'Object',(old_obj.get_owning_node(),str(old_obj.get_pin_name())))
    link(fail,inp(cast,'execute'))
    it=call(g,lib.yfunc(cs,'Interact')) if False else call(g,cs.generated_class().get_path_name()+':Interact')
    put(it,'self',src(cast,[str(p.get_pin_name()) for p in cast.list_output_pins() if str(p.get_pin_name()).startswith('As')][0]))
    seq(cast,it)
    hs=setv(g,'LeverHandled');val(hs,'LeverHandled','true');seq(it,hs)
    link(cast.find_output_pin('CastFailed'),inp(tgt,'execute'))
    print('LK pawn rewired to',tgt.get_name(),tgt.get_node_title())
assert B.compile_blueprint(pawn);save(pawn)
# niveau
l=u.get_editor_subsystem(u.LevelEditorSubsystem);assert l.load_level('/Game/Maps/L_Night1_3D')
sub=u.get_editor_subsystem(u.EditorActorSubsystem)
have=[a.get_actor_label() for a in sub.get_all_level_actors()]
for lab,ch,y in (('Choix_Serveur',1,700),('Choix_B6',2,920)):
    if lab in have:continue
    a=sub.spawn_actor_from_class(cs.generated_class(),u.Vector(1100,y,0),u.Rotator(0,0,180));a.set_actor_label(lab);a.set_editor_property('Choice',ch)
l.save_current_level();print('LK level done')
u.SystemLibrary.quit_editor()
