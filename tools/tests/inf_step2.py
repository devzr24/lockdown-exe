# A lancer sur une copie du projet, puis reporter (deps.py). BP_Infecte : visible et audible si l'infection publiee de sa zone atteint Seuil. Ne decide rien, sans Tick ni collision.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
D='/Game/LOCKDOWN/Characters/Infectes/'
b=newbp('BP_Infecte');c=Ctx(b)
m=c.comp(u.SkeletalMeshComponent,'Corps');m.set_editor_property('skeletal_mesh_asset',u.load_asset(D+'Infecte_A/SKM_Infecte_A'));m.set_collision_profile_name('NoCollision');m.set_editor_property('relative_rotation',u.Rotator(pitch=0,yaw=-90,roll=0))
m.set_editor_property('animation_mode',u.AnimationMode.ANIMATION_SINGLE_NODE);d=u.SingleAnimationPlayData()
for k,v in(('anim_to_play',u.load_asset(D+'AS_Infecte_Attente')),('saved_looping',True),('saved_playing',True)):d.set_editor_property(k,v)
m.set_editor_property('animation_data',d);m.set_editor_property('can_ever_affect_navigation',False)
s=c.comp(u.AudioComponent,'Rale');s.set_editor_property('sound',u.load_asset(D+'Audio/SW_Infecte_Rale'));s.set_editor_property('auto_activate',False);s.set_editor_property('relative_location',V(0,0,150));s.set_editor_property('volume_multiplier',.7)
a=s.get_editor_property('attenuation_overrides');a.set_editor_property('attenuation_shape_extents',V(120,0,0));a.set_editor_property('falloff_distance',1100.0);s.set_editor_property('attenuation_overrides',a);s.set_editor_property('override_attenuation',True)
basics(b);g=graph(b)
for n,t,v in(('ZoneId',Bt('string'),'B2'),('Seuil',Bt('int'),'3'),('Present',Bt('bool'),'false')):assert g.add_member_variable(n,t,v),n
for n in('ZoneId','Seuil'):B.set_blueprint_variable_instance_editable(b,n,True)
func(b,'Refresh');save(b)
g=graph(b,'Refresh');clean(g);e=entry(g);acc=sv(g,'B6Infection')
for z in '12345':acc=calc(g,'SelectInt',A=sv(g,'B%sInfection'%z),B=acc,bPickA=strcall(g,'EqualEqual_StrStr',A=gval(g,'ZoneId'),B='B'+z))
show=calc(g,'GreaterEqual_IntInt',A=acc,B=gval(g,'Seuil'))
hid=call(g,'/Script/Engine.Actor:SetActorHiddenInGame');put(hid,'bNewHidden',not_(g,show));seq(e,hid)
ch=branch(g,calc(g,'NotEqual_BoolBool',A=show,B=gval(g,'Present')));seq(hid,ch);st=gset(g,'Present',show);seq(ch,st);w=branch(g,gval(g,'Present'));seq(st,w)
pl=call(g,'/Script/Engine.AudioComponent:Play');put(pl,'self',comp_(g,'Rale'));put(pl,'StartTime',calc(g,'RandomFloatInRange',Min='0',Max='6'))
sp=call(g,'/Script/Engine.AudioComponent:FadeOut');put(sp,'self',comp_(g,'Rale'));val(sp,'FadeOutDuration','0.6');val(sp,'FadeVolumeLevel','0.0')
go(g,w,[pl]);go(g,w,[sp],'else');layout(g,e);save(b);eventgraph(b,'infecte');assert B.compile_blueprint(b);save(b)
print('LK PASS inf_step2');u.SystemLibrary.quit_editor()
