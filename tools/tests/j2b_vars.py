import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
b=u.load_asset('/Game/Blueprints/BP_Survivor')
g0=graph(b)
MP='/Game/Characters/Mannequins/'
defs={'IdleAnim':MP+'Anims/Unarmed/MM_Idle','WalkAnim':MP+'Anims/Unarmed/Walk/MF_Unarmed_Walk_Fwd','DeathAnim':MP+'Anims/Death/MM_Death_Back_01'}
for n in defs:
    assert g0.add_member_variable(n,B.get_object_reference_type(u.AnimationAsset.static_class()),'');B.set_blueprint_variable_instance_editable(b,n,True)
assert g0.add_member_variable('MeshAsset',B.get_object_reference_type(u.SkeletalMesh.static_class()),'');B.set_blueprint_variable_instance_editable(b,'MeshAsset',True)
save(b)
key={'MM_Idle':'IdleAnim','MF_Unarmed_Walk_Fwd':'WalkAnim','MM_Death_Back_01':'DeathAnim'}
n_rep=0
for gn in ('EventGraph','Refresh','WalkStep','ResetPose'):
    g=graph(b,gn)
    for n in list(g.list_all_nodes()):
        if 'PlayAnimation' in str(n.get_node_title()) or 'Play Animation' in str(n.get_node_title()):
            p=inp(n,'NewAnimToPlay');v=str(p.get_pin_value())
            k=next((key[x] for x in key if x in v),None);assert k,v
            p.break_pin_links();gv=getv(g,k);link(out(gv,k),p);n_rep+=1
print('LK replaced',n_rep)
# BeginPlay : SetSkeletalMeshAsset depuis MeshAsset avant la premiere PlayAnimation
g=graph(b);bp_=g.find_event_node('ReceiveBeginPlay')
sm=call(g,'/Script/Engine.SkeletalMeshComponent:SetSkeletalMeshAsset');put(sm,'self',src(getv(g,'Mesh'),'Mesh'));put(sm,'NewMesh',gval(g,'MeshAsset'))
first=bp_.find_then_pin().list_connected_pins()[0]
bp_.find_then_pin().break_pin_links();link(bp_.find_then_pin(),inp(sm,'execute'));link(sm.find_then_pin(),first)
save(b)
d=u.get_default_object(b.generated_class())
for n,p in defs.items():d.set_editor_property(n,u.load_asset(p))
d.set_editor_property('MeshAsset',u.load_asset(MP+'Meshes/SKM_Manny_Simple'))
assert A.save_loaded_asset(b,False);print('LK vars ok')
u.SystemLibrary.quit_editor()
