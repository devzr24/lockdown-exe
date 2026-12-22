# BP_Rescued : un civil a l'abri dans la cour. Visible et solide pendant l'epilogue si son groupe est evacue.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
P_='/Game/Blueprints/BP_Rescued'
new=not A.does_asset_exist(P_);b=newbp('BP_Rescued') if new else u.load_asset(P_);c=Ctx(b);L_=u.SubobjectDataBlueprintFunctionLibrary
if not new:     # reference par la carte : modifie sur place
    hs=ss_.k2_gather_subobject_data_for_blueprint(b)
    for h in hs:
        o=L_.get_object(ss_.k2_find_subobject_data_from_handle(h))
        if isinstance(o,u.StaticMeshComponent):assert ss_.delete_subobject(hs[0],h,b)
m=c.comp(u.SkeletalMeshComponent,'Corps') if new or not any(isinstance(L_.get_object(ss_.k2_find_subobject_data_from_handle(h)),u.SkeletalMeshComponent) for h in ss_.k2_gather_subobject_data_for_blueprint(b)) else None
if m:m.set_collision_profile_name('NoCollision')
if new:
    k=c.comp(u.CapsuleComponent,'Obstacle');k.set_editor_property('capsule_half_height',88.0);k.set_editor_property('capsule_radius',30.0);k.set_editor_property('relative_location',V(0,0,88));k.set_collision_profile_name('BlockAll');basics(b)
if 'GroupId' not in map(str,B.list_member_variable_names(b,False)):
    assert graph(b).add_member_variable('GroupId',Bt('string'),'G1');B.set_blueprint_variable_instance_editable(b,'GroupId',True)
B.find_graph(b,'Refresh') or func(b,'Refresh');save(b)
g=graph(b,'Refresh');clean(g);e=entry(g)
def st(var):
    k_=paste(g,'BreakStruct','StructType="/Game/Data/S_Group.S_Group"');put(k_,'S_Group',sv(g,var))
    return calc(g,'EqualEqual_ByteByte',A=next(src(k_,str(p.get_pin_name())) for p in k_.list_output_pins() if str(p.get_pin_name()).startswith('Status')),B='3')
isg1=strcall(g,'EqualEqual_StrStr',A=gval(g,'GroupId'),B='G1')
mine=calc(g,'BooleanOR',A=both(g,isg1,st('Group')),B=both(g,not_(g,isg1),st('SecondGroup')))
show=both(g,calc(g,'GreaterEqual_IntInt',A=sv(g,'SeqState'),B='4'),mine)
hid=call(g,'/Script/Engine.Actor:SetActorHiddenInGame');put(hid,'bNewHidden',not_(g,show))
col=call(g,'/Script/Engine.Actor:SetActorEnableCollision');put(col,'bNewActorEnableCollision',show)
go(g,e,[hid,col]);layout(g,e);save(b);eventgraph(b,'rescued') if new else None;B.remove_unused_variables(b);save(b);print('LK PASS seq_step4');u.SystemLibrary.quit_editor()
