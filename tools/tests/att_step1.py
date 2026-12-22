# Attaque, etape 1 : GS publie Caught et DangerLevel ; GM.ReportInfected decide (danger, capture), CatchPlayer puis ResumeAfterCatch. A lancer sur une copie. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from actors import Bt
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
have=lambda b:set(map(str,B.list_member_variable_names(b,False)));assert 'Caught' not in have(gs),'deja applique'
for n,t,v in(('Caught','bool','false'),('CaughtCount','int','0'),('DangerLevel','int','0')):assert graph(gs).add_member_variable(n,Bt(t),v),n
assert B.compile_blueprint(gs);save(gs)
g=graph(gm)
for n,v in(('CatchDistance','100.0'),('HeartDistance','350.0'),('CatchPenaltySeconds','30.0'),('CatchFadeSeconds','1.8'),('CatchGraceSeconds','6.0'),('CatchSafeUntil','0.0'),('ThreatDistance','99999.0'),('CatchPointX','420.0'),('CatchPointY','430.0'),('CatchPointZ','92.0'),('CatchPointYaw','12.0')):assert g.add_member_variable(n,Bt('real'),v),n
assert g.add_member_variable('Threat',B.get_object_reference_type(u.Actor.static_class()),'')
f=func(gm,'ReportInfected');f.add_graph_input_parameter('Who',B.get_object_reference_type(u.Actor.static_class()),'');f.add_graph_input_parameter('Distance',Bt('real'),'99999.0')
for n in('CatchPlayer','ResumeAfterCatch'):func(gm,n)
assert B.compile_blueprint(gm)
AND=lambda g,*c:__import__('functools').reduce(lambda a,b:both(g,a,b),c);GSt='/Script/Engine.GameplayStatics:'
night=lambda g:AND(g,gval(g,'ExploMode'),sv(g,'ShiftStarted'),not_(g,sv(g,'Finished')),calc(g,'EqualEqual_IntInt',A=sv(g,'SeqState'),B='0'),not_(g,sv(g,'Caught')))
pawn_=lambda g:src(call(g,GSt+'GetPlayerPawn'),'ReturnValue');pc_=lambda g:src(call(g,GSt+'GetPlayerController'),'ReturnValue')
end=lambda g:calc(g,'Add_DoubleDouble',A=gval(g,'NightStart'),B=gval(g,'NightLengthSeconds'))
# 1. chaque infecte signale sa distance ; la regle ne garde que le plus proche
g=graph(gm,'ReportInfected');e=entry(g);d=src(e,'Distance')
near=seq(e,branch(g,calc(g,'BooleanOR',A=calc(g,'EqualEqual_ObjectObject',A=src(e,'Who'),B=gval(g,'Threat')),B=calc(g,'Less_DoubleDouble',A=d,B=gval(g,'ThreatDistance')))))
a=go(g,near,[gset(g,'Threat',src(e,'Who')),gset(g,'ThreatDistance',d)])
span=calc(g,'FMax',A=calc(g,'Subtract_DoubleDouble',A=gval(g,'HeartDistance'),B=gval(g,'CatchDistance')),B='1')
lv=calc(g,'FCeil',A=calc(g,'Multiply_DoubleDouble',A=calc(g,'Divide_DoubleDouble',A=calc(g,'Subtract_DoubleDouble',A=gval(g,'HeartDistance'),B=d),B=span),B='3'))
lv=calc(g,'SelectInt',A=calc(g,'Clamp',Value=lv,Min='0',Max='3'),B='0',bPickA=night(g))
chg=seq(a,branch(g,calc(g,'NotEqual_IntInt',A=lv,B=sv(g,'DangerLevel'))));n1=go(g,chg,[ss(g,'DangerLevel',lv),notify(g)])
hit=branch(g,AND(g,night(g),calc(g,'Less_DoubleDouble',A=d,B=gval(g,'CatchDistance')),calc(g,'GreaterEqual_DoubleDouble',A=clock(g),B=gval(g,'CatchSafeUntil'))))
seq(n1,hit);seq(chg,hit,'else');seq(hit,selfcall(g,'CatchPlayer'));layout(g,e)
# 2. capture : temps retire tout de suite, mais la nuit ne finit pas pendant le fondu (0,1 s apres au plus tot)
g=graph(gm,'CatchPlayer');e=entry(g)
floor=calc(g,'Subtract_DoubleDouble',A=calc(g,'Add_DoubleDouble',A=clock(g),B=calc(g,'Add_DoubleDouble',A=gval(g,'CatchFadeSeconds'),B='0.1')),B=gval(g,'NightLengthSeconds'))
ns=calc(g,'FMax',A=calc(g,'Subtract_DoubleDouble',A=gval(g,'NightStart'),B=gval(g,'CatchPenaltySeconds')),B=floor)
left=lambda:calc(g,'Subtract_DoubleDouble',A=end(g),B=clock(g))
di=call(g,'/Script/Engine.Actor:DisableInput');put(di,'self',pawn_(g));put(di,'PlayerController',pc_(g))
b=seq(e,branch(g,night(g)))
go(g,b,[ss(g,'Caught','true'),ss(g,'CaughtCount',calc(g,'Add_IntInt',A=sv(g,'CaughtCount'),B='1')),ss(g,'DangerLevel','0'),ss(g,'FocusPrompt',''),selfcall(g,'ReleaseManualExit'),di,gset(g,'NightStart',ns),timer(g,'Dawn',left()),
 ss(g,'Remaining',calc(g,'FCeil',A=calc(g,'FMax',A=left(),B='0'))),timer(g,'ResumeAfterCatch',gval(g,'CatchFadeSeconds')),notify(g)]);layout(g,e)
# 3. reprise au poste B1 ; si le temps est ecoule, Dawn suit sa voie normale. Sauves, energie et sas ne sont pas touches.
g=graph(gm,'ResumeAfterCatch');e=entry(g);b=seq(e,branch(g,sv(g,'Caught')))
b2=seq(b,branch(g,both(g,not_(g,sv(g,'Finished')),calc(g,'EqualEqual_IntInt',A=sv(g,'SeqState'),B='0'))))
mv=call(g,'/Script/Engine.Actor:K2_SetActorLocationAndRotation');put(mv,'self',pawn_(g));put(mv,'NewLocation',calc(g,'MakeVector',X=gval(g,'CatchPointX'),Y=gval(g,'CatchPointY'),Z=gval(g,'CatchPointZ')))
ro=lambda:calc(g,'MakeRotator',Yaw=gval(g,'CatchPointYaw'));put(mv,'NewRotation',ro());val(mv,'bTeleport','true')
cr=call(g,'/Script/Engine.Controller:SetControlRotation');put(cr,'self',pc_(g));put(cr,'NewRotation',ro())
st=call(g,'/Script/Engine.MovementComponent:StopMovementImmediately');cm=call(g,'/Script/Engine.Actor:GetComponentByClass');put(cm,'self',pawn_(g));val(cm,'ComponentClass','/Script/Engine.MovementComponent');put(st,'self',src(cm,'ReturnValue'))
over=branch(g,calc(g,'LessEqual_DoubleDouble',A=left(),B='0.3'))
go(g,b2,[mv,cr,st,gset(g,'CatchSafeUntil',calc(g,'Add_DoubleDouble',A=clock(g),B=gval(g,'CatchGraceSeconds'))),over])
en=call(g,'/Script/Engine.Actor:EnableInput');put(en,'self',pawn_(g));put(en,'PlayerController',pc_(g));dw=selfcall(g,'Dawn');seq(over,dw);seq(dw,en)
hint=ss(g,'HintText','Un infecté vous a attrapé. Gardez vos distances.');go(g,over,[hint,timer(g,'ClearHint','6.0'),en],'else');seq(b2,en,'else')
go(g,en,[ss(g,'Caught','false'),notify(g)]);layout(g,e)
assert B.compile_blueprint(gm);save(gm);print('LK PASS att_step1');u.SystemLibrary.quit_editor()
