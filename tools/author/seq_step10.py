# Acteurs du prologue : BP_PrologueStart (repere de depart), BP_Intercom (visee, voyant), BP_PrologueDoor (fermee en SeqState 1). Ils ne decident rien.
import os,sys
sys.path.insert(0,os.environ["LOCK_AUTHOR"])
from actors import *
EL='/Game/LOCKDOWN/Environment/Exterior/Intercom/eltis_intercom_-_processed_scan/StaticMeshes/eltis_intercom_-_processed_scan'
s=newbp('BP_PrologueStart');Ctx(s).comp(u.ArrowComponent,'Repere');save(s)
b=newbp('BP_Intercom');c=Ctx(b)
hit=c.comp(u.BoxComponent,'Hit');hit.set_editor_property('box_extent',V(16,10,24))
hit.set_collision_enabled(u.CollisionEnabled.QUERY_ONLY);hit.set_collision_response_to_all_channels(u.CollisionResponseType.ECR_IGNORE);hit.set_collision_response_to_channel(u.CollisionChannel.ECC_VISIBILITY,u.CollisionResponseType.ECR_BLOCK)
lt=c.comp(u.PointLightComponent,'Voyant')
for k,v in (('relative_location',V(0,-16,42)),('intensity',60.0),('attenuation_radius',140.0),('cast_shadows',False),('light_color',u.Color(r=255,g=120,b=30,a=255))):lt.set_editor_property(k,v)
basics(b)
for n in ('Refresh','Interact'):func(b,n)
save(b)
g=graph(b,'Refresh');clean(g);e=entry(g);q=branch(g,calc(g,'EqualEqual_IntInt',A=sv(g,'SeqState'),B='1'));seq(e,q)
go(g,q,[lightcolor(g,'Voyant',('1.0','0.35','0.08'))]);go(g,q,[lightcolor(g,'Voyant',('0.1','1.0','0.35'))],'else');layout(g,e)
g=graph(b,'Interact');clean(g);e=entry(g);r=call(g,yfunc(gm,'SequenceEvent'));put(r,'self',gval(g,'Rules'));val(r,'Name','Interphone')
go(g,e,[snd(g,'/Game/LOCKDOWN/Audio/UI/SW_UI_Click.SW_UI_Click'),r]);layout(g,e);save(b);eventgraph(b,'intercom');assert B.compile_blueprint(b);save(b)
d=newbp('BP_PrologueDoor');c=Ctx(d)
lf=c.comp(u.StaticMeshComponent,'Battant');lf.set_editor_property('static_mesh',u.load_asset('/Game/HospitalCorridor/Meshes/Objects/SM_HospitalDoor_02'));lf.set_editor_property('mobility',u.ComponentMobility.MOVABLE)
lf.set_editor_property('relative_rotation',u.Rotator(pitch=0,yaw=100,roll=0));lf.set_collision_profile_name('NoCollision')
basics(d);assert graph(d).add_member_variable('Closed',Bt('bool'),'');assert graph(d).add_member_variable('OpenYaw',Bt('real'),'');B.set_blueprint_variable_instance_editable(d,'OpenYaw',True)
func(d,'Refresh');save(d);u.get_default_object(d.generated_class()).set_editor_property('OpenYaw',100.0)
def pose(g,yaw,prof):
    r=call(g,'/Script/Engine.SceneComponent:K2_SetRelativeRotation');put(r,'self',comp_(g,'Battant'))
    if isinstance(yaw,str):put(r,'NewRotation',calc(g,'MakeRotator',Yaw=yaw))
    else:put(r,'NewRotation',calc(g,'MakeRotator',Yaw=yaw))
    p=call(g,'/Script/Engine.PrimitiveComponent:SetCollisionProfileName');put(p,'self',comp_(g,'Battant'));val(p,'InCollisionProfileName',prof);return [r,p]
g=graph(d,'Refresh');clean(g);e=entry(g);want=calc(g,'EqualEqual_IntInt',A=sv(g,'SeqState'),B='1')
ch=branch(g,calc(g,'NotEqual_BoolBool',A=want,B=gval(g,'Closed')));seq(e,ch);st=gset(g,'Closed',want);seq(ch,st)
w=branch(g,gval(g,'Closed'));seq(st,w);go(g,w,pose(g,'0','BlockAll'));go(g,w,pose(g,gval(g,'OpenYaw'),'NoCollision')+[snd(g,'/Game/LOCKDOWN/Audio/Doors/SW_Door_Open.SW_Door_Open')],'else')
layout(g,e);save(d);eventgraph(d,'door');assert B.compile_blueprint(d);save(d)
print('LK PASS seq_step10');u.SystemLibrary.quit_editor()
