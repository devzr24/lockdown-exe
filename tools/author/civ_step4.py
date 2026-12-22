# BP_Rescued : joue l'attente (variable IdleAnim) au debut du jeu ; decalage tire au hasard.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
b=u.load_asset('/Game/Blueprints/BP_Rescued')
if 'IdleAnim' not in map(str,B.list_member_variable_names(b,False)):
    assert graph(b).add_member_variable('IdleAnim',B.get_object_reference_type(u.AnimationAsset.static_class()),'');assert B.compile_blueprint(b)
u.get_default_object(b.generated_class()).set_editor_property('IdleAnim',u.load_asset('/Game/Characters/Mannequins/Anims/Unarmed/MM_Idle'))
g=graph(b)
if not any(n.get_node_title().replace(' ','')=='PlayAnimation' for n in g.list_all_nodes()):
    e=g.find_event_node('ReceiveBeginPlay') or next(n for n in g.list_all_nodes() if n.get_node_title().replace(' ','')=='EventBeginPlay')
    p=call(g,'/Script/Engine.SkeletalMeshComponent:PlayAnimation');put(p,'self',comp_(g,'Corps'));put(p,'NewAnimToPlay',gval(g,'IdleAnim'));val(p,'bLooping','true')
    q=call(g,'/Script/Engine.SkeletalMeshComponent:SetPosition');put(q,'self',comp_(g,'Corps'));put(q,'InPos',calc(g,'RandomFloatInRange',Min='0',Max='4'))
    before(g,e.find_then_pin().list_connected_pins()[0].get_owning_node(),[p,q]);layout(g,e)
save(b);print('LK PASS civ_step4');u.SystemLibrary.quit_editor()
